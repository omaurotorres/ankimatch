import json
import sqlite3

# NOTE: hardcoded database, find the equivalent of this
# file in your computer to generate the correct
# anki_tag_hierarchy.json
# 
# db = ".local/share/Anki2/PINHEIROS/collection.anki2"

conn = sqlite3.connect(db)
cur = conn.cursor()

tags = set()

for (tag_string,) in cur.execute("SELECT tags FROM notes"):
    for tag in tag_string.split():
        tags.add(tag)

tree = {}

for tag in sorted(tags):
    parts = tag.split("::")

    node = tree
    for part in parts:
        node = node.setdefault(part, {})

# Export
with open("anki_tag_hierarchy.json", "w", encoding="utf-8") as f:
    json.dump(tree, f, indent=2, ensure_ascii=False)

print(f"Exported {len(tags)} tags.")
