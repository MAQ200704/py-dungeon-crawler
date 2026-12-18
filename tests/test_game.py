from pathlib import Path

from dungeon_crawler.engine import handle_command, new_game
from dungeon_crawler.save import load_game, save_game


def test_locked_vault_requires_key_and_defeating_goblin():
    state = new_game()

    # Go to hall, pick up sword, try going north while goblin is alive
    handle_command(state, "go north")
    handle_command(state, "take Short Sword")
    handle_command(state, "equip Short Sword")
    out, _ = handle_command(state, "go north")
    assert "blocks your way" in out.lower()

    # Defeat goblin
    for _ in range(10):
        if state.current_room.enemy is None:
            break
        handle_command(state, "attack")
    assert state.current_room.enemy is None

    # Still locked without rusty key
    out, _ = handle_command(state, "go north")
    assert "locked" in out.lower()

    # Grab key from alcove, return to hall, unlock vault
    handle_command(state, "go south")
    handle_command(state, "go east")
    handle_command(state, "take Rusty Key")
    handle_command(state, "go west")
    handle_command(state, "go north")
    out, _ = handle_command(state, "go north")
    assert state.won is True
    assert "victory" in out.lower()


def test_save_and_load_roundtrip(tmp_path: Path):
    state = new_game()
    handle_command(state, "go east")
    handle_command(state, "take Rusty Key")

    save_file = tmp_path / "savegame.json"
    save_game(state, save_file)

    restored = load_game(save_file)
    assert restored.player.room_id == "alcove"
    assert restored.player.has_key("rusty_key")
