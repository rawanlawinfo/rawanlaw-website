# Content edited through the admin panel (Pages CMS, app.pagescms.org), loaded by build.py with exec(..., globals()).
# The admin panel saves JSON files under content/; this file turns them into website pages.
#   content/insights/*.json  -> legal insights (blog posts), listed first on the Insights page
#   content/people/*.json    -> partners and team, shown on the Our people page
#   content/qa/*.json        -> questions answered, shown on the Legal help page

import html as _html, re as _re

def _cms_load(folder):
    d = OUT / "content" / folder
    items = []
    if d.is_dir():
        for f in sorted(d.glob("*.json")):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            if isinstance(data, dict) and not data.get("draft"):
                items.append(data)
    return items

def _slugify(t):
    s = _re.sub(r"[^a-z0-9]+", "-", str(t).lower()).strip("-")
    return s[:70].rstrip("-") or "post"

def _img_path(p):
    p = str(p or "").strip().lstrip("/")
    return p if p and not p.startswith(("http:", "https:", "javascript:")) else ""

def post_img(i):
    if isinstance(i, int):
        return f"assets/img/insight-{i}.jpg"
    return _img_path(i) or "assets/img/og-image.jpg"

def cms_load_insights():
    taken = {p[1] for p in POSTS}
    new = []
    import datetime as _cdt
    today = (_cdt.datetime.now(_cdt.timezone.utc) + _cdt.timedelta(hours=5)).date().isoformat()
    for d in sorted(_cms_load("insights"), key=lambda x: str(x.get("date", "")), reverse=True):
        if str(d.get("date", ""))[:10] > today:
            continue  # scheduled for a later date
        title = str(d.get("title", "")).strip()
        body = str(d.get("body", "")).strip()
        if not title or not body:
            continue
        slug = "insight-" + _slugify(title)
        while slug in taken:
            slug += "-2"
        taken.add(slug)
        new.append((_img_path(d.get("image")) or "assets/img/og-image.jpg", slug, _html.escape(str(d.get("topic") or "Legal insight")), _html.escape(title), body))
    POSTS[0:0] = new

def cms_people():
    people = sorted(_cms_load("people"), key=lambda x: (float(x.get("order") or 99), str(x.get("name", ""))))
    if not people:
        return ""
    cards = ""
    for p in people:
        name = _html.escape(str(p.get("name", "")).strip())
        if not name:
            continue
        role = _html.escape(str(p.get("role", "")).strip())
        img = _img_path(p.get("photo"))
        pic = f'<img src="{img}" alt="{name}" style="width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:6px;margin-bottom:14px" loading="lazy">' if img else ""
        cards += f'<article class="card">{pic}<h3>{name}</h3><p><b>{role}</b></p>{str(p.get("bio", ""))}</article>'
    return f"""<section class="band">
 <div class="wrap">
  <div class="intro"><span class="kicker">Our team</span><h2>Partners and associates</h2></div>
  <div class="grid">{cards}</div>
 </div>
</section>
"""

def cms_qa():
    qa = sorted(_cms_load("qa"), key=lambda x: str(x.get("date", "")), reverse=True)
    rows = ""
    for q in qa:
        question = _html.escape(str(q.get("question", "")).strip())
        answer = str(q.get("answer", "")).strip()
        if question and answer:
            rows += f"<h3>{question}</h3>{answer}"
    if not rows:
        return ""
    return f'<div class="prose" style="margin-top:34px"><h2>Questions we have answered</h2>{rows}<p class="note">General information, not legal advice. <a href="contact.html">Ask us about your own case</a>.</p></div>'
