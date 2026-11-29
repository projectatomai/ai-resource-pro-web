"""Build the dependency-free AI Resource Pro static source edition."""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
LIVE = "https://airesourcepro.com"
NAV = [("/tutorials/", "Tutorials"), ("/getting-started/", "Getting started"), ("/videos/", "Videos"), ("/about/", "About")]
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")

def e(value):
    return html.escape(str(value), quote=True)

def page(path, title, subtitle, body, current=""):
    target = OUT / path.lstrip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    nav = "".join(f'<a href="{url}"'+(' aria-current="page"' if url == current else '')+f'>{label}</a>' for url,label in NAV)
    target.write_text(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex"><meta name="description" content="{e(subtitle)}">
  <title>{e(title)} · AI Resource Pro</title>
  <link rel="icon" type="image/svg+xml" href="/assets/airp-mark.svg">
  <link rel="stylesheet" href="/assets/site.css"><script src="/assets/catalog.js" defer></script>
</head>
<body>
  <a href="#main" class="skip">Skip to content</a>
  <header><div class="wrap top"><a class="brand" href="/" aria-label="AI Resource Pro home"><img src="/assets/airp-mark.svg" width="32" height="32" alt="">AI Resource <small>PRO</small></a><nav aria-label="Main">{nav}</nav></div></header>
  <main class="wrap" id="main">{body}</main>
  <footer><div class="wrap"><span>AI Resource Pro · Static source edition</span><a href="{LIVE}">Visit the live site</a><a href="https://projectatom.ai/">Project ATOM</a></div></footer>
</body></html>
""", encoding="utf-8")

def hero(label, title, description):
    return f'<section class="hero"><p class="eyebrow">{e(label)}</p><h1>{e(title)}</h1><p class="intro">{e(description)}</p></section>'

def cards(tutorials, tracks):
    return '<ul class="grid" id="tutorial-results">'+''.join(
        f'<li class="card" data-entry data-track="{e(t["track"])}" data-level="{e(t["level"])}" data-format="{e(t["format"])}">'
        f'<p class="eyebrow">{e(tracks[t["track"]]["name"])} · {e(t["level"])} · {e(t["minutes"])} min</p>'
        f'<h2><a href="{LIVE}/{e(t["track"])}/{e(t["slug"])}">{e(t["title"])}</a></h2>'
        f'<p>{e(t["description"])}</p><p class="format">{e(t["format"])} · Opens on AI Resource Pro</p></li>' for t in tutorials
    )+'</ul>'

def validate(catalog):
    tracks = {}
    for t in catalog["tracks"]:
        if not SLUG.fullmatch(t["slug"]) or t["slug"] in tracks:
            raise ValueError("Track slugs must be unique and lowercase")
        tracks[t["slug"]] = t
    seen = set()
    for t in catalog["tutorials"]:
        pair = (t["track"], t["slug"])
        if pair[0] not in tracks or not SLUG.fullmatch(pair[1]) or pair in seen:
            raise ValueError("Tutorial route is invalid or repeated")
        if t["level"] not in {"Beginner", "Intermediate", "Advanced"} or t["format"] not in {"Article", "Video + article"} or not 0 < t["minutes"] < 240:
            raise ValueError("Tutorial metadata is invalid")
        seen.add(pair)
    return tracks

def build():
    catalog = json.loads((ROOT/"content/catalog.json").read_text(encoding="utf-8"))
    tracks = validate(catalog)
    tutorials = catalog["tutorials"]
    shutil.copytree(ROOT/"assets", OUT/"assets", dirs_exist_ok=True)
    (OUT/"robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    intro = "Hands-on lessons for Claude, ChatGPT and Codex, agents that use a computer, and AI models you run on your own GPU."
    track_cards = '<ul class="grid">'+''.join(
        f'<li class="card"><p class="eyebrow">{e(t["name"])}</p><h2>{e(t["headline"])}</h2><p>{e(t["description"])}</p>'
        f'<a class="button secondary" href="/{e(t["slug"])}/">Explore {e(t["name"])}</a></li>' for t in tracks.values()
    )+'</ul>'
    page("/", "Learn AI by building with it", intro, hero("Tutorials and videos","Learn AI by building with it.",intro)+
         '<div class="actions"><a href="/tutorials/" class="button">Browse tutorials</a><a class="button secondary" href="/videos/">Watch the videos</a></div><h2 class="section-label">Four learning tracks</h2>'+track_cards)
    filters = """<section class="filters" data-filters hidden aria-label="Filter tutorials">
    <label>Search<input type="search" data-search placeholder="Search lessons"></label>
    <label>Track<select data-track><option value="">All tracks</option>%s</select></label>
    <label>Level<select data-level><option value="">Any level</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></label>
    <label>Format<select data-format><option value="">Any format</option><option>Article</option><option>Video + article</option></select></label></section>
    <p aria-live="polite" data-count></p>""" % ''.join(f'<option value="{e(s)}">{e(t["name"])}</option>' for s,t in tracks.items())
    desc = "Explore the public tutorials by topic, level or format."
    page("/tutorials/", "All AI tutorials", desc, hero("Learning library","All AI tutorials",desc)+filters+cards(tutorials,tracks), "/tutorials/")
    desc = "Find the published video walkthroughs on AI Resource Pro."
    page("/videos/", "AI video tutorials", desc, hero("Watch", "AI video tutorials",desc)+cards([t for t in tutorials if "Video" in t["format"]],tracks), "/videos/")
    desc = "Choose a small task, try one tutorial, and verify the result yourself."
    page("/getting-started/", "Getting started with AI", desc, hero("Start here","Getting started with AI",desc)+
         '<ol class="steps"><li><strong>Pick something small.</strong> Try a local demo or a task with sample data.</li><li><strong>Choose a track.</strong> ' +
         'Find a beginner guide in the <a href="/tutorials/">tutorial directory</a>.</li><li><strong>Check what changed.</strong> Read the result, run your tests and keep human approval for actions that affect other people.</li></ol>',
         "/getting-started/")
    desc = "AI Resource Pro is a free site for hands-on AI tutorials and a Project ATOM project."
    page("/about/", "About AI Resource Pro", desc, hero("About","About AI Resource Pro",desc)+
         '<p>This is the reproducible reference edition of the public site. It contains the course catalog, not account features, user data or media. Full lessons are linked on the <a href="'+LIVE+'">live site</a>.</p>', "/about/")
    for s,t in tracks.items():
        page("/"+s+"/", t["name"], t["description"], hero("Track",t["name"],t["description"])+cards([v for v in tutorials if v["track"]==s],tracks))
    print(f"Built {len(NAV)+len(tracks)+1} pages with {len(tutorials)} tutorial entries.")

if __name__ == "__main__":
    build()
