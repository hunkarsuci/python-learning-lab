"""Translate the sample text into Japanese (requires internet access)."""

from pathlib import Path

from translate import Translator

root = Path(__file__).resolve().parents[1]
translator = Translator(to_lang="ja")

try:
    text = (root / "test.txt").read_text(encoding="utf-8")
    translation = translator.translate(text)
    (root / "test-ja.txt").write_text(translation, encoding="utf-8")
    print(translation)
except FileNotFoundError as error:
    print(f"Check your file path: {error.filename}")
