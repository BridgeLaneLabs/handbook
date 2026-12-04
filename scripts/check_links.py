"""Check that links between handbook pages point at pages (and headings) that exist.

Run it:  python scripts/check_links.py
Only checks links inside the handbook (like `../workflow/README.md#user-stories`).
Links to other websites are skipped, so this never depends on the internet.
Exits with an error and lists every broken link if it finds any.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP = ("http://", "https://", "mailto:", "tel:")


def slug(heading: str) -> str:
    """GitHub's anchor for a heading: lowercase, spaces to dashes, punctuation dropped."""
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return s.replace(" ", "-")


def anchors(md: Path) -> set[str]:
    text = md.read_text(encoding="utf-8")
    return {slug(m) for m in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", text, re.MULTILINE)}


def main() -> int:
    pages = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    broken = []
    for page in pages:
        for n, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            for link in LINK.findall(line):
                if link.startswith(SKIP):
                    continue
                path, _, frag = link.partition("#")
                target = (page.parent / path).resolve() if path else page
                where = f"{page.relative_to(ROOT)}:{n}"
                if not target.exists():
                    broken.append(f"{where}  {link}  (no such file)")
                elif frag and target.suffix == ".md" and frag.lower() not in anchors(target):
                    broken.append(f"{where}  {link}  (no heading '#{frag}')")
    if broken:
        print("Broken links:\n  " + "\n  ".join(broken))
        return 1
    print(f"All links OK across {len(pages)} pages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
