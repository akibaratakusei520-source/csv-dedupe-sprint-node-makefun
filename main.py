"""Writes the Node.js CSV-dedupe program text to /output/entry.txt."""

import os

TEXT = """// main.mjs: header once, exact duplicate rows dropped, first occurrence kept.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
const file = readdirSync("/input").filter((name) => name.endsWith(".in"))[0];
const lines = readFileSync("/input/" + file, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line
const seen = new Set();
const out = [lines[0]];
for (const line of lines.slice(1)) {
  if (!seen.has(line)) { seen.add(line); out.push(line); }
}
mkdirSync("/output", { recursive: true });
writeFileSync("/output/" + file.replace(/\\.in$/, ".out"), out.join("\\n") + "\\n");
"""


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
