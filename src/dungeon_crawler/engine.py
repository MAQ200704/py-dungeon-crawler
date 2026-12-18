from __future__ import annotations

from dataclasses import dataclass


from .combat import enemy_intent_text, player_attack, player_guard
from .models import Item, Player, Room
from .world import build_world


@dataclass
class GameState:
    player: Player
    rooms: dict[str, Room]
    won: bool = False
    lost: bool = False

    @property
    def current_room(self) -> Room:
        return self.rooms[self.player.room_id]


def new_game() -> GameState:
    return GameState(player=Player(), rooms=build_world())


def _find_item(items: list[Item], query: str) -> Item | None:
    q = query.strip().lower()
    for item in items:
        if item.id.lower() == q or item.name.lower() == q:
            return item
    return None


def describe_room(state: GameState) -> str:
    room = state.current_room
    lines = [f"\n== {room.title} ==", room.description]
    if room.items:
        names = ", ".join(i.name for i in room.items)
        lines.append(f"Items here: {names}")
    if room.enemy and room.enemy.is_alive():
        lines.append(f"Enemy: {room.enemy.name} ({room.enemy.hp}/{room.enemy.max_hp} HP)")
        lines.append(enemy_intent_text(room.enemy))
    exits = list(room.exits.keys()) + [f"{d} (locked)" for d in room.locked_exits]
    lines.append(f"Exits: {', '.join(exits) if exits else 'none'}")
    return "\n".join(lines)


def handle_command(state: GameState, raw: str) -> tuple[str, bool]:
    """Returns (output_text, should_quit)."""
    parts = raw.strip().split(maxsplit=1)
    if not parts:
        return "", False

    verb = parts[0].lower()
    arg = parts[1].strip() if len(parts) > 1 else ""

    if verb in {"q", "quit", "exit"}:
        return "Bye.", True

    if verb in {"h", "help"}:
        return (
            "Commands: look, go <dir>, take <item>, inv, equip <item>, "
            "use <item>, attack, guard, stats, quit, save, load",
            False,
        )

    if verb in {"l", "look"}:
        return describe_room(state), False

    if verb == "stats":
        p = state.player
        w = p.equipped_weapon.name if p.equipped_weapon else "Fists"
        return f"HP: {p.hp}/{p.max_hp} | ATK: {p.attack} | Weapon: {w}", False

    if verb in {"inv", "i"}:
        items = state.player.inventory
        if not items:
            return "Inventory is empty.", False
        return "Inventory: " + ", ".join(f"{i.name} [{i.kind}]" for i in items), False

    if verb in {"go", "move"}:
        direction = arg.lower()
        room = state.current_room

        if room.enemy and room.enemy.is_alive() and direction == "north":
            return (
                f"{room.enemy.name} blocks your way! Defeat it first ('attack' or 'guard').",
                False,
            )

        if direction in room.locked_exits:
            key_id = room.locked_exits[direction]
            if not state.player.has_key(key_id):
                return f"The {direction} door is locked.", False
            dest_id = "vault" if (room.id == "hall" and direction == "north") else ""
            if not dest_id:
                return "The lock clicks, but nothing opens.", False
            room.exits[direction] = dest_id
            del room.locked_exits[direction]

        if direction not in room.exits:
            return f"No exit '{direction}'.", False

        state.player.room_id = room.exits[direction]
        next_room = state.current_room
        next_room.visited = True
        msg = describe_room(state)
        if next_room.id == "vault":
            state.won = True
            msg += "\nYou claimed the Sun Seal. Victory!"
        return msg, False

    if verb in {"take", "get"}:
        room = state.current_room
        item = _find_item(room.items, arg)
        if not item:
            return f"No '{arg}' here.", False
        room.items.remove(item)
        state.player.inventory.append(item)
        return f"Picked up {item.name}.", False

    if verb == "equip":
        item = _find_item(state.player.inventory, arg)
        if not item:
            return f"You don't have '{arg}'.", False
        if item.kind != "weapon":
            return f"{item.name} is not a weapon.", False
        state.player.equipped_weapon = item
        return f"Equipped {item.name} (ATK {state.player.attack}).", False

    if verb == "use":
        item = _find_item(state.player.inventory, arg)
        if not item:
            return f"You don't have '{arg}'.", False
        if item.kind != "potion":
            return f"Can't use {item.name} like that.", False
        p = state.player
        before = p.hp
        p.hp = min(p.max_hp, p.hp + item.power)
        p.inventory.remove(item)
        return f"Drank {item.name} (+{p.hp - before} HP, now {p.hp}/{p.max_hp}).", False

    if verb in {"a", "attack", "hit"}:
        enemy = state.current_room.enemy
        if not enemy or not enemy.is_alive():
            return "Nothing to attack here.", False
        msg = player_attack(state.player, enemy)
        if not enemy.is_alive():
            state.current_room.enemy = None
        if state.player.hp <= 0:
            state.lost = True
            msg += "\nYou fell in the dungeon. Game Over."
        return msg, False

    if verb in {"g", "guard", "block"}:
        enemy = state.current_room.enemy
        if not enemy or not enemy.is_alive():
            return "No threat to guard against.", False
        msg = player_guard(state.player, enemy)
        if state.player.hp <= 0:
            state.lost = True
            msg += "\nYou fell in the dungeon. Game Over."
        return msg, False

    if verb == "save":
        from .save import save_game

        target = save_game(state)
        return f"Saved game to {target}.", False

    if verb == "load":
        from .save import load_game

        try:
            loaded = load_game()
        except FileNotFoundError:
            return "No savegame.json found.", False
        state.player = loaded.player
        state.rooms = loaded.rooms
        state.won = loaded.won
        state.lost = loaded.lost
        return "Loaded savegame.json." + describe_room(state), False
 



    return f"Unknown command '{verb}'. Type 'help'.", False
