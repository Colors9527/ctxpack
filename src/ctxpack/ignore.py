"""Small ignore matcher for ctxpack.

It supports the most common .gitignore shapes but does not aim to be a full
implementation. The README is explicit about this limitation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fnmatch import fnmatch
from pathlib import Path

DEFAULT_EXCLUDES = [
    ".git/",
    ".hg/",
    ".svn/",
    "node_modules/",
    ".venv/",
    "venv/",
    "env/",
    "__pycache__/",
    ".pytest_cache/",
    ".mypy_cache/",
    ".ruff_cache/",
    ".next/",
    ".nuxt/",
    ".turbo/",
    "dist/",
    "build/",
    "target/",
    "coverage/",
    ".DS_Store",
    "*.pyc",
    "*.pyo",
    "*.class",
    "*.o",
    "*.so",
    "*.dylib",
    "*.dll",
    "*.exe",
    "*.zip",
    "*.tar",
    "*.gz",
    "*.7z",
    "*.rar",
    "*.png",
    "*.jpg",
    "*.jpeg",
    "*.gif",
    "*.webp",
    "*.ico",
    "*.pdf",
    "*.mp4",
    "*.mov",
    "*.mp3",
    "*.wav",
    ".env",
    ".env.*",
]


@dataclass
class IgnoreMatcher:
    root: Path
    excludes: list[str] = field(default_factory=list)
    includes: list[str] = field(default_factory=list)

    @classmethod
    def from_root(
        cls,
        root: Path,
        extra_excludes: list[str] | None = None,
        includes: list[str] | None = None,
    ) -> "IgnoreMatcher":
        patterns = list(DEFAULT_EXCLUDES)
        gitignore = root / ".gitignore"
        if gitignore.exists():
            patterns.extend(_read_gitignore(gitignore))
        if extra_excludes:
            patterns.extend(extra_excludes)
        return cls(root=root, excludes=patterns, includes=includes or [])

    def is_included(self, path: Path) -> bool:
        rel = _to_posix(path.relative_to(self.root))
        if not self.includes:
            return True
        return any(_match_pattern(rel, pattern) for pattern in self.includes)

    def is_excluded(self, path: Path) -> bool:
        rel = _to_posix(path.relative_to(self.root))
        return any(_match_pattern(rel, pattern) for pattern in self.excludes)


def _read_gitignore(path: Path) -> list[str]:
    patterns: list[str] = []
    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        # Negation is not supported yet. Ignore it rather than misapplying it.
        if line.startswith("!"):
            continue
        patterns.append(line)
    return patterns


def _to_posix(path: Path) -> str:
    return path.as_posix()


def _match_pattern(rel: str, pattern: str) -> bool:
    pattern = pattern.strip()
    if not pattern:
        return False

    anchored = pattern.startswith("/")
    if anchored:
        pattern = pattern[1:]

    if pattern.endswith("/"):
        prefix = pattern.rstrip("/")
        if anchored:
            return rel == prefix or rel.startswith(prefix + "/")
        parts = rel.split("/")
        return prefix in parts or rel.startswith(prefix + "/")

    if "/" not in pattern:
        return fnmatch(rel.split("/")[-1], pattern) or fnmatch(rel, pattern)

    return fnmatch(rel, pattern) or rel.startswith(pattern.rstrip("/") + "/")
