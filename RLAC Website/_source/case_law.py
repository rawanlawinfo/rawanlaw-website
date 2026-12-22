# Case summaries: a searchable library of Pakistani judgments, each summarised in a fixed format
# (Case, Facts, Issue, Law, Holding and Reasoning, Order).
# Loaded by build.py with exec(..., globals()). Data: content/cases/*.json, each file a JSON list of cases.
# Fields: case, citation, court, year, area, judge (optional), keywords (list), facts, issue, law,
# holding, order, source (link to the full judgment, optional). Set "hold": true to keep one off the site.

import html as _ch

def _cl_slug(c):
    s = _re.sub(r"[^a-z0-9]+", "-", (c["case"] + " " + c["citation"]).lower()).strip("-")
    return "case-" + s[:80].rstrip("-")

def _cl_load():
    d = OUT / "content" / "cases"
    items = []
    if d.is_dir():
        for f in sorted(d.glob("*.json")):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception as ex:
                print("case file skipped:", f.name, ex)
                continue
            items += [c for c in data if isinstance(c, dict) and not c.get("hold") and c.get("case") and c.get("citation")]
    seen, out = set(), []
    for c in items:
        s = _cl_slug(c)
        if s in seen:
            continue
        seen.add(s)
        c["_slug"] = s
        out.append(c)
    return sorted(out, key=lambda c: (c.get("area", ""), -int(c.get("year") or 0), c["case"]))

def case_law_callout():
    n = len(_cl_load())
    if not n:
        return ""
    return (f'<p class="callout"><b>Case summaries:</b> {n} Pakistani judgments summarised in a standard format '
            f'(facts, issue, law, holding, order), searchable by subject and court. <a href="case-summaries.html">Search the case library &rarr;</a></p>')

def _cl_text(t):
    return " ".join(t) if isinstance(t, list) else str(t)

def _cl_paras(t):
    ps = t if isinstance(t, list) else str(t).split(chr(10))
    return "".join(f"<p>{_ch.escape(str(p).strip())}</p>" for p in ps if str(p).strip())

