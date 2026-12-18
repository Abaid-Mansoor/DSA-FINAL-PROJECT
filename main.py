import argparse
from pathlib import Path
import sys
import json


class Repository:
    def __init__(self,path="."):
        self.path=Path(path).resolve() # gives absolute path
        self.git_dir=self.path/".pygit"
        # git objects
        self.objects_dir=self.git_dir/"objects"
        # git refs
        self.ref_dir=self.git_dir/"refs"
        self.heads_dir=self.ref_dir/"heads"
        # git head
        self.head_file=self.git_dir/"HEAD"

        # .git/index
        self.index_file=self.git_dir/"index"

    def init(self)->bool:

        if self.git_dir.exists():
            return False

        #create directories
        self.git_dir.mkdir()
        self.objects_dir.mkdir()
        self.ref_dir.mkdir()
        self.heads_dir.mkdir()

        # create initial HEAD pointing to a branch
        self.head_file.write_text("ref: refs/heads/master\n")

        self.index_file.write_text(json.dumps({},indent=2))

        print(f"Initilized empty Git repository in {self.git_dir}")
        return True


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
    init_parser=subparsers.add_parser("add",help="Initialize a new repository")
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == "init":
            repo=Repository()
            if not repo.init():
                print("Repository already exists")
                return
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

main()