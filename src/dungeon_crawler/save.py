from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .engine import GameState
from .models import Enemy, Item, Player, Room

DEFAULT_SAVE_PATH = Path("savegame.json")


def save_game(state: GameState, path: Path = DEFAULT_SAVE_PATH) -> Path:
    payload = {
        "won": state.won,
        "lost": state.lost,
        "player": {
            "name": state.player.name,
            "hp": state.player.hp,
            "max_hp": state.player.max_hp,
            "base_atk": state.player.base_atk,
            "room_id": state.player.room_id,
            "inventory": [asdict(i) for i in state.player.inventory],
            "equipped_weapon": asdict(state.player.equipped_weapon)
            if state.player.equipped_weapon
            else None,
        },
        "rooms": {
            room_id: {
                "id": room.id,
                "title": room.title,
                "description": room.description,
                "exits": dict(room.exits),
                "locked_exits": dict(room.locked_exits),
                "items": [asdict(i) for i in room.items],
                "enemy": asdict(room.enemy) if room.enemy else None,
                "visited": room.visited,
            }
            for room_id, room in state.rooms.items()
        },
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def load_game(path: Path = DEFAULT_SAVE_PATH) -> GameState:
    data = json.loads(path.read_text(encoding="utf-8"))
    p_data = data["player"]

    player = Player(
        name=p_data["name"],
        hp=p_data["hp"],
        max_hp=p_data["max_hp"],
        base_atk=p_data["base_atk"],
        room_id=p_data["room_id"],
        inventory=[Item(**i) for i in p_data.get("inventory", [])],
        equipped_weapon=Item(**p_data["equipped_weapon"])
        if p_data.get("equipped_weapon")
        else None,
    )

    rooms: dict[str, Room] = {}
    for room_id, r_data in data["rooms"].items():
        rooms[room_id] = Room(
            id=r_data["id"],
            title=r_data["title"],
            description=r_data["description"],
            exits=dict(r_data.get("exits", {})),
            locked_exits=dict(r_data.get("locked_exits", {})),
            items=[Item(**i) for i in r_data.get("items", [])],
            enemy=Enemy(**r_data["enemy"]) if r_data.get("enemy") else None,
            visited=bool(r_data.get("visited", False)),
        )

    return GameState(
        player=player,
        rooms=rooms,
        won=bool(data.get("won", False)),
        lost=bool(data.get("lost", False)),
    )