def build_case_law():
    cases = _cl_load()
    e = _ch.escape
    out = []
    for c in cases:
        slug = c["_slug"]
        title = f'{c["case"]}, {c["citation"]}'
        kw = ", ".join(c.get("keywords") or [])
        judge = f'<br>Author judge: {e(c["judge"])}' if c.get("judge") else ""
        meta = (f'<br>Case No.: {e(c["case_no"])}' if c.get("case_no") else "") + (f'<br>Bench: {e(c["bench"])}' if c.get("bench") else "")
        principle = f'<p class="callout"><b>Principle:</b> {e(c["principle"])}</p>' if c.get("principle") else ""
        args = f'<h2>Arguments</h2>{_cl_paras(c["arguments"])}' if c.get("arguments") else ""
        kp = c.get("key_passages") or []
        quotes = ('<h2>Key extracts from the judgment</h2>' + "".join(
            f'<blockquote style="border-left:3px solid #C29E5C;margin:0 0 1em;padding:.4em 1em;font-style:italic">{e(q.get("text", ""))}'
            f'<br><small style="font-style:normal">Para {e(str(q.get("para", "")))}</small></blockquote>' for q in kp if isinstance(q, dict))) if kp else ""
        prec = ('<h2>Precedents relied on</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in c["precedents"]) + "</ul>") if c.get("precedents") else ""
        src = f'<p><a href="{e(c["source"])}" target="_blank" rel="noopener nofollow">Read the full judgment &rarr;</a></p>' if str(c.get("source", "")).startswith("https://") else ""
        related = [x for x in cases if x.get("area") == c.get("area") and x is not c][:5]
        rel = "".join(f'<li><a href="{x["_slug"]}.html">{e(x["case"])}</a><br><small>{e(x["citation"])}</small></li>' for x in related)
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": title[:110], "about": c.get("area", ""),
              "keywords": kw, "inLanguage": "en-PK", "url": SITE_URL + "/" + slug,
              "author": {"@type": "Person", "name": "Waqar Ahmad Rawan", "url": SITE_URL + "/founder.html"},
              "publisher": {"@type": "LegalService", "name": FIRM, "logo": SITE_URL + "/assets/img/logo-512.png"}}
        body = phead(e(c["case"]), f'{e(c["citation"])} · {e(c["court"])} · {e(str(c.get("year", "")))}',
                     f'<a href="case-summaries.html">Case summaries</a> / {e(c.get("area", ""))}') + f"""
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr)">
  <div class="prose case-sum">
   <h2>Case</h2><p><b>{e(c["case"])}</b><br>{e(c["citation"])}<br>{e(c["court"])}, {e(str(c.get("year", "")))}{meta}{judge}</p>
   {principle}
   <h2>Facts</h2>{_cl_paras(c["facts"])}
   <h2>Issue</h2>{_cl_paras(c["issue"])}
   <h2>Law</h2>{_cl_paras(c["law"])}
   {args}
   <h2>Holding and reasoning</h2>{_cl_paras(c["holding"])}
   {quotes}
   {prec}
   <h2>Order</h2>{_cl_paras(c["order"])}
   {src}
   <p class="note">Subject: {e(c.get("area", ""))}{". Keywords: " + e(kw) if kw else ""}</p>
   <p class="disc">Research summary for education, not legal advice. Verify against the official report before relying on it. For advice on your own matter, <a href="contact.html">contact us</a>.</p>
  </div>
  <aside class="card"><h3>Related cases</h3><ul style="padding-left:1.1em">{rel or "<li>More coming soon</li>"}</ul>
   <p style="margin-top:1em"><a href="case-summaries.html">Search all case summaries &rarr;</a></p>
   <div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div></aside>
 </div>
</section>
"""
        page(slug + ".html", title[:90], f'{c["case"]}, {c["citation"]} ({c["court"]}): facts, issue, law, holding and order. {c.get("area", "")} case summary.'[:300],
             body, f'<script type="application/ld+json">{json.dumps(ld)}</script>' + chr(10), active="case-summaries.html")
        out.append(slug + ".html")

    areas = sorted({c.get("area", "") for c in cases if c.get("area")})
    courts = sorted({c.get("court", "") for c in cases if c.get("court")})
    opt = lambda xs: "".join(f'<option value="{e(x)}">{e(x)}</option>' for x in xs)
    items = "".join(
        f'<li class="cs-item" data-area="{e(c.get("area", ""))}" data-court="{e(c.get("court", ""))}">'
        f'<span class="kicker">{e(c.get("area", ""))} · {e(c["court"])} · {e(str(c.get("year", "")))}</span><br>'
        f'<a href="{c["_slug"]}.html"><b>{e(c["case"])}</b></a> <small>{e(c["citation"])}</small><br>'
        f'<small>{e(_cl_text(c["issue"])[:220])}{"..." if len(_cl_text(c["issue"])) > 220 else ""}</small>'
        f'<span hidden>{e(" ".join(c.get("keywords") or []))}</span></li>' for c in cases)
    sel = 'style="padding:11px 12px;border:1px solid #c9c4b8;border-radius:6px;font:inherit;max-width:100%"'
    listing = (f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:8px">'
               f'<input id="cssearch" type="search" placeholder="Search by issue, section, party or keyword, e.g. 497 CrPC, khula, specific performance" '
               f'style="flex:1 1 320px;padding:12px 14px;border:1px solid #c9c4b8;border-radius:6px;font:inherit">'
               f'<select id="csarea" {sel}><option value="">All subjects</option>{opt(areas)}</select>'
               f'<select id="cscourt" {sel}><option value="">All courts</option>{opt(courts)}</select></div>'
               f'<p class="note" id="cscount">{len(cases)} case summaries</p>'
               f'<ul style="list-style:none;padding:0;display:grid;gap:18px">{items}</ul>'
               "<script>(function(){var q=document.getElementById('cssearch'),a=document.getElementById('csarea'),c=document.getElementById('cscourt'),n=document.getElementById('cscount');"
               "function f(){var s=q.value.toLowerCase().trim(),k=0;document.querySelectorAll('.cs-item').forEach(function(li){"
               "var ok=(!s||li.textContent.toLowerCase().indexOf(s)>=0)&&(!a.value||li.dataset.area===a.value)&&(!c.value||li.dataset.court===c.value);"
               "li.hidden=!ok;if(ok)k++;});n.textContent=k+' case summaries';}"
               "[q,a,c].forEach(function(x){x.addEventListener('input',f);x.addEventListener('change',f);});})();</script>") if cases else '<p class="callout">The first case summaries are being added.</p>'
    body = phead("Case summaries", "Pakistani judgments summarised in a standard format: case, facts, issue, law, holding and reasoning, and order. Search by subject, court, section or keyword.",
                 '<a href="insights.html">Legal insights</a> / Case summaries') + f"""
<section class="band">
 <div class="wrap">
  {listing}
  <p class="note">Research summaries for education, not legal advice. Verify against the official law report before relying on any case.</p>
 </div>
</section>
"""
    page("case-summaries.html", "Case summaries: Pakistani judgments by subject", "Searchable summaries of Supreme Court and High Court judgments of Pakistan: facts, issue, law, holding and order. Criminal, family, property, constitutional, service, tax and more.", body, active="case-summaries.html")
    return ["case-summaries.html"] + out
