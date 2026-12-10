"""Supporting helpers: files and folders."""
from datetime import date
from pathlib import Path

PROMPT_DIR = Path("prompts")
OUTPUT_DIR = Path("reports")


def list_prompts():
    if not PROMPT_DIR.exists():
        return []
    return sorted(p.name for p in PROMPT_DIR.glob("*.md"))


def read_prompt(name):
    file = PROMPT_DIR / Path(name).name  # Path(...).name blocks ../ tricks
    if not file.exists():
        raise FileNotFoundError(f"Prompt not found: {name}")
    return file.read_text(encoding="utf-8")


def save_report(name, text):
    OUTPUT_DIR.mkdir(exist_ok=True)
    out = OUTPUT_DIR / f"{Path(name).stem}_{date.today()}.md"
    out.write_text(text, encoding="utf-8")
    return str(out)
