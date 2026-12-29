import argparse
from pathlib import Path
# from pyfiglet import Figlet
# from rich.console import Console

# console = Console()
MARKER = Path.home() / ".{{PROJECT_NAME}}"

def show_welcome():
    if MARKER.exists():
        return

    """
    f = Figlet(font="slant")
    console.print(f.renderText("{{PROJECT_NAME}}"), style="yellow")
    """

    print("Welcome to {{PROJECT_NAME}}")
    MARKER.touch()


def main():
    show_welcome()

    parser = argparse.ArgumentParser(
        prog="{{PROJECT_NAME}}",
        description="CLI tool"
    )

    parser.add_argument("command")

    args = parser.parse_args()

    if args.command == "new":
        print("Starting new project")
    else:
        print(f"Error: unknown command '{args.command}'")



if __name__ == "__main__":
    main()
