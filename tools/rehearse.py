"""Assemble one offline, data-only teaching comparison using trusted templates."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
import unicodedata

BASE = Path(__file__).resolve().parents[1]
PACK = Path("chapters/06/dipakam/08/green.json")


def expect(ok, message):
    if not ok:
        raise ValueError(message)


def unique(items):
    obj = dict(items)
    expect(len(obj) == len(items), "Duplicate JSON key")
    return obj


def validate(data):
    def exact(obj, keys):
        expect(type(obj) is dict and set(obj) == set(keys.split()), "Expected fields " + keys)

    def line(text):
        expect(type(text) is str and text.strip() and len(text) <= 240, "Use 1 to 240 characters per line")
        expect(not re.search(r"[<>]|https?:|www\.", text, re.I), "Use plain text without links")
        expect(not any(unicodedata.category(c) in ("Cc", "Cs", "Cf") and c not in "\u200c\u200d"
                       for c in text), "Unexpected control character")

    def pair(obj, key):
        phrases = obj[key]
        expect(type(phrases) is list and len(phrases) == 2, "Need English and Hindi for " + key)
        for text in phrases:
            line(text)

    exact(data, "goal edition routes check")
    expect(data["goal"] == "vi.08.colour.green", "Wrong pilot goal")
    expect(data["edition"] == "Class VI · Dīpakam · 08 · pp. 89–97", "Unexpected source reference")
    routes = data["routes"]
    expect(type(routes) is list and len(routes) == 2, "Expected two sample routes")
    for route, key in zip(routes, ("paint", "echo")):
        exact(route, "id name title prompt hint success theory")
        expect(route["id"] == key, "Unexpected route")
        for field in route.keys() - {"id"}:
            pair(route, field)
    exact(data["check"], "title prompt hint success")
    for field in data["check"]:
        pair(data["check"], field)


def read_pack(root):
    p = root.resolve(strict=True)
    for part in PACK.parts:
        p = p / part
        expect(not p.is_symlink() and not getattr(p, "is_junction", lambda: False)(), "Unexpected link")
    expect(p.is_file() and p.stat().st_size <= 16384, "Expected a small JSON pack")
    raw = p.read_bytes()
    data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    validate(data)
    return data, hashlib.sha256(raw).hexdigest()


def render(root):
    data, digest = read_pack(root)
    html = (BASE / "review" / "player.html").read_text(encoding="utf-8-sig")
    expect(html.count("@@PACK@@") == 1, "Missing data slot")
    encoded = json.dumps(data, ensure_ascii=True).replace("<", r"\u003c")
    return html.replace("@@REV@@", digest[:12]).replace("@@PACK@@", encoded), digest


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=BASE, help="Data checkout only")
    cli.add_argument("--check", action="store_true", help="Validate without writing a file")
    args = cli.parse_args()
    try:
        doc, sha = render(args.root)
        print("Validated", PACK.as_posix(), "SHA-256", sha)
        if not args.check:
            dest = BASE / "out" / "compare.html"
            expect(not dest.parent.is_symlink() and not dest.is_symlink(), "Unexpected output link")
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(doc, encoding="utf-8")
            print(dest.as_uri())
    except (OSError, ValueError, RecursionError) as err:
        sys.exit(str(err))
