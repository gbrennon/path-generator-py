#!/usr/bin/env python3
"""CLI entrypoint for the patch generator."""

import argparse
from patch_generator import GitPatchGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Generate patches from git repositories"
    )
    parser.add_argument(
        "repo_path",
        help="Path to the git repository"
    )
    parser.add_argument(
        "patch_name",
        help="Name of the patch file (without extension)"
    )
    
    args = parser.parse_args()
    
    try:
        generator = GitPatchGenerator()
        patch_file = generator.generate(args.repo_path, args.patch_name)
        print(f"Successfully generated patch at: {patch_file}")
    except Exception as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
