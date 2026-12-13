"""Mechanical checks for a module tutorial.

Usage: python check_tutorial.py <out-dir> <inventory.md> [<inventory.md> ...]

Checks: inventory tokens are in their sections, code fences and <details> are
balanced, python blocks compile, no leftover markers, and, when the inventory
has lab rows (unit ending in "b"), the last exercise is the Microsoft lab.
Exit code 1 when anything fails.
"""
import re
import sys
from pathlib import Path


def sections(doc):
    """Map section id (A1, I4, ...) to its text. '#' lines inside fences are not headings."""
    result, current, fence = {}, None, False
    for line in doc.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        heading = None if fence else re.match(r"^## ([A-Z]\d+)\.", line)
        if heading:
            current = heading[1]
        elif line.startswith("# ") and not fence:
            current = None
        if current:
            result[current] = result.get(current, "") + line + "\n"
    return result


def check(out, inventory):
    problems = []
    inv = inventory.read_text(encoding="utf-8")
    name = re.search(r"^tutorial:\s*(\S+)", inv, re.M)[1].replace("\\", "/").split("/")[-1]
    doc = (out / name).read_text(encoding="utf-8")
    secs = sections(doc)

    rows, lab_sections = 0, set()
    for line in inv.split("\n"):
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) != 5 or cells[0] == "unit" or cells[0].startswith("-"):
            continue
        rows += 1
        ids = re.findall(r"§([A-Z]\d+)", cells[4])
        token = cells[3].replace("\\|", "|").strip("`")
        if not ids and not cells[4].startswith("pominięte"):
            problems.append(f"row without section or reason: {cells[2]}")
        if ids and token != "-" and not any(token in secs.get(i, "") for i in ids):
            problems.append(f"token '{token}' not found in {ids}: {cells[2]}")
        if re.fullmatch(r"\d+b", cells[0]):
            lab_sections.update(ids)

    if len(re.findall(r"^\s*```", doc, re.M)) % 2:
        problems.append("unbalanced code fences")
    if doc.count("<details>") != doc.count("</details>"):
        problems.append("unbalanced <details>")
    for match in re.finditer(r"DO USTALENIA|DO DODANIA|\bTODO\b|<!--|\{\{\w+\}\}", doc):
        problems.append(f"leftover marker: {match[0]}")

    blocks = re.findall(r"^([ \t]*)```python\n(.*?)^\1```", doc, re.M | re.S)
    for number, (indent, body) in enumerate(blocks, 1):
        code = "\n".join(line[len(indent):] for line in body.split("\n"))
        try:
            compile(code, f"block {number}", "exec")
        except SyntaxError as error:
            problems.append(f"python block {number}: {error.msg} (line {error.lineno})")

    exercises = [s for s in secs if s.startswith("I")]
    if lab_sections and exercises and exercises[-1] not in lab_sections:
        problems.append(f"last exercise is {exercises[-1]}, the lab is in {sorted(lab_sections)}")

    print(f"{name}: {rows} inventory rows, {len(blocks)} python blocks, {len(problems)} problems")
    for problem in problems:
        print("  -", problem)
    return not problems


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    results = [check(Path(sys.argv[1]), Path(p)) for p in sys.argv[2:]]
    sys.exit(0 if all(results) else 1)
