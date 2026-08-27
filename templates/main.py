import argparse
# from pyfiglet import Figlet
# from rich.console import Console

# console = Console()


def main():
    """
    f = Figlet(font="slant")
    console.print(f.renderText("{{PROJECT_NAME}}"), style="yellow")
    """

    parser = argparse.ArgumentParser(
        prog="{{PROJECT_NAME}}",
        description="CLI tool"
    )

    parser.add_argument("command", choices=["new"])
    parser.add_argument("name")

    args = parser.parse_args()

    if args.command == "new":
        print(f"Starting new {args.name}")



if __name__ == "__main__":
    main()
