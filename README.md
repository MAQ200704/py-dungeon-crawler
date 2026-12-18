# Dungeon Crawler (Python CLI)

A small text-based dungeon crawler built in Python with a clean separation between game state/rules (`models.py`, `world.py`, `combat.py`, `save.py`, `engine.py`) and terminal I/O (`main.py`).

## Features
* Graph-based rooms with locked exits
* Typed inventory (`weapon`, `potion`, `key`) and equippable gear
* Turn-based combat with telegraphed enemy intents (`attack` / `guard`)
* JSON save/load support (`savegame.json`)
* Automated test suite using `pytest`

## Setup & Run

```bash
git clone https://github.com/MAQ200704/py-dungeon-crawler.git
cd py-dungeon-crawler
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e .
python -m dungeon_crawler.main
```
## Commands

* **Move & explore:** `look` (`l`), `go <dir>` (`move`), `stats`
* **Items:** `take <item>` (`get`), `inv` (`i`), `equip <item>`, `use <item>`
* **Combat:** `attack` (`a`, `hit`), `guard` (`g`, `block`)
* **Save & system:** `save`, `load`, `help` (`h`), `quit` (`q`)

<details>
<summary>Spoiler: Quick Winning Route</summary>

1. From the entrance, run `go east`, `take Rusty Key`, `take Minor Potion`, then `go west`.
2. Run `go north` into the Pillared Hall, then `take Short Sword` and `equip Short Sword`.
3. Fight the Goblin Guard with `attack` (use `guard` when it telegraphs a Heavy Strike, and `use Minor Potion` if HP drops low).
4. Once it is defeated, run `go north` to unlock the Relic Vault and win.

</details>

## Tests

```bash
pip install pytest
python -m pytest
```
python -m pytest
```
