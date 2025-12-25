"""
Application entry point for the CLI Todo Application
"""
from .storage import TaskStorage
from .cli import TodoCLI


def main():
    """
    Main entry point that connects CLI and storage
    """
    storage = TaskStorage()
    cli = TodoCLI(storage)
    cli.run()


if __name__ == "__main__":
    main()