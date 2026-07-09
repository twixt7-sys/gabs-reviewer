import json, os
base = os.path.join(os.path.dirname(__file__), "data")
nav = json.load(open(os.path.join(base, "nav.json"), encoding="utf-8"))
q = json.load(open(os.path.join(base, "quizzes.json"), encoding="utf-8"))
print("quiz total", len(q["general"]))
print("sections", len(nav["sections"]))
for s in nav["sections"]:
    d = json.load(open(os.path.join(base, s["file"]), encoding="utf-8"))
    print(s["id"], "blocks", len(d.get("blocks", [])), "flash", len(d.get("flashcards", [])))
