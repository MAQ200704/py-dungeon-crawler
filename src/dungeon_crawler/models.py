from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Item:
    id: str
    name: str
    kind: str  # "weapon" | "potion" | "key"
    power: int = 0
    description: str = ""

@dataclass
class Enemy:
    id: str
    name: str
    hp: int
    max_hp: int
    attack: int
    intent: str = "attack"  # "attack" | "heavy"
    description: str = ""

    def is_alive(self) -> bool:
        return self.hp > 0



@dataclass
class Room:
    id: str
    title: str
    description: str
    exits: dict[str, str] = field(default_factory=dict)
    locked_exits: dict[str, str] = field(default_factory=dict)  # direction -> key_id
    items: list[Item] = field(default_factory=list)
    enemy: Enemy | None = None
    visited: bool = False



@dataclass
class Player:
    name: str = "Delver"
    hp: int = 30
    max_hp: int = 30
    base_atk: int = 5
    inventory: list[Item] = field(default_factory=list)
    equipped_weapon: Item | None = None
    room_id: str = "entrance"

    @property
    def attack(self) -> int:
        bonus = self.equipped_weapon.power if self.equipped_weapon else 0
        return self.base_atk + bonus

    def has_key(self, key_id: str) -> bool:
        return any(item.kind == "key" and item.id == key_id for item in self.inventory)
