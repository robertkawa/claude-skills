"""Insert the lab section into a tutorial with code copied verbatim from the lab page.

Usage: python insert_lab.py <tutorial> <saved-lab.md> <template.md> <heading-prefix>

In the template write {{py1}}, {{sql1}}, {{bash1}}, ... where a lab code block goes:
the number counts blocks of that language in order of appearance on the lab page.
The template is inserted before the '---' that precedes <heading-prefix>
(for example "# CZĘŚĆ G"). Fails when a lab block is not used, so nothing is dropped.
"""
import re
import sys
import textwrap

if len(sys.argv) != 5:
    sys.exit(__doc__)
sys.stdout.reconfigure(encoding="utf-8")
tutorial, lab, template, before = sys.argv[1:5]


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


counts, blocks = {}, {}
for match in re.finditer(r"^([ \t]*)```[ \t]*(\w+)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", read(lab), re.M | re.S):
    lang = {"python": "py"}.get(match[2], match[2])
    counts[lang] = counts.get(lang, 0) + 1
    body = textwrap.dedent(match[3]).rstrip()
    blocks[f"{lang}{counts[lang]}"] = f"```{match[2]}\n{body}\n```"
print("lab blocks:", counts)

section = read(template)
used = set(re.findall(r"\{\{(\w+)\}\}", section))
if unused := sorted(set(blocks) - used):
    sys.exit(f"lab blocks missing from the template: {unused}")
section = re.sub(r"\{\{(\w+)\}\}", lambda m: blocks[m[1]], section)

with open(tutorial, "rb") as handle:
    raw = handle.read()
newline = "\r\n" if b"\r\n" in raw else "\n"
text = raw.decode("utf-8").replace("\r\n", "\n")
marker = re.compile(r"\n---\n\n(?=" + re.escape(before) + ")")
if len(marker.findall(text)) != 1:
    sys.exit(f"expected exactly one '---' followed by: {before}")
text = marker.sub(lambda m: "\n" + section.rstrip() + "\n" + m[0], text)
with open(tutorial, "w", encoding="utf-8", newline=newline) as handle:
    handle.write(text)
print("inserted")
