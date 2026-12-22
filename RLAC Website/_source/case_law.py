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
        src = f'<p><b>Citation:</b> {e(c["citation"])} ({e(c["court"])}). For the full text, refer to the reported judgment in the law report cited.</p>'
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

    # ---------- library hub, subject pages and court pages
    def _s(x):
        return _re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
    def _short_court(x):
        return x.replace("Supreme Court of Pakistan", "Supreme Court").replace("Federal Constitutional Court of Pakistan", "Federal Constitutional Court")
    areas = sorted({c.get("area", "") for c in cases if c.get("area")})
    courts = sorted({c.get("court", "") for c in cases if c.get("court")}, key=lambda x: (0 if "Supreme" in x else 1 if "Constitutional" in x else 2, x))
    acount = {a: sum(1 for c in cases if c.get("area") == a) for a in areas}
    ccount = {k: sum(1 for c in cases if c.get("court") == k) for k in courts}
    idx = [{"c": c["case"], "t": c["citation"], "a": c.get("area", ""), "k": _short_court(c.get("court", "")), "y": c.get("year", ""),
            "u": c["_slug"], "w": " ".join(c.get("keywords") or []), "i": _cl_text(c.get("issue", ""))[:200]} for c in cases]
    (OUT / "cases-index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    css = """<style>
.cl-hero{background:var(--deep);color:#fff;padding:34px 0 30px}
.cl-hero h2{font-family:var(--serif);color:var(--gold-l);margin:0 0 6px;font-size:1.5rem}
.cl-search{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.cl-search input,.cl-search select{padding:14px 16px;border:1px solid var(--gold);border-radius:8px;font:inherit;background:#fff;color:#16231c}
.cl-search input{flex:1 1 380px;font-size:1.05rem}
.cl-stats{display:flex;gap:26px;flex-wrap:wrap;margin-top:16px;font-size:.95rem;color:var(--gold-l)}
.cl-stats b{font-family:var(--serif);font-size:1.6rem;color:#fff;display:block}
.cl-tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:14px 0 30px}
.cl-tile{display:block;padding:18px 18px 16px;border:1px solid var(--line);border-top:3px solid var(--gold);border-radius:10px;background:#fff;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
.cl-tile:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(0,0,0,.12)}
.cl-tile b{font-family:var(--serif);font-size:1.08rem;display:block;color:var(--deep)}
.cl-tile span{color:var(--muted);font-size:.9rem}
.cl-grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}
.cl-card{border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:10px;padding:16px 18px;background:#fff}
.cl-card .cit{display:inline-block;background:var(--deep);color:var(--gold-l);font-size:.8rem;padding:3px 9px;border-radius:20px;margin-bottom:8px;letter-spacing:.02em}
.cl-card a{color:var(--deep);text-decoration:none}.cl-card a:hover{text-decoration:underline}
.cl-card .meta{font-size:.8rem;color:var(--muted);text-transform:uppercase;letter-spacing:.04em;margin-top:6px}
.cl-card p{font-size:.92rem;color:#333;margin:8px 0 0}
.cl-more{display:block;margin:22px auto 0;padding:12px 26px;border:1px solid var(--gold);background:transparent;border-radius:30px;font:inherit;cursor:pointer}
.cl-bar{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 10px}
.cl-bar input,.cl-bar select{padding:11px 13px;border:1px solid #c9c4b8;border-radius:8px;font:inherit}
.cl-bar input{flex:1 1 300px}
.cl-h{font-family:var(--serif);color:var(--deep);margin:8px 0 4px}
</style>"""
    def card(c):
        return (f'<li class="cl-card" data-court="{e(c.get("court", ""))}" data-area="{e(c.get("area", ""))}" data-year="{e(str(c.get("year", "")))}">'
                f'<span class="cit">{e(c["citation"])}</span><br><a href="{c["_slug"]}.html"><b>{e(c["case"])}</b></a>'
                f'<div class="meta">{e(c.get("area", ""))} · {e(_short_court(c.get("court", "")))} · {e(str(c.get("year", "")))}</div>'
                f'<p>{e(_cl_text(c.get("principle") or c["issue"])[:230])}{"..." if len(_cl_text(c.get("principle") or c["issue"])) > 230 else ""}</p>'
                f'<span hidden>{e(" ".join(c.get("keywords") or []))}</span></li>')
    filt_js = ("<script>(function(){var q=document.getElementById('clq'),s=document.getElementById('cls'),y=document.getElementById('cly'),n=document.getElementById('cln'),m=document.getElementById('clmore'),lim=30;"
               "var items=[].slice.call(document.querySelectorAll('.cl-card'));"
               "function f(){var t=q.value.toLowerCase().trim(),k=0,shown=0;items.forEach(function(li){var key=s?(li.dataset[s.dataset.k]):'';"
               "var ok=(!t||li.textContent.toLowerCase().indexOf(t)>=0)&&(!s||!s.value||key===s.value)&&(!y.value||li.dataset.year===y.value);"
               "if(ok){k++;}li.hidden=!(ok&&k<=lim);});n.textContent=k+' judgments';m.hidden=k<=lim;}"
               "m.addEventListener('click',function(){lim+=30;f();});[q,y].concat(s?[s]:[]).forEach(function(x){x.addEventListener('input',function(){lim=30;f();});x.addEventListener('change',function(){lim=30;f();});});f();})();</script>")
    def listpage(fname, title, lead, crumb, sub, other_key, other_vals, other_label):
        years = sorted({str(c.get("year", "")) for c in sub if c.get("year")}, reverse=True)
        sel2 = (f'<select id="cls" data-k="{other_key}"><option value="">{other_label}</option>' +
                "".join(f'<option value="{e(v)}">{e(_short_court(v))}</option>' for v in other_vals if any(c.get(other_key) == v for c in sub)) + '</select>')
        body = phead(title, lead, crumb) + css + f"""
<section class="band"><div class="wrap">
 <div class="cl-bar"><input id="clq" type="search" placeholder="Search within these judgments: citation, party, section, keyword">{sel2}
 <select id="cly"><option value="">All years</option>{"".join(f'<option>{y}</option>' for y in years)}</select></div>
 <p class="note" id="cln">{len(sub)} judgments</p>
 <ul class="cl-grid">{"".join(card(c) for c in sorted(sub, key=lambda c: -int(c.get("year") or 0)))}</ul>
 <button class="cl-more" id="clmore" type="button">Show more judgments</button>
 <p class="note" style="margin-top:22px"><a href="case-summaries.html">&larr; Back to the case library</a>. Research summaries for education, not legal advice. Verify against the official law report.</p>
</div></section>{filt_js}"""
        page(fname, title, (lead + " Facts, issue, law, holding and order for each judgment.")[:300], body, active="case-summaries.html")
        return fname
    for a in areas:
        out.append(listpage(f"case-law-{_s(a)}.html", f"{a}: case summaries", f"{acount[a]} summarised judgments of the superior courts of Pakistan on {a.lower()}.",
                            '<a href="case-summaries.html">Case library</a> / ' + e(a), [c for c in cases if c.get("area") == a], "court", courts, "All courts"))
    for k in courts:
        out.append(listpage(f"case-law-court-{_s(k)}.html", f"{_short_court(k)}: case summaries", f"{ccount[k]} summarised judgments of the {k}, across all subjects.",
                            '<a href="case-summaries.html">Case library</a> / ' + e(_short_court(k)), [c for c in cases if c.get("court") == k], "area", areas, "All subjects"))
    tiles_a = "".join(f'<a class="cl-tile" href="case-law-{_s(a)}.html"><b>{e(a)}</b><span>{acount[a]} judgments &rarr;</span></a>' for a in areas)
    tiles_c = "".join(f'<a class="cl-tile" href="case-law-court-{_s(k)}.html"><b>{e(_short_court(k))}</b><span>{ccount[k]} judgments &rarr;</span></a>' for k in courts)
    recent = sorted(cases, key=lambda c: -int(c.get("year") or 0))[:9]
    hub_js = ("<script>(function(){var q=document.getElementById('hq'),a=document.getElementById('ha'),box=document.getElementById('hres'),list=document.getElementById('hlist'),n=document.getElementById('hn'),data=null;"
              "function esc(s){return String(s).replace(/[&<>\"']/g,function(ch){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[ch];});}"
              "function run(){var t=q.value.toLowerCase().trim(),ar=a.value;if(!t&&!ar){box.hidden=true;return;}"
              "if(!data){fetch('cases-index.json').then(function(r){return r.json();}).then(function(d){data=d;run();});return;}"
              "var ws=t.split(/\\s+/).filter(Boolean);var r=data.filter(function(x){var h=(x.t+' '+x.c+' '+x.w+' '+x.i+' '+x.k+' '+x.y).toLowerCase();"
              "return(!ar||x.a===ar)&&ws.every(function(w){return h.indexOf(w)>=0;});});"
              "n.textContent=r.length+' matching judgments'+(r.length>60?' (showing 60)':'');"
              "list.innerHTML=r.slice(0,60).map(function(x){return '<li class=\"cl-card\"><span class=\"cit\">'+esc(x.t)+'</span><br><a href=\"'+esc(x.u)+'\"><b>'+esc(x.c)+'</b></a><div class=\"meta\">'+esc(x.a)+' · '+esc(x.k)+' · '+esc(x.y)+'</div><p>'+esc(x.i)+'</p></li>';}).join('');box.hidden=false;}"
              "var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,180);});a.addEventListener('change',run);})();</script>")
    body = phead("Case library", "Summaries of reported judgments of the Supreme Court, the Federal Constitutional Court and the High Courts of Pakistan, each set out as case, facts, issue, law, holding and reasoning, and order.",
                 '<a href="insights.html">Legal insights</a> / Case library') + css + f"""
<section class="cl-hero"><div class="wrap">
 <h2>Search {len(cases)} judgments</h2>
 <p style="margin:0;opacity:.85">Type a citation (e.g. 2021 SCMR 179 or PLD 2019 SC 64), a party name, a section (e.g. 497 CrPC) or a legal issue.</p>
 <div class="cl-search"><input id="hq" type="search" placeholder="Citation, party, section or keyword" autocomplete="off">
 <select id="ha"><option value="">All subjects</option>{"".join(f'<option value="{e(a)}">{e(a)}</option>' for a in areas)}</select></div>
 <div class="cl-stats"><div><b>{len(cases)}</b>judgments</div><div><b>{len(areas)}</b>subjects</div><div><b>{len(courts)}</b>courts</div></div>
</div></section>
<section class="band"><div class="wrap">
 <div id="hres" hidden><p class="note" id="hn"></p><ul class="cl-grid" id="hlist"></ul><hr style="margin:28px 0;border:0;border-top:1px solid var(--line)"></div>
 <h2 class="cl-h">Browse by type of law</h2><div class="cl-tiles">{tiles_a}</div>
 <h2 class="cl-h">Browse by court</h2><div class="cl-tiles">{tiles_c}</div>
 <h2 class="cl-h">Recent judgments</h2><ul class="cl-grid">{"".join(card(c) for c in recent)}</ul>
 <p class="note" style="margin-top:22px">Research summaries for education, not legal advice. Verify against the official law report before relying on any case.</p>
</div></section>{hub_js}"""
    page("case-summaries.html", "Case library: Pakistani judgments by subject and court", f"Search {len(cases)} summarised judgments of the Supreme Court and High Courts of Pakistan by citation, subject, court or keyword: facts, issue, law, holding and order.", body, active="case-summaries.html")
    return ["case-summaries.html"] + out
