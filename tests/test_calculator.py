import pytest
from pathlib import Path
import tempfile
import subprocess

from patch_generator import GitPatchGenerator


def setup_git_repo():
    """Set up a temporary git repository with some commits."""
    # Create a temporary directory
    temp_dir = tempfile.TemporaryDirectory()
    repo_path = Path(temp_dir.name)
    
    # Initialize git repository
    subprocess.run(["git", "init"], cwd=repo_path, check=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=repo_path)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo_path)
    
    # Create and commit a file
    (repo_path / "test_file.txt").write_text("Initial content")
    subprocess.run(["git", "add", "."], cwd=repo_path, check=True)
    subprocess.run(["git", "commit", "-m", "Initial commit"], cwd=repo_path, check=True)
    
    # Make another change and commit
    (repo_path / "test_file.txt").write_text("Updated content")
    subprocess.run(["git", "add", "."], cwd=repo_path, check=True)
    subprocess.run(["git", "commit", "-m", "Second commit"], cwd=repo_path, check=True)
    
    return temp_dir, repo_path


def test_git_patch_generator():
    """Test that the GitPatchGenerator can generate patches."""
    temp_dir, repo_path = setup_git_repo()
    
    try:
        generator = GitPatchGenerator()
        patch_file = generator.generate(str(repo_path), "test_patch")
        
        # Verify the patch file was created
        assert Path(patch_file).exists()
        
        # Verify the patch file contains the expected diff
        patch_content = Path(patch_file).read_text()
        assert "--- a/test_file.txt" in patch_content
        assert "+++ b/test_file.txt" in patch_content
        
    finally:
        temp_dir.cleanup()


def test_git_patch_generator_nonexistent_repo():
    """Test that GitPatchGenerator raises ValueError for nonexistent repository."""
    generator = GitPatchGenerator()
    
    with pytest.raises(ValueError):
        generator.generate("/nonexistent/path", "test_patch")


def test_git_patch_generator_git_error():
    """Test that GitPatchGenerator raises RuntimeError for git errors."""
    # Create a temporary directory that is not a git repository
    temp_dir = tempfile.TemporaryDirectory()
    
    try:
        generator = GitPatchGenerator()
        
        with pytest.raises(RuntimeError):
            generator.generate(temp_dir.name, "test_patch")
            
    finally:
        temp_dir.cleanup()
