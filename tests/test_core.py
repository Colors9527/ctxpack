from pathlib import Path

from ctxpack.core import pack_repository, render_markdown, render_xml
from ctxpack.secrets import redact_secrets


def test_pack_repository_includes_text_and_skips_binary(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Hello\n", encoding="utf-8")
    (tmp_path / "image.png").write_bytes(b"\x89PNG\r\n\x1a\n\x00")

    result = pack_repository(tmp_path)

    assert [item.path for item in result.files] == ["README.md"]
    assert result.file_count == 1
    assert any("image.png" in skipped for skipped in result.skipped)


def test_secret_redaction_assignment():
    text = 'api_key = "abcdefghijklmnopqrstuvwxyz"\npassword: supersecretvalue12345'

    redacted = redact_secrets(text)

    assert "abcdefghijklmnopqrstuvwxyz" not in redacted
    assert "supersecretvalue12345" not in redacted
    assert "[REDACTED]" in redacted


def test_secret_redaction_openai_shape():
    text = "OPENAI_API_KEY=sk-abcdefghijklmnopqrstuvwxyz1234567890"

    redacted = redact_secrets(text)

    assert "sk-abcdefghijklmnopqrstuvwxyz1234567890" not in redacted
    assert "[REDACTED]" in redacted


def test_token_budget_truncates(tmp_path: Path):
    (tmp_path / "a.py").write_text("print('a')\n" * 200, encoding="utf-8")
    (tmp_path / "b.py").write_text("print('b')\n" * 200, encoding="utf-8")

    result = pack_repository(tmp_path, max_tokens=100)

    assert result.truncated is True
    assert result.file_count <= 1


def test_render_markdown_contains_file(tmp_path: Path):
    (tmp_path / "app.py").write_text("print('hello')\n", encoding="utf-8")
    result = pack_repository(tmp_path)

    output = render_markdown(result)

    assert "### app.py" in output
    assert "```python" in output
    assert "print('hello')" in output


def test_render_xml_contains_file(tmp_path: Path):
    (tmp_path / "app.py").write_text("print('<hello>')\n", encoding="utf-8")
    result = pack_repository(tmp_path)

    output = render_xml(result)

    assert '<file path="app.py"' in output
    assert "&lt;hello&gt;" in output


def test_include_exclude_patterns(tmp_path: Path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "app.py").write_text("print('app')", encoding="utf-8")
    (tmp_path / "notes.md").write_text("notes", encoding="utf-8")

    result = pack_repository(tmp_path, include_patterns=["src/*"], exclude_patterns=[])

    assert [item.path for item in result.files] == ["src/app.py"]
