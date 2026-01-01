from typing import Protocol, List

class PatchGeneraotr(Protocol):
    def generate(self, repo_path: str, patch_name: str) -> str: ...
