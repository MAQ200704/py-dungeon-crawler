from __future__ import annotations
from .models import Enemy, Item, Room



def build_world() -> dict[str, Room]:
    rusty_key = Item(
        id="rusty_key",
        name="Rusty Key",
        kind="key",
        description="Smells like old iron.",
    )
    short_sword = Item(
        id="short_sword",
        name="Short Sword",
        kind="weapon",
        power=4,
        description="Balanced blade (+4 ATK).",
    )
    potion = Item(
        id="minor_potion",
        name="Minor Potion",
        kind="potion",
        power=12,
        description="Restores 12 HP.",
    )

    goblin = Enemy(
        id="goblin_guard",
        name="Goblin Guard",
        hp=18,
        max_hp=18,
        attack=4,
        intent="attack",
        description="A wiry goblin blocking the north door.",
    )


    rooms = {
        "entrance": Room(
            id="entrance",
            title="Torchlit Entry",
            description="Damp stone steps lead north into a hall. A side alcove glints east.",
            exits={"north": "hall", "east": "alcove"},
            visited=True,
        ),
        "alcove": Room(
            id="alcove",
            title="Dusty Alcove",
            description="A cracked crate sits beside a rusted sconce.",
            exits={"west": "entrance"},
            items=[rusty_key, potion],
        ),
        "hall": Room(
            id="hall",
            title="Pillared Hall",
            description="Broken banners hang above an iron-bound door to the north.",
            exits={"south": "entrance"},
            locked_exits={"north": "rusty_key"},
            items=[short_sword],
            enemy=goblin,
        ),
        "vault": Room(
            id="vault",
            title="Relic Vault",
            description="A single pedestal holds the Sun Seal. You made it.",
            exits={"south": "hall"},
        ),
    }
    return rooms
