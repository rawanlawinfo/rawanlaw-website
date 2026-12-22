# "Law of the day": the 100 Days of Law case series, released on the website one post a day.
# Loaded by build.py with exec(..., globals()). Data: content/daily/days.json (one entry per day).
# A post goes live at 8:00 PM Pakistan time on its date. A daily GitHub Action rebuilds the site
# just after 8 PM, so each post appears on its own. Set "hold": true on an entry to keep it off the site.

import datetime as _dt, html as _h

def _dl_now():
    return _dt.datetime.now(_dt.timezone.utc).replace(tzinfo=None) + _dt.timedelta(hours=5)

def _dl_slug(d):
    s = _re.sub(r"[^a-z0-9]+", "-", d["title"].lower()).strip("-")
    return "law-of-the-day-" + "-".join(s.split("-")[:9])

def _dl_live():
    f = OUT / "content" / "daily" / "days.json"
    if not f.is_file():
        return [], []
    data = json.loads(f.read_text(encoding="utf-8"))
    now = _dl_now()
    live = [d for d in data if not d.get("hold") and now >= _dt.datetime.fromisoformat(d["date"] + "T20:00:00")]
    upcoming = [d for d in data if not d.get("hold") and d not in live]
    return sorted(live, key=lambda d: d["date"], reverse=True), sorted(upcoming, key=lambda d: d["date"])

def _dl_date(d):
    return _dt.date.fromisoformat(d["date"]).strftime("%d %B %Y").lstrip("0")

def daily_law_callout():
    live, up = _dl_live()
    if live:
        d = live[0]
        return (f'<p class="callout"><b>Law of the day:</b> <a href="{_dl_slug(d)}.html">{_h.escape(d["title"])}</a>. '
                f'A real Pakistani case explained in plain language, every evening at 8 PM. <a href="law-of-the-day.html">All cases &rarr;</a></p>')
    if up:
        return f'<p class="callout"><b>Law of the day</b> starts on {_dl_date(up[0])}: a real Pakistani case explained in plain language, every evening at 8 PM.</p>'
    return ""

def build_daily_law():
    live, up = _dl_live()
    out = []
    for k, d in enumerate(live):
        slug = _dl_slug(d)
        e = _h.escape
        title, cat = e(d["title"]), e(d["cat"])
        facts = "".join(f"<p>{e(p)}</p>" for p in d["facts"])
        img = next((f"assets/img/daily/Day{d['day']:03d}.{x}" for x in ("jpg", "png") if (OUT / f"assets/img/daily/Day{d['day']:03d}.{x}").is_file()), "")
        pic = f'<img src="{img}" alt="{title}" width="864" height="1080" loading="lazy" style="width:100%;height:auto;border-radius:8px;margin-bottom:1em">' if img else ""
        newer = live[k - 1] if k > 0 else None
        older = live[k + 1] if k + 1 < len(live) else None
        nav = "".join(x for x in [
            f'<a class="btn dark" href="{_dl_slug(older)}.html">&larr; Previous case</a>' if older else "",
            f'<a class="btn dark" href="{_dl_slug(newer)}.html">Next case &rarr;</a>' if newer else ""])
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "datePublished": d["date"],
              "articleSection": d["cat"], "inLanguage": "en-PK", "url": SITE_URL + "/" + slug,
              "author": {"@type": "Person", "name": "Waqar Ahmad Rawan", "url": SITE_URL + "/founder.html"},
              "publisher": {"@type": "LegalService", "name": FIRM, "logo": SITE_URL + "/assets/img/logo-512.png"}}
        body = phead(title, f"{cat} · Law of the day, {_dl_date(d)}", f'<a href="law-of-the-day.html">Law of the day</a> / {cat}') + f"""
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr)">
  <div class="prose">
   <h2>The law</h2><p>{e(d["law"])}</p>
   <h2>Case in point</h2>
   <p><b>{e(d["cite"])}</b><br>Outcome: {e(d["outcome"])}</p>
   {facts}
   <h2>What this means for you</h2><p>{e(d["meaning"])}</p>
   <p class="disc">General information, not legal advice. Case summaries are for education; check the official report. For advice on your own situation, <a href="contact.html">contact us</a>.</p>
   <div class="btns">{nav}</div>
  </div>
  <aside class="card">{pic}<h3>Questions about this?</h3><p>Message us on WhatsApp or book a consultation.</p>
   <div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
   <p style="margin-top:1em"><a href="law-of-the-day.html">All cases &rarr;</a><br><a href="legal-help.html">Find your legal problem &rarr;</a></p></aside>
 </div>
</section>
"""
        page(slug + ".html", d["title"], f'{d["cat"]}: {d["title"]}. A Pakistani case explained in plain language by Rawan Law (RLAC).', body,
             f'<script type="application/ld+json">{json.dumps(ld)}</script>' + chr(10), active="insights.html")
        out.append(slug + ".html")

    if live:
        items = "".join(
            f'<li class="dl-item"><span class="kicker">{_h.escape(d["cat"])} · {_dl_date(d)}</span><br>'
            f'<a href="{_dl_slug(d)}.html"><b>{_h.escape(d["title"])}</b></a><br><small>{_h.escape(d["cite"])}</small></li>' for d in live)
        listing = ('<p><input id="dlsearch" type="search" placeholder="Search cases, e.g. bail, khula, tenant, cheque" '
                   'style="width:100%;max-width:560px;padding:12px 14px;border:1px solid #c9c4b8;border-radius:6px;font:inherit"></p>'
                   f'<ul class="dl-list" style="list-style:none;padding:0;display:grid;gap:18px">{items}</ul>'
                   "<script>(function(){var i=document.getElementById('dlsearch');if(!i)return;i.addEventListener('input',function(){"
                   "var q=i.value.toLowerCase().trim();document.querySelectorAll('.dl-item').forEach(function(li){"
                   "li.hidden=!!q&&li.textContent.toLowerCase().indexOf(q)<0;});});})();</script>")
    else:
        listing = f'<p class="callout">The first case goes up on {_dl_date(up[0]) if up else "soon"} at 8 PM.</p>'
    nxt = f'<p class="note">A new case is added every evening at 8 PM Pakistan time. Also on our <a href="{FB}" target="_blank" rel="noopener">Facebook</a>, <a href="{IG}" target="_blank" rel="noopener">Instagram</a> and <a href="{LI}" target="_blank" rel="noopener">LinkedIn</a>.</p>'
    body = phead("Law of the day", "One real case from the courts of Pakistan every day, explained in plain language: what the law says, what the court decided and what it means for you.", '<a href="insights.html">Legal insights</a> / Law of the day') + f"""
<section class="band">
 <div class="wrap">
  {listing}
  {nxt}
  <p class="note">General information, not legal advice. Case summaries are for education; check the official report.</p>
 </div>
</section>
"""
    page("law-of-the-day.html", "Law of the day: Pakistani cases explained", "A real Pakistani court case every day, explained in plain language: constitutional rights, criminal law, family, property, tenancy, employment, tax and more.", body, active="insights.html")
    return ["law-of-the-day.html"] + out
