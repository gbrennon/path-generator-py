# Patch Generator Py

A Python-based tool to generate patches from Git repositories.

## Description

This project provides a simple way to generate patches from Git repositories by analyzing the last commits. 
It uses Git commands under the hood to generate diffs between commits and save them as patch files.

## Features

- **Git Integration**: Uses Git commands to generate patches between commits
- **Protocol-Oriented Design**: Uses Python protocols for flexible implementations
- **CLI Interface**: Easy-to-use command line interface
- **Error Handling**: Robust error handling for invalid repositories and Git errors
- **Test Coverage**: Comprehensive test suite with high coverage

## Approaches

The project takes a protocol-oriented approach, defining a `PatchGeneraotr` protocol that can be implemented by different patch generators. 
The current implementation uses Git commands to:

1. Get the last commit hash
2. Generate a diff between the last commit and its parent
3. Save the diff as a patch file

## Installation

The project uses Poetry for dependency management. To install dependencies:

```bash
poetry install
```

## Usage

### CLI Usage

The CLI interface provides an easy way to generate patches:

```bash
# Generate a patch from a repository
python patch_generator_cli.py /path/to/repository my_patch
```

#### Arguments:
- `repo_path`: Path to the Git repository
- `patch_name`: Name of the patch file (without extension, e.g., "my_patch" will create "my_patch.patch")

### Python API

You can also use the API directly:

```python
from patch_generator import GitPatchGenerator

generator = GitPatchGenerator()
patch_file = generator.generate("/path/to/repository", "my_patch")
print(f"Generated patch at: {patch_file}")
```

## Testing

The project includes comprehensive tests with pytest:

```bash
pytest
```

## Contribution

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

MIT License
