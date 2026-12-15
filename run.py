"""Run a practice file, wrapping pasted examples in Test.run() first.

Paste examples straight from the exercise, with no wrapper:

    findLargestNum([4, 5, 1, 3]) ➞ 5
    findLargestNum([300, 200, 600, 150]) ➞ 600

This script rewrites them in the file as:

    Test.run(\"\"\"
    findLargestNum([4, 5, 1, 3]) ➞ 5
    findLargestNum([300, 200, 600, 150]) ➞ 600
    \"\"\")

and then runs the file.

Usage: python3 run.py path/to/day1.py   (VS Code: press F5)
"""
import runpy
import sys
from pathlib import Path

ARROW = "➞"
START = 'Test.run("""'
END = '""")'


def is_example(line):
    return ARROW in line and not line.strip().startswith("#")


def wrap_examples(source):
    lines = source.split("\n")
    out = []
    inside_test_run = False
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Leave examples that are already wrapped alone.
        if inside_test_run:
            out.append(line)
            if stripped.endswith(END):
                inside_test_run = False
            i += 1
            continue
        if stripped.startswith(START):
            inside_test_run = not stripped.endswith(END)
            out.append(line)
            i += 1
            continue

        # A raw pasted example: collect it plus any following examples
        # (blank lines between them are allowed) and wrap the whole group.
        if is_example(line):
            end = i
            while end < len(lines) and (is_example(lines[end]) or not lines[end].strip()):
                end += 1
            while not lines[end - 1].strip():  # don't swallow trailing blank lines
                end -= 1
            out.append(START)
            out.extend(lines[i:end])
            out.append(END)
            i = end
            continue

        out.append(line)
        i += 1

    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 run.py path/to/file.py")

    path = Path(sys.argv[1]).resolve()
    source = path.read_text(encoding="utf-8")
    wrapped = wrap_examples(source)
    if wrapped != source:
        path.write_text(wrapped, encoding="utf-8")
        print(f"(wrapped pasted examples in Test.run() in {path.name})\n")

    sys.argv = [str(path)]
    runpy.run_path(str(path), run_name="__main__")


if __name__ == "__main__":
    main()
