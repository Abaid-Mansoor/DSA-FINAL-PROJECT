import argparse

def main():
    parser = argparse.ArgumentParser(
        description = "PyGit - A Simple Git Clone!"
    )

    subparsers = parser.add_subparsers(
        dest = "command",
        help = "Available Commands"
    ) 

    #init command
    init_parser = subparsers.add_parser("init", help = "Initialize a new repository")
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return


main()