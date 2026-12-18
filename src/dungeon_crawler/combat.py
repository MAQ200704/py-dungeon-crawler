from __future__ import annotations

from .models import Enemy, Player


def enemy_intent_text(enemy: Enemy) -> str:
    if enemy.intent == "heavy":
        return f"{enemy.name} intends: Heavy Strike ({enemy.attack + 3} dmg)"
    return f"{enemy.name} intends: Slash ({enemy.attack} dmg)"


def _cycle_intent(enemy: Enemy) -> None:
    enemy.intent = "heavy" if enemy.intent == "attack" else "attack"


def _resolve_enemy_turn(player: Player, enemy: Enemy, guarding: bool) -> str:
    raw_dmg = enemy.attack + 3 if enemy.intent == "heavy" else enemy.attack
    dmg = max(1, raw_dmg // 2) if guarding else raw_dmg
    player.hp = max(0, player.hp - dmg)
    _cycle_intent(enemy)

    if guarding:
        return f"You brace! {enemy.name} hits for {dmg} dmg (halved). Your HP: {player.hp}/{player.max_hp}."
    return f"{enemy.name} hits you for {dmg} dmg. Your HP: {player.hp}/{player.max_hp}."


def player_attack(player: Player, enemy: Enemy) -> str:
    dmg = player.attack
    enemy.hp = max(0, enemy.hp - dmg)
    lines = [f"You strike {enemy.name} for {dmg} dmg! ({enemy.hp}/{enemy.max_hp} HP left)"]

    if not enemy.is_alive():
        lines.append(f"{enemy.name} collapses!")
        return "\n".join(lines)

    lines.append(_resolve_enemy_turn(player, enemy, guarding=False))
    if player.hp > 0:
        lines.append(enemy_intent_text(enemy))
    return "\n".join(lines)


def player_guard(player: Player, enemy: Enemy) -> str:
    lines = [_resolve_enemy_turn(player, enemy, guarding=True)]
    if player.hp > 0:
        lines.append(enemy_intent_text(enemy))
    return "\n".join(lines)
