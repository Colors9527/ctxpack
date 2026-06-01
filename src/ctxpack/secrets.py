"""Best-effort redaction for common secret shapes.

This module intentionally avoids dependencies and avoids claiming perfect secret
scanning. The goal is to prevent obvious accidental leaks in generated context
packs, not to replace a dedicated secret scanner.
"""

from __future__ import annotations

import re

REDACTION = "[REDACTED]"


def _redact_secret_assignment(match: re.Match[str]) -> str:
    """Keep the key name and separator, redact only the value."""

    key = match.group(1)
    sep = match.group(2)
    quote = match.group(3) or ""
    return f"{key}{sep}{quote}{REDACTION}{quote}"


_PATTERNS: list[tuple[re.Pattern[str], str | callable]] = [
    # PEM private keys.
    (
        re.compile(
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----",
            re.DOTALL,
        ),
        REDACTION,
    ),
    # AWS access key IDs.
    (re.compile(r"\b(AKIA|ASIA)[A-Z0-9]{16}\b"), REDACTION),
    # OpenAI-style and similar provider keys.
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"), REDACTION),
    # GitHub tokens.
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b"), REDACTION),
    # Common assignment pattern: api_key = "longsecret".
    (
        re.compile(
            r"(?i)\b(api[_-]?key|access[_-]?token|auth[_-]?token|secret|password|passwd|pwd)"
            r"(\s*[:=]\s*)"
            r"(['\"]?)([A-Za-z0-9_./+=:@!#$%^&*\-]{12,})(\3)"
        ),
        _redact_secret_assignment,
    ),
]


def redact_secrets(text: str) -> str:
    """Return text with likely secrets masked."""

    redacted = text
    for pattern, replacement in _PATTERNS:
        redacted = pattern.sub(replacement, redacted)
    return redacted
