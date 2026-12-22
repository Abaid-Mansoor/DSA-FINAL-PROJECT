from __future__ import annotations
import argparse
from pathlib import Path
import sys
import json
import hashlib
import zlib

class GitObject:
    def __init__(self,obj_type:str,content:bytes):
        self.type=obj_type
        self.content=content

    def hash(self)->str:
        # f(<type> <size>\0<content>)
        header=f"{self.type} {len(self.content)}\0".encode()
        return hashlib.sha1(header+self.content).hexdigest()

    def serialize(self)->bytes:
        header=f"{self.type} {len(self.content)}\0".encode()
        return zlib.compress(header+self.content)

    @classmethod
    def deserialize(cls,data:bytes)->GitObject:
        decompressed=zlib.decompress(data)

        # converting \0 to bytes so it can be searched in byte format of obj
        null_idx=decompressed.find(b"\0")
        header=decompressed[:null_idx]
        content=decompressed[null_idx+1:]

        obj_type,_=header.split(" ")

        return cls(obj_type,content)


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


    def add_file(self,path:str):
        full_path=self.path / path

        if not full_path.exists():
            raise FileNotFoundError(f"Path {path} not found")

        #Read the file
        content=full_path.read_bytes()


        pass

    def add_path(self,path:str)->None:
        full_path=self.path / path

        if not full_path.exists():
            raise FileNotFoundError(f"Path {path} not found")

        if full_path.is_file():
            self.add_file(path)
        elif full_path.is_dir():
            self.add_directory(path)
        else:
            raise ValueError(f"Path {path} is neither a file nor a directory")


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

    #add command
    add_parser=subparsers.add_parser("add",help="Add files and directories to the staging area")
    add_parser.add_argument("paths",nargs="+",help="Files and directories to add")


    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    #repo OOP object
    repo=Repository()


    try:
        if args.command == "init":
            if not repo.init():
                print("Repository already exists")
                return
            elif args.command=="add":
                if not repo.git_dir.exists():
                    print("Not a git repository")
                    return

                for path in args.paths:
                    repo.add_path(path)
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

main()