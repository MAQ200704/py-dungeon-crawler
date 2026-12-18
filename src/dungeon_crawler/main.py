from __future__ import annotations

from .engine import describe_room, handle_command, new_game


def run() -> None:
    state = new_game()
    print("Dungeon Crawler (type 'help' for commands)")
    print(describe_room(state))

    while not state.won and not state.lost:
        try:
            raw = input("\n> ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        output, should_quit = handle_command(state, raw)
        if output:
            print(output)
        if should_quit:
            break

if __name__ == "__main__":
    run()

