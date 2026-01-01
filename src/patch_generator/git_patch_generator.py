import subprocess
from pathlib import Path
from typing import List

class GitPatchGenerator:
    def generate(self, repo_path: str, patch_name: str) -> str:
        """Generate a patch from the last commits in the repository."""
        repo_dir = Path(repo_path)
        
        if not repo_dir.exists():
            raise ValueError(f"Repository path {repo_path} does not exist")
            
        # Get the last commit hash
        result = subprocess.run(
            ["git", "-C", str(repo_dir), "log", "--pretty=format:%H", "-n", "1"],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            raise RuntimeError(f"Failed to get last commit: {result.stderr}")
            
        last_commit = result.stdout.strip()
        
        # Generate the patch file
        patch_file = repo_dir / f"{patch_name}.patch"
        
        result = subprocess.run(
            ["git", "-C", str(repo_dir), "diff", f"{last_commit}^", last_commit],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            raise RuntimeError(f"Failed to generate patch: {result.stderr}")
            
        patch_file.write_text(result.stdout)
        return str(patch_file)
