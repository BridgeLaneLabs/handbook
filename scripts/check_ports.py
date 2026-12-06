"""Check the port list in workflow/ports.md: no port and no repo listed twice.

Run it:  python scripts/check_ports.py
The table is the master copy every repo's baseline check reads, so a mistake here
would let two projects share a port. Exits with an error and lists every problem.
"""
import re
import sys
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "workflow" / "ports.md"
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([a-z0-9][a-z0-9-]*)\s*\|")


def rows() -> list[tuple[int, str]]:
    return [(int(m[1]), m[2]) for line in PAGE.read_text(encoding="utf-8").splitlines() if (m := ROW.match(line))]


def main() -> int:
    seen_port, seen_repo, problems = {}, {}, []
    table = rows()
    for port, repo in table:
        if port in seen_port:
            problems.append(f"port {port} is listed for both {seen_port[port]} and {repo}")
        if repo in seen_repo:
            problems.append(f"{repo} is listed twice ({seen_repo[repo]} and {port})")
        seen_port.setdefault(port, repo)
        seen_repo.setdefault(repo, port)
    if not table:
        problems.append("no rows found in the port list")
    if problems:
        print("Port list problems:\n  " + "\n  ".join(problems))
        return 1
    print(f"Port list OK: {len(table)} ports, no repeats.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
