import os
import sys
import shutil
import argparse
import subprocess
from pathlib import Path



# from pyfiglet import Figlet
# from rich.console import Console

# console = Console()

# f = Figlet(font="slant")
# print(f.renderText("REI"))

# console.print("Hello World", style="bold green")

# create function for print with correct syntax
# def correct:
# print()

args = sys.argv[2:]
project_name = sys.argv[2]

if not args:
    print("Please provide project name")
    print("Type: rei create project_name")
    sys.exit(1)

print(sys.argv)
if sys.argv[1] != "create":
    print("Project cannot be created!!")
    print("Type: rei create project_name")
    sys.exit(1)

if len(sys.argv) != 3:
    print("Usage:")
    print("Pythhon main.py create <project_name>")
    sys.exit(1)


os.mkdir(project_name)
print(f"{project_name} created successfully")

def create_project(name):
    create_readme(name)
    create_main(name)


def create_readme(name):
    readme_path = os.path.join(project_name, "README.md")
    with open(readme_path, "w") as file:
        file.write(f"# {project_name}\n\n")

def create_main(name):
    main_path = os.path.join(project_name, "main.py")

    with open(main_path, "w") as file:
        file.write('print("Welcome to Rei")')


create_project(project_name)