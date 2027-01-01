"""Build the reading list from reviewed, explicitly public records. No network."""
import argparse
import hashlib
import html
import json
import re
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- works:start -->", "<!-- works:end -->"


def require(ok, message):
    if not ok:
        raise ValueError(message)


# Fingerprints keep private workspace names out of this public file.
# Match variants in URLs, paths and prose, including encoded separators.
PRIVATE = {
    14: "f4266d1c44b94fbed552d67c49650b4d23fbb334d24c744b782f3cd3a910a80d",
    20: "b1ae247f7e2273d14ab294d6e3478418605dd3b73756eac7d36e83af9b6cd107",
}
PRIVATE_MARKERS = re.compile(
    r"file:/|[a-z]:\\|@gmail\.com|medium\.com/(?:me/|p/[^/]+/edit)|friends_link|"
    r"[?&](?:sk|token)=|mail\.google\.com|github_pat_|-----BEGIN .*PRIVATE KEY",
    re.I,
)


def public_text(text, *, check_markers=True):
    for _ in range(4):
        decoded = unicodedata.normalize("NFKC", html.unescape(unquote(text)))
        if decoded == text:
            break
        text = decoded
    if check_markers and PRIVATE_MARKERS.search(text):
        return False
    compact = re.sub("[^a-z0-9]", "", text.casefold())
    for hit in re.finditer("ieh", compact):
        for length, fingerprint in PRIVATE.items():
            candidate = compact[hit.start():hit.start() + length]
            if hashlib.sha256(candidate.encode()).hexdigest() == fingerprint:
                return False
    return True


def review(root=ROOT):
    for item in root.rglob("*"):
        rel = item.relative_to(root)
        if rel.parts[0] == ".git":
            continue
        require(not item.is_symlink() and item.resolve() == item.absolute(), "Linked archive path")
        require(public_text(rel.as_posix()), "Private material in path")
        if item.is_file() and (item.suffix.lower() in {".md", ".json", ".py"} or
                               rel.as_posix() in {"LICENSE", ".gitattributes", ".gitignore"}):
            # The scanner itself contains literal markers, but never workspace names.
            scanner = rel.as_posix() == "scripts/check_archive.py"
            require(public_text(item.read_text("utf8"), check_markers=not scanner),
                    "Review private material " + str(rel))

    catalog = json.loads((root / "catalog.json").read_text("utf8"))
    require(public_text(json.dumps(catalog, ensure_ascii=False)), "Review private material in decoded catalog")
    require(catalog["author"] == "Jacob Sha" and catalog["orcid"] == "https://orcid.org/0009-0002-0142-2048", "Attribution")
    rows = catalog["works"]
    paths, links, ids, assets = set(), set(), set(), set()
    listing = []
    for r in sorted(rows, key=lambda r: (r["date"], r["id"]), reverse=True):
        key, path = r["id"], r["archive"]
        require(re.fullmatch(r"ESSAY-\d{3,}", key) and key not in ids, key)
        ids.add(key)
        require(date.fromisoformat(r["date"]).isoformat() == r["date"] and
                re.fullmatch("articles/" + r["date"] + r"-[a-z0-9-]+\.md", path) and path not in paths, path)
        paths.add(path)
        body = (root / path).read_text("utf8")
        require("Jacob Sha" in body and r["date"] in body and r["visibility"] == "public", key)
        require(set(r["title"]) == set(r["editions"]) and set(r["title"]) <= set(r["sections"]) <= {"zh", "en"}, key)
        originals, copies = [], []
        for lang, url in r["editions"].items():
            u = urlsplit(url)
            token = url
            if u.hostname == "medium.com":
                require(re.fullmatch(r"/@jacobsha_macro/[^/]+-[a-f0-9]{12}", u.path) and not u.query, url)
                token = u.path[-12:]
            title = r["title"][lang]
            require(title and title in body and not re.search(r"[\n|\[\]]", title), key)
            require(u.scheme == "https" and u.hostname and not u.username and url in body and token not in links, key)
            links.add(token)
            originals.append(f"[{title}]({url})")
        for lang, anchor in r["sections"].items():
            headings = [h.lower().replace(" ", "-") for h in re.findall(r"^## (.+)$", body, re.M)]
            require(anchor in headings, key + " section " + anchor)
            label = {"en": "English", "zh": "中文"}[lang]
            copies.append(f"[{label}]({path}#{anchor})")
        for filename in re.findall(r"!\[[^\]]+\]\(\.\./assets/([^)]+)\)", body):
            require(re.fullmatch(r"[A-Za-z0-9._-]+\.(png|jpg|webp)", filename), filename)
            assets.add("assets/" + filename)
        listing.append(f"| {r['date']} | {' · '.join(originals)} | {r['venue']} | {' · '.join(copies)} |")
    allowed = paths | assets | {"README.md", "catalog.json", "LICENSE", "AGENTS.md", ".gitattributes",
                                 ".gitignore", "scripts/check_archive.py"}
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if rel.parts[0] == ".git":
            continue
        require(not p.is_symlink(), "Linked path " + str(rel))
        if p.is_file():
            require(rel.as_posix() in allowed, "Unreviewed file " + str(rel))
    require(all((root / p).is_file() for p in assets), "Missing image")
    result = "\n".join(listing)
    require(public_text(result), "Review generated table")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update only the marked table rows")
    args = parser.parse_args()
    listing = review()
    page = ROOT / "README.md"
    text = page.read_text("utf8")
    require(text.count(START) == text.count(END) == 1 and text.index(START) < text.index(END), "Table markers")
    table = "| Date 日期 | Published editions 发表版本 | Venue 平台 | Archive 归档 |\n|---|---|---|---|\n" + listing
    updated = text.split(START)[0] + START + "\n\n" + table + "\n\n" + END + text.split(END)[1]
    if updated != text and args.write:
        page.write_text(updated, "utf8")
    else:
        require(updated == text, "Stale listing. Review and run with --write")
    print("Public archive OK", len(table.splitlines()) - 2)
