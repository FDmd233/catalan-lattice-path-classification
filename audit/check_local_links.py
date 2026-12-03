"""Check the relative file destinations in README and proof supplements."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def main():
    errors = []
    checked = 0
    for file in (ROOT / "README.md", *sorted((ROOT / "verification").glob("**/*.md"))):
        for uri in LINK.findall(file.read_text(encoding="utf-8")):
            link = urlsplit(uri)
            if link.scheme or link.netloc or not link.path:
                continue
            checked += 1
            target = (file.parent / unquote(link.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{file.relative_to(ROOT)}: missing or invalid local target {uri}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {checked} relative file links.")


if __name__ == "__main__":
    main()
