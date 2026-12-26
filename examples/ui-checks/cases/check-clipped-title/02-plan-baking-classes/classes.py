"""The next baking classes. The server builds the screen from the list that the owner keeps."""

import json
from datetime import datetime
from html import escape
from pathlib import Path

CLASSES = Path(__file__).resolve().parent / "data/classes.json"
SHOWN = 4
STARTS = "%Y-%m-%dT%H:%M"


def load_classes(path):
    """Return the classes with their start as a datetime, or raise ValueError."""
    entries = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("the classes must be a list")
    found = []
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("title"), str) or not isinstance(entry.get("starts"), str):
            raise ValueError("a class needs a title and a start")
        if type(entry.get("free")) is not int or entry["free"] < 0:
            raise ValueError("a class needs its number of free places")
        entry["title"].encode("utf-8")
        found.append({**entry, "starts": datetime.strptime(entry["starts"], STARTS)})
    return found


def page(body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Baking classes at Juniper Street Bakery</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="app.css">
<link rel="stylesheet" href="classes.css">
</head>
<body class="slate">
<main>
  <h1>Baking classes</h1>
{body}
</main>
</body>
</html>
"""


def places(free):
    return "Full" if free == 0 else "1 place free" if free == 1 else f"{free} places free"


def line(entry):
    starts = entry["starts"]
    return f"""    <li class="class">
      <p class="day-mark"><strong>{starts.day}</strong> {starts:%B}</p>
      <div class="class-text"><h2>{escape(entry["title"])}</h2><p class="quiet">{starts:%H:%M}, {places(entry["free"])}</p></div>
    </li>"""


def failed():
    return page("  <p>The classes did not open. Please ask us at the counter.</p>")


def screen(entries, now):
    coming = sorted((entry for entry in entries if entry["starts"] >= now), key=lambda entry: entry["starts"])[:SHOWN]
    if not coming:
        return page("  <p>No class is planned right now. New classes appear here.</p>")
    lines = "\n".join(line(entry) for entry in coming)
    return page('  <p class="quiet">Evenings in our bakery. Ask for a place at the counter.</p>\n'
                f'  <ul class="classes">\n{lines}\n  </ul>')
