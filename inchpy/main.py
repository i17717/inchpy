import argparse
import shutil
import subprocess
from pathlib import Path

from pyfiglet import Figlet
from rich.console import Console

console = Console()
MARKER = Path.home() / ".inchpy"

# Improved by AI
base_dir = Path(__file__).resolve().parent.parent
template_dir = base_dir / "templates"
if not template_dir.exists():
    template_dir = Path.cwd() / "templates"


def show_welcome():
    if MARKER.exists():
        return

    figlet = Figlet(font="banner")
    console.print("\n")
    console.print(figlet.renderText("INCHPY"), style="yellow")
    console.print("Welcome to INCHPY! 🚀", style="bold cyan")
    console.print("Your CLI project generator\n")
    MARKER.touch()


def replace_placeholders(project_path, project_name):
    # Replace {{PROJECT_NAME}} in all files.
    for file in project_path.rglob("*"):
        if not file.is_file():
            continue
        try:
            content = file.read_text(encoding="utf-8")
            content = content.replace("{{PROJECT_NAME}}", project_name)
            file.write_text(content, encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            console.print(
                f"Warning: Could not process '{file}': {error}", style="yellow"
            )


def create_project(project_name):
    project_dir = Path(project_name)

    if project_dir.exists():
        console.print(f"Error: '{project_name}' already exists", style="bold red")
        return

    shutil.copytree(template_dir, project_dir)

    replace_placeholders(project_dir, project_name)

    subprocess.run(
        ["git", "init"],
        cwd=project_dir,
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    console.print(f"'{project_name}' created successfully", style="bold green")


def main():
    show_welcome()

    parser = argparse.ArgumentParser(
        prog="inchpy", description="Generate starter CLI projects"
    )
    parser.add_argument("command")
    parser.add_argument("project_name")

    args = parser.parse_args()

    if args.command == "new":
        create_project(args.project_name)
    else:
        console.print(f"Error: unknown command '{args.command}'", style="red")
        console.print("Type: inchpy new <project_name>", style="bold yellow")


if __name__ == "__main__":
    main()
