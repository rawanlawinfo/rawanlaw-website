"""Generate the Rawan Law (RLAC) static site into ../site.

Edit the text in this file, then run:  python build.py
Every page shares the header, footer and WhatsApp button defined below.
"""
import json, os, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent  # the site root (this repository)
SITE_URL = "https://rawanlaw.pages.dev"  # change once the final address is known

FIRM = "Rawan Law – Advocates & Corporate Consultants"
EMAIL = "rawanlaw.info@gmail.com"
PHONE_DISPLAY = "0333-933 2705"
PHONE_INTL = "+923339332705"
WA = "https://wa.me/923339332705"
ADDRESS = "House No. 1277, Main Double Road, Opposite Ramna Police Station, Sector G-11, Islamabad"
FB = "https://www.facebook.com/RawanlawRLAC"
LI = "https://www.linkedin.com/company/rawanlaw"
YT = "https://www.youtube.com/@rawanlawadvocatescorporatecons"
IG = "https://www.instagram.com/rawanlaw_rlac/"
TH = "https://www.threads.com/@rawanlaw_rlac"
TH_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 5.3 18.5l-1-1.7A8 8 0 1 1 20 12v1.2c0 1-.8 1.8-1.8 1.8s-1.7-.8-1.7-1.8V7.5h-2v.9A4.5 4.5 0 1 0 15 15.6a3.7 3.7 0 0 0 3.2 1.4c2.1 0 3.8-1.7 3.8-3.8V12A10 10 0 0 0 12 2zm0 12.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>'
MAP_Q = "33.666321,72.997142"  # exact office pin from Waqar, 22 Dec 2026
PALETTE = "charcoal"  # "" = emerald & gold, "navy" = midnight navy & brass, "charcoal" = charcoal & gold

NAV = [("index.html", "Home"), ("about.html", "The firm"), ("practice-areas.html", "Practice areas"),
       ("clients.html", "Clients"), ("founder.html", "Our people"), ("legal-help.html", "Legal help"), ("insights.html", "Insights"), ("case-summaries.html", "Case law")]

ICON = {
 "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
 "book": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4zM20 4h-6a3 3 0 0 0-3 3"/><path d="M20 4v14h-7"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "pillar": '<path d="M3 9l9-5 9 5M4 9h16M6 9v9M10 9v9M14 9v9M18 9v9M3 21h18M4 18h16"/>',
 "file": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "phone": '<path d="M5 3h4l2 5-3 2a11 11 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "family": '<circle cx="8" cy="6" r="2.5"/><circle cx="16" cy="6" r="2.5"/><circle cx="12" cy="12" r="2"/><path d="M4 21v-5a4 4 0 0 1 4-4M20 21v-5a4 4 0 0 0-4-4M9 21v-3a3 3 0 0 1 6 0v3"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "bank": '<path d="M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18"/>',
 "gavel": '<path d="M14 4l6 6M11 7l6 6M12.5 5.5l-6 6 3 3 6-6M8 13l-5 5 2 2 5-5M13 21h8"/>',
 "pin": '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
}
def icon(n, cls="ico"):
    return f'<span class="{cls}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg></span>'

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.7 14.7 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.5c0-.8.2-1.2 1.3-1.2H17V2h-2.8C11.4 2 10.5 3.6 10.5 6v2H8v3.3h2.5V22H14V11.3h2.7L17 8z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 4.6a5.2 5.2 0 1 0 0 10.4 5.2 5.2 0 0 0 0-10.4zm0 8.6a3.4 3.4 0 1 1 0-6.8 3.4 3.4 0 0 1 0 6.8zm5.4-9.9a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>'
YT_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.75 15.02V8.98L15.5 12z"/></svg>'
LI_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>'

DISCLAIMER_SHORT = ("The information on this website is general legal information, not legal advice, and does not "
                    "create a lawyer–client relationship. It is not intended to solicit work.")

def head(title, desc, path, extra=""):
    url = f"{SITE_URL}/{'' if path == 'index.html' else path.removesuffix('.html')}"  # Cloudflare serves pages without .html
    full = title if title.startswith("Rawan Law") else f"{title} | Rawan Law (RLAC)"
    if len(full) > 65 and not title.startswith("Rawan Law"):
        full = f"{title} | RLAC"
    if len(full) > 65 and len(title) <= 65:
        full = title
    if len(full) > 65:  # Bing flags titles over ~70 characters
        full = full[:62].rsplit(" ", 1)[0].rstrip(",:|&-") + "…" if not title.startswith("Rawan Law") else "Rawan Law (RLAC) | Litigation & Corporate Advisory, Islamabad"
    if len(desc) > 158:  # keep meta descriptions within 25-160 characters
        desc = desc[:155].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
    return f"""<!DOCTYPE html>
<html lang="en"{(' data-palette="'+PALETTE+'"') if PALETTE else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0C3A26">
<meta name="google-site-verification" content="dmEOXQ6nfO4LOORJXByipJAlyrRqoS3ZsBUV9yxmu4Y">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Rawan Law (RLAC)">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500&family=Montserrat:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    cur = ' aria-current="page"' if active == "contact.html" else ""
    return f"""<header class="top">
 <div class="wrap">
  <a class="brand" href="index.html" aria-label="Rawan Law home">
   <img src="assets/img/mark-gold.png" alt="Rawan Law logo" width="54" height="48">
   <span><b>RAWAN LAW</b><small>Advocates &amp; Corporate Consultants</small></span>
  </a>
  <button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="cta" href="contact.html"{cur}>Contact us</a></nav>
 </div>
</header>
<main id="main">
"""

def footer():
    return f"""</main>
<section class="ctaband">
 <div class="wrap">
  <div><h2>Need advice on your own matter?</h2>
  <p>Tell us briefly what it is about. We will reply by email, phone or WhatsApp. Please don't send confidential documents until we have spoken.</p></div>
  <div class="btns" style="margin:0"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn ghost" href="contact.html">Send a message</a></div>
 </div>
</section>
<footer class="foot">
 <div class="wrap">
  <div class="cols">
   <div>
    <div class="fb"><img src="assets/img/mark-gold.png" alt="Rawan Law logo" width="52" height="46"><span><b>Rawan Law (RLAC)</b>Your Legal Anchor</span></div>
    <p>Advocates &amp; Corporate Consultants, Islamabad. Litigation, white-collar defence, banking, corporate, family and inheritance law. Established 1 January 2024.</p>
    <div class="social"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a><a href="{LI}" target="_blank" rel="noopener" aria-label="LinkedIn">{LI_SVG}</a><a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube">{YT_SVG}</a><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a><a href="{TH}" target="_blank" rel="noopener" aria-label="Threads">{TH_SVG}</a></div>
   </div>
   <div><h4>The firm</h4><ul>
    <li><a href="about.html">About RLAC</a></li><li><a href="founder.html">Our people</a></li>
    <li><a href="clients.html">Clients</a></li><li><a href="how-we-work.html">How we work</a></li><li><a href="overseas-clients.html">Overseas clients</a></li><li><a href="legal-help.html">Legal help</a></li><li><a href="aksar-pooche-jane-wale-sawal.html">Sawal jawab (Roman Urdu)</a></li><li><a href="insights.html">Insights</a></li><li><a href="law-of-the-day.html">Law of the day</a></li><li><a href="case-summaries.html">Case summaries</a></li><li><a href="careers.html">Careers</a></li><li><a href="contact.html">Contact</a></li></ul></div>
   <div><h4>Practice areas</h4><ul>
    <li><a href="litigation-courts-tribunals-islamabad.html">Courts &amp; tribunals</a></li><li><a href="fia-white-collar-crime-lawyer-islamabad.html">FIA &amp; white-collar crime</a></li>
    <li><a href="banking-recovery-lawyer.html">Banking &amp; finance</a></li><li><a href="corporate-lawyer-islamabad.html">Corporate &amp; companies</a></li>
    <li><a href="family-lawyer-islamabad.html">Family &amp; guardianship</a></li><li><a href="inheritance-lawyer-islamabad.html">Inheritance &amp; succession</a></li></ul></div>
   <div><h4>Contact</h4><ul>
    <li>{ADDRESS}</li>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li><a href="tel:{PHONE_INTL}">{PHONE_DISPLAY}</a> (call or WhatsApp)</li></ul></div>
  </div>
  <div class="legal"><span>&copy; <span class="year">2026</span> {FIRM}. {DISCLAIMER_SHORT}</span><a href="disclaimer.html">Disclaimer &amp; privacy</a></div>
 </div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>
<script src="assets/js/site.js"></script>
</body>
</html>
"""

def phead(title, lead, crumb):
    return f"""<section class="phead"><div class="wrap">
 <div class="crumb"><a href="index.html">Home</a> / {crumb}</div>
 <h1>{title}</h1><p>{lead}</p></div></section>
"""

def clean_links(html):
    """Link to Cloudflare's clean URLs (no .html) so visitors and Google skip a redirect."""
    import re
    html = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="./' + (m.group(1) or '') + '"', html)
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: f'href="{m.group(1)}{m.group(2) or ""}"', html)

def page(path, title, desc, body, extra="", active=None):
    (OUT / path).write_text(clean_links(head(title, desc, path, extra) + header(active or path) + body + footer()), encoding="utf-8")

# ---------------------------------------------------------------- content
PRACTICE = [
 ("forums", "gavel", "Litigation before courts & quasi-judicial forums",
  "Representation at every level of the judicial and quasi-judicial system, from first filing to final appeal.",
  ["Islamabad High Court and other High Courts", "District and Sessions Courts, Civil Courts and Special Courts",
   "Banking Courts, Family and Guardian Courts", "Federal Service Tribunal, NIRC and labour forums",
   "Regulators and quasi-judicial authorities: SECP, FOSPAH, Wafaqi Mohtasib, revenue and departmental forums",
   "Arbitration Councils, arbitration and mediation"]),
 ("litigation", "scale", "Civil & property litigation",
  "Suits, appeals and execution before the civil courts, from plaint to decree.",
  ["Declaration, injunction, specific performance and recovery suits", "Property, title, pre-emption and partition suits",
   "Rent and eviction under the Islamabad Rent Restriction Ordinance 2001", "Appeals, revisions and review applications",
   "Execution of decrees"]),
 ("writs", "pillar", "High Court constitutional petitions",
  "Part of our litigation practice: writ petitions under Article 199 against unlawful action by public bodies and regulators.",
  ["Writ petitions before the Islamabad High Court", "Challenges to regulatory and administrative orders affecting companies",
   "Service matters, appointments and promotions", "Enforcement of fundamental rights",
   "Quashment of FIRs and proceedings", "Intra-court appeals"]),
 ("criminal", "shield", "Criminal defence & prosecution matters",
  "Bail, trial and appeals before the criminal courts.",
  ["Pre-arrest and post-arrest bail", "Trial defence and conduct of private complaints",
   "Criminal appeals and revisions", "FIR registration and applications under s. 22-A CrPC",
   "Narcotics and special-law cases"]),
 ("whitecollar", "eye", "FIA & white-collar crime",
  "Defence in inquiries and cases investigated by the Federal Investigation Agency and before Special Courts.",
  ["FIA inquiries, notices and appearances", "Bail and trial before the Special Judge (Central) and other special courts",
   "Banking fraud, cheating and breach of trust", "Anti-money laundering and financial crime",
   "Immigration, human smuggling and trafficking cases", "Cybercrime cases under PECA 2016 (now investigated by NCCIA)"]),
 ("banking", "bank", "Banking & finance",
  "Recovery, defence and execution before the Banking Courts, and advice on finance and security.",
  ["Recovery suits under the Financial Institutions (Recovery of Finances) Ordinance 2001", "Leave to defend and defence of borrowers and guarantors",
   "Execution: attachment and sale of mortgaged and hypothecated assets", "Banking offences and complaints",
   "Advice on security documents, guarantees and limitation"]),
 ("corporate", "brief", "Corporate & companies",
  "Formation, governance, compliance and disputes under the Companies Act 2017.",
  ["Company incorporation and SECP filings", "Corporate governance and statutory compliance",
   "Shareholder, partnership and joint venture agreements", "Replies to SECP and regulatory notices",
   "Shareholder and corporate disputes, including petitions before the court"]),
 ("family", "family", "Family law & guardianship",
  "Sensitive family matters handled with discretion, including cross-border child cases.",
  ["Dissolution of marriage, khula, dower and maintenance before the Family Courts",
   "Custody and guardianship under the Guardians and Wards Act 1890",
   "Section 6 of the Muslim Family Laws Ordinance 1961: permission for a further marriage",
   "Hague Convention on the Civil Aspects of International Child Abduction", "Recovery of dowry and personal property",
   "Family matters for overseas Pakistanis"]),
 ("inheritance", "home", "Inheritance & succession",
  "Securing heirs' shares in property, bank accounts and businesses.",
  ["Succession certificates and letters of administration", "Partition of inherited property among heirs",
   "Mutation and transfer of inherited land", "Challenges to fraudulent gifts and transfers",
   "Inheritance claims of female heirs", "Estate advice for overseas Pakistanis"]),
 ("advisory", "file", "Legal advisory & contracts",
  "Written opinions and documents that prevent disputes before they start.",
  ["Legal opinions and advisory memoranda", "Drafting, vetting and negotiating contracts and MOUs",
   "Cross-border and partnership agreements", "HR manuals, employment contracts and policies",
   "Legal notices and replies to show-cause notices"]),
 ("tribunals", "users", "Service & employment",
  "Representation of employees and employers before tribunals and departmental forums.",
  ["Federal Service Tribunal appeals", "National Industrial Relations Commission (NIRC)",
   "Harassment complaints before FOSPAH", "Disciplinary proceedings and departmental appeals"]),
 ("policy", "book", "Legal policy & research",
  "Evidence-based legal research for organisations, NGOs and development programmes.",
  ["Empirical analysis of decided cases", "Legal and regulatory framework reviews",
   "Policy briefs and legislative recommendations", "Human rights, refugee and migration law"]),
]

FAQS = [
 (
  "Do I have to visit the office?",
  "No. We can consult by phone, WhatsApp video or Zoom, and review documents sent by email. Many clients, including overseas Pakistanis, instruct us without visiting."
 ),
 (
  "Can overseas Pakistanis instruct RLAC?",
  "Yes. We can advise on property, inheritance, family and business matters in Pakistan. Where a court appearance is needed, a power of attorney can usually be executed abroad and attested by the Pakistani mission."
 ),
 (
  "What should I bring to the first consultation?",
  "Any documents connected to the matter: notices, FIR, court orders, agreements, title documents or correspondence, together with your CNIC. A short written timeline of events also helps."
 ),
 (
  "How are fees agreed?",
  "Fees depend on the type and complexity of the matter and the forum. We discuss them openly at the start and confirm them in writing before work begins."
 ),
 (
  "Which courts do you appear in?",
  "The Islamabad High Court, the district and civil courts of Islamabad, and tribunals and quasi-judicial forums such as the Federal Service Tribunal, NIRC and FOSPAH."
 ),
 (
  "Is what I tell you confidential?",
  "Yes. Everything you share with us is treated as confidential. Please don't send sensitive documents through the website form; we will arrange a secure way to share them once we have spoken."
 )
]

FORUMS = ["Islamabad High Court and other High Courts", "District & Sessions Courts", "Civil Courts", "Special Courts (Central) and Anti-Narcotics Courts",
          "Banking Courts", "Family & Guardian Courts", "Federal Service Tribunal", "NIRC and labour courts", "SECP",
          "FOSPAH and Wafaqi Mohtasib", "Arbitration Councils", "Revenue and departmental forums"]
WHY = [("Litigation first", "Courtroom work is the core of the firm. Every file is prepared on the assumption that it may have to be argued at the next level."),
       ("Right forum, on time", "We confirm jurisdiction, limitation and the remedy before anything is filed, across courts, tribunals and regulators."),
       ("Direct access", "Every matter runs under the managing partner's personal supervision, and you can reach us directly by phone or WhatsApp."),
       ("Discretion", "Client matters are confidential. We explain options and risks plainly and agree fees in writing.")]
CLIENTS = [("Individuals & families", "Bail and criminal defence, family, custody and guardianship, inheritance and property disputes."),
           ("Overseas Pakistanis", "Property, inheritance and family matters in Pakistan, including Hague Convention child abduction cases, handled remotely."),
           ("Companies & start-ups", "Incorporation, SECP compliance, contracts, shareholder disputes and writs against regulatory action."),
           ("Banks & financial institutions", "Recovery suits, execution of decrees and advice on security and guarantees."),
           ("Employers & employees", "Service tribunal appeals, NIRC, harassment complaints and HR policies."),
           ("Accused persons & complainants", "FIA, white-collar and criminal matters, from inquiry and bail to trial and appeal."),
           ("NGOs & development programmes", "Legal research, regulatory reviews and policy briefs."),
           ("Landlords & tenants", "Rent, eviction and tenancy agreements in Islamabad.")]

FIGS = [("200+", "clients represented before district courts, High Courts and quasi-judicial forums"),
        ("Every forum", "from the trial court and tribunals to the High Court, with one team on your file"),
        ("Full service", "civil, criminal, family, property, corporate, banking, tax and service matters")]

STUDIES = [
 ("Jul – Oct 2026", "Anti-Rape Act: High Court appellate study", "British High Commission-funded",
  "Studied 157 appellate judgments from four High Courts under the Anti-Rape (Investigation and Trial) Act 2021 to see how trial findings are upheld, reversed or modified, and compared trends across the courts to inform legislative and procedural reform.",
  "157 judgments"),
 ("Apr – May 2026", "Regulation of student visa agents", "British High Commission-funded",
  "Reviewed Pakistan's legal and regulatory framework for education consultants and visa intermediaries, engaged the Ministry of Federal Education, HEC, the FIA and SECP, and recommended stronger licensing, monitoring and student protection.",
  "4 regulators consulted"),
 ("Jan – Mar 2026", "Anti-Rape Act: trial-court study", "British High Commission-funded",
  "Analysed about 300 decided trial-level cases of rape, gang rape and child sexual abuse to understand why prosecutions end in acquittal, and proposed legislative and procedural fixes on investigation, forensics and witness protection.",
  "~300 cases"),
 ("2024 – 2025", "Extradition and mutual legal assistance", "British High Commission-funded",
  "Analysed 12 extradition cases under the Extradition Act 1972 and assisted the Ministry of Law and Justice and the Ministry of Interior in revising Pakistan's mutual legal assistance and extradition rules.",
  "12 extradition cases"),
 ("2024 – 2025", "Irregular migration, trafficking and migrant smuggling", "British High Commission-funded",
  "Field research in Gujranwala and Gujrat on cases under the Prevention of Trafficking in Persons Act 2018 and the Prevention of Smuggling of Migrants Act 2018, with policy recommendations on investigation and inter-agency coordination.",
  "Field research, 2 districts"),
 ("2024 – 2025", "Digitalisation of the criminal justice system", "INL, U.S. Department of State · National Center for State Courts",
  "Reviewed about 500 decided criminal cases from Islamabad and Swabi to find where investigation, prosecution and trial are delayed and where digital case management could help, working with courts, judicial academies, prosecution, police and prisons.",
  "~500 cases"),
]

PRACTICE_EXP = [
 ("Since Sept 2026", "Prosecution before the Islamabad High Court and district courts",
  "As Special Public Prosecutor with the Office of the Federal Prosecutor General, our managing partner prosecutes narcotics cases brought by the Islamabad Police, arguing bail matters, trials and appeals.", "Prosecution"),
 ("2022 – 2026", "Criminal defence, including high-stakes narcotics cases",
  "Bail applications through trial preparation and procedural compliance, over four years of practice in Islamabad.", "Criminal"),
 ("2022 – 2026", "Civil, property and tenancy litigation",
  "Independently managed a property and tenancy caseload covering title suits, partition actions, eviction petitions, rent recovery and succession, and drafted writ petitions, plaints, appeals and legal opinions.", "Civil"),
 ("2022 – 2026", "Banking recovery before the Banking Court, Peshawar",
  "Represented a bank in long-pending bill of exchange and loan recovery suits, and in execution of banking decrees, including attachment and sale of mortgaged and hypothecated assets.", "Banking"),
 ("2022 – 2026", "Service, employment and harassment matters",
  "Appearances before the Federal Service Tribunal, the National Industrial Relations Commission and FOSPAH.", "Tribunals"),
 ("May – Dec 2025", "Refugee legal aid (IOM-supported project)",
  "As Litigation Consultant to the Chief Commissionerate for Afghan Refugees under the SHARP–IOM project, represented the Commissionerate in refugee-related disputes and advised on status, documentation, rent and property.", "Refugee law"),
 ("Dec 2024 – Apr 2025", "In-house corporate advisory",
  "As legal advisor to a private company in Islamabad, drafted and negotiated commercial contracts, MOUs and cross-border partnership agreements, answered show-cause and legal notices, and wrote HR manuals and compliance policies.", "Corporate"),
]

TIMELINE = [
 ("Jan 2024 – present", "Founder and Managing Partner", "Rawan Law – Advocates & Corporate Consultants (RLAC), Islamabad", "Founded RLAC on 1 January 2024, alongside the roles below."),
 ("Sept 2026 – present", "Special Public Prosecutor", "Office of the Federal Prosecutor General, Islamabad",
  "Prosecutes narcotics cases brought by the Islamabad Police before the Islamabad High Court and district courts."),
 ("Jan – Oct 2026", "Senior Legal Consultant", "CODE Pakistan · British High Commission projects",
  "Led three studies: the Anti-Rape Act at trial and appellate level, and the regulation of student visa agents."),
 ("Sept 2022 – Sept 2026", "Senior Associate Lawyer", "Remedium Advocates & Corporate Consultants, Islamabad",
  "Rose from legal intern (2022) to Senior Associate (October 2024): civil, criminal, family, service, banking and corporate matters."),
 ("May – Dec 2025", "Litigation Consultant", "Chief Commissionerate for Afghan Refugees · SHARP–IOM project", None),
 ("Dec 2024 – Apr 2025", "Legal Advisor", "Synercon (Pvt.) Limited, Islamabad", None),
 ("Jan 2024 – Mar 2025", "Programme Associate, Legal Affairs", "CODE Pakistan · INL, NCSC and British High Commission projects",
  "Extradition and mutual legal assistance, irregular migration, and criminal justice digitalisation."),
 ("Apr 2024 – Apr 2025", "Research Associate (volunteer)", "Waiza Rafique Advocates, Lawyers & Consultants",
  "Research on the human rights impacts of climate change."),
 ("Aug – Sept 2023", "Intern, Solicitor Wing", "Ministry of Law and Justice, Islamabad",
  "Treaty and international law research; contributed to an information-sharing agreement with a foreign embassy."),
]

POSTS = [
 (1, "rights-on-arrest", "Criminal law", "Your rights on arrest",
  "<p>If you are arrested in Pakistan, Article 10 of the Constitution gives you three key rights:</p><ol><li>To be told, as soon as possible, why you are being arrested.</li><li>To consult and be defended by a lawyer of your choice.</li><li>To be produced before a magistrate within 24 hours of arrest (not counting travel time). You cannot be kept longer without the magistrate's order.</li></ol><p>Know these rights and share them with your family.</p>"),
 (2, "bailable-or-non-bailable", "Criminal law", "Bailable or non-bailable?",
  "<p>The Code of Criminal Procedure divides offences into bailable and non-bailable.</p><ul><li><b>Bailable offence:</b> bail is your right (section 496 CrPC). The police or the court must release you once you furnish bail.</li><li><b>Non-bailable offence:</b> bail is at the court's discretion (section 497 CrPC). The court looks at the evidence, the seriousness of the offence and other factors.</li></ul><p>The schedule to the CrPC, or the special law, tells you which category an offence falls in.</p>"),
 (3, "fir-not-registered", "Criminal law", "What if the police will not register your FIR?",
  "<p>Under section 154 CrPC, the police must record information about a cognizable offence. If they refuse, you can apply to the Justice of Peace (the Sessions Judge or Additional Sessions Judge) under section 22-A CrPC, who can direct the police to act on your complaint.</p><p>Keep a copy of your written complaint and note the date you gave it to the police.</p>"),
 (4, "before-you-sign-a-contract", "Business & contracts", "Five things to check before you sign a contract",
  "<ol><li>The names and details of all parties are correct.</li><li>The work, goods or payment are described clearly.</li><li>Deadlines, and what happens if they are missed.</li><li>How the contract can be ended.</li><li>How disputes will be settled (court, arbitration or mediation).</li></ol><p>A verbal promise can be hard to prove. Put the important terms in writing, and get advice on stamp duty where it applies.</p>"),
 (5, "registering-a-company", "Business & contracts", "Registering a company in Pakistan",
  "<p>Companies are registered with the Securities and Exchange Commission of Pakistan (SECP) under the Companies Act 2017. Most of the process, from reserving a name to incorporation, is done online through SECP's eServices portal.</p><p>Choose the right type of company (single member, private limited or other) before you apply, because it affects ownership, liability and compliance later.</p>"),
 (6, "renting-in-islamabad", "Property", "Renting in Islamabad: put it in writing",
  "<p>In Islamabad, tenancies are governed by the Islamabad Rent Restriction Ordinance 2001. A written tenancy agreement protects both landlord and tenant.</p><p>It should state the rent, the security deposit, the term, who pays utilities and repairs, and the notice period. Keep receipts for every rent payment.</p>"),
 (7, "succession-certificate", "Property & family", "Inheritance: the succession certificate",
  "<p>In the Islamabad Capital Territory, the Letters of Administration and Succession Certificates Act 2020 lets legal heirs apply through NADRA's Succession Facilitation Units for a succession certificate or letters of administration, without going to court where there is no dispute.</p><p>These documents let heirs deal with a deceased person's bank accounts and other property. Where heirs disagree, the matter goes to court.</p>"),
 (8, "check-your-visa-agent", "Education & migration", "Studying abroad? Check your visa agent",
  "<p>Every year students lose money to fake or unregistered education consultants and visa agents. Before you pay:</p><ul><li>Ask for the agent's registration details and check them.</li><li>Never hand over your original passport or certificates without a written receipt.</li><li>Get every promise and fee in writing.</li><li>Pay through traceable channels, not cash.</li></ul><p>If you are defrauded, keep all records and report it to the authorities.</p>"),
]

def plain(html, n=155):
    import re
    t = " ".join(re.sub(r"<[^>]+>", " ", html).split())
    t = t.replace(" .", ".").replace(" ,", ",")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:.") + "..."

SERVICE = {
 'forums': ('litigation-courts-tribunals-islamabad.html', 'Litigation before courts, tribunals and quasi-judicial forums',
   'Representation before the High Courts, district and special courts, Banking and Family Courts, tribunals, regulators and quasi-judicial forums.',
   ['Many disputes in Pakistan are decided outside the ordinary civil courts. Special courts, tribunals, regulators and departmental authorities each have their own law, procedure and time limits, and choosing the wrong forum can cost a client the case before it begins.',
    'RLAC represents clients before the Islamabad High Court and other High Courts, District and Sessions Courts, Special Courts, Banking Courts, Family and Guardian Courts, the Federal Service Tribunal, the National Industrial Relations Commission, the SECP, the Federal Ombudsperson for Protection against Harassment, the Wafaqi Mohtasib, Arbitration Councils and departmental and revenue forums.',
    'At the start of every matter we confirm the correct forum, the limitation period and the remedies available on appeal, so that the case is built to survive every level of review.']),
 'whitecollar': ('fia-white-collar-crime-lawyer-islamabad.html', 'FIA cases and white-collar crime lawyer in Islamabad',
   'Defence in FIA inquiries and cases: banking fraud, money laundering, immigration and trafficking, and PECA cybercrime cases before the Special Courts.',
   ['The Federal Investigation Agency investigates offences listed in the schedule to the FIA Act 1974, including corruption, banking fraud, money laundering, immigration offences and human smuggling. Cybercrime under the Prevention of Electronic Crimes Act 2016 is now investigated by the National Cyber Crime Investigation Agency (NCCIA). These cases are usually tried by Special Courts with their own procedure.',
    'White-collar cases are won or lost on documents. RLAC acts from the first notice or inquiry: advising on appearances before the investigating officer, preparing written replies, seeking protective or post-arrest bail, and defending the case at trial and on appeal.',
    'We also advise companies and individuals on reducing exposure before an inquiry begins, through compliance reviews of banking, record-keeping and recruitment practices.']),
 'family': ('family-lawyer-islamabad.html', 'Family, custody and guardianship lawyer in Islamabad',
   'Khula, divorce, dower, maintenance, custody and guardianship, Section 6 MFLO and Hague Convention child abduction cases in Islamabad.',
   ['Family disputes are heard by the Family Courts under the West Pakistan Family Courts Act 1964, which covers dissolution of marriage including khula, dower, maintenance, restitution of conjugal rights, custody of children, guardianship and recovery of dowry and personal property.',
    'Custody and guardianship are decided under the Guardians and Wards Act 1890, where the welfare of the child is the court\'s main concern. Under section 6 of the Muslim Family Laws Ordinance 1961, a man who wishes to contract a further marriage must apply to the Arbitration Council for permission, and a marriage contracted without it has legal consequences for the husband. RLAC advises and represents parties on both sides of these applications.',
    'Pakistan has been a party to the 1980 Hague Convention on the Civil Aspects of International Child Abduction since 1 March 2017. We advise parents in Pakistan and abroad on applications for the return of a child, and on custody matters with an international element. Family matters are handled with complete discretion.']),
 'inheritance': ('inheritance-lawyer-islamabad.html', 'Inheritance and succession lawyer in Islamabad',
   'Succession certificates, letters of administration, partition among heirs, mutation of inherited land and challenges to fraudulent transfers.',
   ['When a person dies, their property passes to their legal heirs under the personal law that applies to them. In practice, heirs often need court orders before banks, companies or land authorities will release or transfer assets.',
    'RLAC obtains succession certificates and letters of administration, files suits for partition of inherited property, and handles mutation and transfer of inherited land. We act for heirs, including female heirs and overseas Pakistanis, whose shares are withheld or who have been excluded by fraudulent gifts or transfers.',
    'We review the family tree, title documents and any transfers made before or after death at the outset, so that every heir and every asset is accounted for before proceedings begin.']),
 'litigation': ('civil-litigation-lawyer-islamabad.html', 'Civil and property litigation lawyer in Islamabad',
   'Civil suits, property disputes, rent and eviction, succession and appeals before the civil courts of Islamabad.',
   ["Civil litigation is the core of RLAC's practice. We act for individuals, families and businesses in suits before the civil and district courts of Islamabad, and in appeals and revisions before the Islamabad High Court.", 'Most civil disputes turn on documents and procedure as much as on the facts: limitation, proper parties, court fees, and the evidence that has to be produced. We look at these at the start, so that a claim is filed correctly or a defence is raised on time.', 'Property and tenancy matters form a large part of this work: title and declaration suits, partition between co-owners or heirs, eviction and rent recovery under the Islamabad Rent Restriction Ordinance 2001, and succession matters. We also handle execution, because a decree only helps once it is enforced.']),
 'writs': ('writ-petition-lawyer-islamabad-high-court.html', 'Writ petitions and constitutional cases, Islamabad High Court',
   'Writ petitions under Article 199 before the Islamabad High Court against unlawful action by federal and ICT authorities.',
   ['Article 199 of the Constitution allows the High Court to correct unlawful action by public bodies when no other adequate remedy is available. In Islamabad, these petitions are filed before the Islamabad High Court against federal ministries, departments, regulators and ICT authorities.', 'Typical matters include challenges to orders passed without jurisdiction or without a hearing, service matters such as appointments, promotions and seniority (where the Service Tribunal does not have jurisdiction), petitions to enforce fundamental rights, and petitions to quash FIRs or proceedings that are an abuse of process.', 'Before filing, we check whether a writ is the right remedy at all: whether an appeal or another forum must be used first, whether the petition is within time, and which respondents must be joined. This first assessment saves clients time and cost.']),
 'criminal': ('criminal-lawyer-islamabad.html', 'Criminal lawyer in Islamabad: bail, trial and appeals',
   'Bail, trial and criminal appeals before the courts of Islamabad, from the first hearing to the High Court.',
   ['Criminal cases move fast at the start. Bail before or after arrest, the first remand hearing and the contents of the FIR can shape the whole case, so early advice matters.', "RLAC handles bail applications, trial work, criminal appeals and revisions, and complaints and applications under section 22-A CrPC where the police refuse to register an FIR. Our managing partner's experience on both sides of criminal cases, and in research on how Pakistan's courts decide them, informs how each case is prepared.", 'We explain the charge, the likely stages of the case and the realistic options at each stage, in plain language.']),
 'corporate': ('corporate-lawyer-islamabad.html', 'Corporate and company lawyer in Islamabad',
   'Company incorporation with SECP, corporate compliance, shareholder agreements and corporate disputes under the Companies Act 2017.',
   ['Companies in Pakistan are formed and regulated under the Companies Act 2017 and supervised by the Securities and Exchange Commission of Pakistan (SECP). Getting the structure right at the start avoids disputes and penalties later.', 'RLAC advises founders and businesses on choosing the right type of company, incorporation through SECP, shareholder and joint venture agreements, statutory filings and governance, and replies to notices from SECP and other regulators.', 'When disputes arise between shareholders, partners or business counterparties, we advise on the options, from negotiation to proceedings before the appropriate forum.']),
 'advisory': ('legal-advisory-contracts-islamabad.html', 'Legal opinions and contract drafting in Islamabad',
   'Legal opinions, contract drafting and vetting, MOUs, HR policies and replies to legal notices for businesses and organisations.',
   ['Many disputes start with a badly drafted document. RLAC drafts, reviews and negotiates contracts, MOUs and partnership agreements, including cross-border arrangements with foreign counterparts.', 'We write legal opinions and advisory memoranda on specific questions, prepare HR manuals, employment contracts and compliance policies, and draft replies to legal notices and show-cause notices.', 'Advisory work is usually agreed on a fixed scope, so clients know in advance what they will receive.']),
 'tribunals': ('service-employment-lawyer-islamabad.html', 'Service and employment lawyer in Islamabad',
   'Appeals before the Federal Service Tribunal, cases before NIRC and harassment complaints before FOSPAH.',
   ['Government and private-sector employees in Islamabad often have to use specialist forums rather than the ordinary courts. Choosing the right forum, and meeting its time limits, is critical.', 'RLAC represents clients before the Federal Service Tribunal, the National Industrial Relations Commission and the Federal Ombudsperson for Protection against Harassment (FOSPAH), and in departmental appeals and disciplinary proceedings.', 'We also advise employers on employment contracts, disciplinary procedures and compliance with labour law.']),
 'banking': ('banking-recovery-lawyer.html', 'Banking and finance litigation',
   'Recovery suits under the Financial Institutions (Recovery of Finances) Ordinance 2001, and execution of banking decrees.',
   ['Recovery suits by banks and financial institutions are heard by the Banking Courts under the Financial Institutions (Recovery of Finances) Ordinance 2001, which has its own procedure and strict time limits for leave to defend.', 'Our managing partner has represented a bank before the Banking Court, Peshawar, in bill of exchange and loan recovery suits, and in execution proceedings including attachment and sale of mortgaged and hypothecated assets.', 'RLAC advises on enforcement of security, guarantor liability and limitation, and represents parties in recovery and execution proceedings.']),
 'policy': ('legal-research-policy-consultancy.html', 'Legal research and policy consultancy',
   'Empirical legal research, regulatory reviews and policy recommendations for NGOs, development programmes and organisations.',
   ['RLAC carries out legal research and policy work for organisations, NGOs and development programmes. Our managing partner has led national studies supported by the British High Commission and the U.S. Bureau of International Narcotics and Law Enforcement Affairs (INL), analysing nearly 1,000 decided cases.', 'Services include empirical analysis of judgments, reviews of legal and regulatory frameworks, stakeholder consultations with government bodies, and policy briefs with legislative and procedural recommendations.', 'Subject areas include criminal justice reform, sexual offences, extradition and mutual legal assistance, trafficking and migrant smuggling, refugee law and human rights.']),
}

def practice_cards(full=False):
    out = []
    for pid, ic, t, lead, items in PRACTICE:
        li = "".join(f"<li>{i}</li>" for i in items) if full else ""
        more = f'<a class="more" href="{SERVICE[pid][0]}">Learn more &rarr;</a>'
        out.append(f'<article class="card" id="{pid}">{icon(ic)}<h3>{t}</h3><p>{lead}</p>{"<ul>"+li+"</ul>" if full else ""}{more}</article>')
    return '<div class="grid four">' + "".join(out) + "</div>"

def figs():
    return '<div class="figs">' + "".join(f'<div class="fig"><b>{a}</b><span>{b}</span></div>' for a, b in FIGS) + "</div>"

def insight_cards(n=3):
    return '<div class="grid">' + "".join(
        f'<a class="tcard" href="{s}.html"><img src="{post_img(i)}" alt="{t}" width="800" height="800" loading="lazy"><div><span class="kicker" style="font-size:1rem">{tp}</span><h3>{t}</h3><p>{plain(b)}</p></div></a>'
        for i, s, tp, t, b in (POSTS[:n] if n else POSTS)) + "</div>"

def build():
    exec(open(pathlib.Path(__file__).with_name("problems.py"), encoding="utf-8").read(), globals())
    exec(open(pathlib.Path(__file__).with_name("firm_pages.py"), encoding="utf-8").read(), globals())
    exec(open(pathlib.Path(__file__).with_name("faq_urdu.py"), encoding="utf-8").read(), globals())
    exec(open(pathlib.Path(__file__).with_name("cms.py"), encoding="utf-8").read(), globals())
    exec(open(pathlib.Path(__file__).with_name("daily_law.py"), encoding="utf-8").read(), globals())
    exec(open(pathlib.Path(__file__).with_name("case_law.py"), encoding="utf-8").read(), globals())
    cms_load_insights()
    for sub in ("assets/img", "assets/css", "assets/js"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)

    # ---------- Home
    ld = {"@context": "https://schema.org", "@type": "LegalService", "name": FIRM, "alternateName": "RLAC",
          "slogan": "Your Legal Anchor", "url": SITE_URL + "/", "logo": SITE_URL + "/assets/img/logo-512.png",
          "image": SITE_URL + "/assets/img/og-image.jpg", "email": EMAIL, "telephone": PHONE_INTL, "foundingDate": "2024",
          "address": {"@type": "PostalAddress", "streetAddress": "House No. 1277, Main Double Road, Opposite Ramna Police Station, Sector G-11",
                      "addressLocality": "Islamabad", "addressRegion": "Islamabad Capital Territory", "postalCode": "44000", "addressCountry": "PK"},
          "areaServed": [{"@type": "City", "name": "Islamabad"}, {"@type": "Country", "name": "Pakistan"}], "sameAs": [FB, LI, YT, IG, TH], "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAP_Q.replace(" ", "+"), "geo": {"@type": "GeoCoordinates", "latitude": 33.666321, "longitude": 72.997142}, "knowsAbout": ["Civil litigation", "Writ petitions", "Constitutional law", "Criminal law", "Bail", "Corporate law", "Company law", "Contract drafting", "Service law", "Banking recovery"], "knowsLanguage": ["en", "ur", "ps"],
          "founder": {"@type": "Person", "name": "Waqar Ahmad Rawan", "jobTitle": "Founder and Managing Partner, Advocate High Court"}}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    forums_chips = "".join(f"<li>{x}</li>" for x in FORUMS)
    body = f"""<section class="hero">
 <div class="wrap">
  <div>
   <h1>Rawan Law</h1>
   <div class="sub">Advocates &amp; Corporate Consultants</div>
   <p class="anchor">Your Legal Anchor</p>
   <p class="lead">An Islamabad law firm for litigation and corporate advisory, white-collar defence and family matters. We represent individuals, families and businesses before the courts and quasi-judicial forums of Pakistan, and advise companies on corporate law and compliance.</p>
   <div class="btns"><a class="btn" href="contact.html">Book a consultation</a><a class="btn ghost" href="practice-areas.html">Practice areas</a></div>
  </div>
  <div class="art"><img src="assets/img/mark-gold.png" alt="Rawan Law emblem: scales of justice with laurel leaves around a letter R" width="465" height="415"></div>
 </div>
</section>
<section class="band" style="padding:6px 0 46px">
 <div class="wrap">{figs()}</div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">Practice areas</span><h2>Full-service litigation and advisory</h2>
  <p>From bail in a criminal case to a writ against a regulator, from a khula suit to a shareholder dispute, RLAC handles the matter end to end, at every level of the court system.</p></div>
  {practice_cards()}
 </div>
</section>
<section class="band">
 <div class="wrap split">
  <div class="intro"><span class="kicker">Legal help</span><h2>What is your legal problem?</h2>
  <p>Plain-language guides to the problems people bring to us, from bail and false FIRs to khula, qabza, inheritance, contracts and tax complaints.</p>
  <p><a class="btn" href="legal-help.html">Find your problem</a></p></div>
  <div>{problem_chips()}</div>
 </div>
</section>
<section class="band soft">
 <div class="wrap split">
  <div class="intro"><span class="kicker">Where we appear</span><h2>Courts and quasi-judicial forums</h2>
  <p>Choosing the right forum, and meeting its time limits, decides many cases before the first hearing. We know the procedure of each.</p></div>
  <div><ul class="chips">{forums_chips}</ul></div>
 </div>
</section>
<section class="band green">
 <div class="wrap">
  <div class="intro"><span class="kicker">Why RLAC</span><h2>What clients can expect</h2></div>
  <div class="grid four">{"".join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in WHY)}</div>
 </div>
</section>
<section class="band">
 <div class="wrap split">
  <div class="intro"><span class="kicker">Clientele</span><h2>Who we act for</h2>
  <p>Individuals and families, businesses and financial institutions, organisations and overseas Pakistanis.</p>
  <a class="btn dark" href="clients.html">Our clients</a></div>
  <div><ul class="chips">{"".join(f"<li>{c[0]}</li>" for c in CLIENTS)}</ul></div>
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">How we work</span><h2>From first call to final order</h2></div>
  <ol class="steps"><li><b>Get in touch</b><p>Call, WhatsApp or use the contact form with a short summary of your matter.</p></li><li><b>Consultation</b><p>We meet at our G-11 office or online, review your documents and explain your position and options.</p></li><li><b>Engagement</b><p>We confirm the scope of work and fees in writing before we start.</p></li><li><b>Action and updates</b><p>We draft, file and appear for you, and report after every hearing or step.</p></li></ol>
 </div>
</section>
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,.5fr) minmax(0,1.5fr);align-items:center">
  <figure class="portrait" style="margin:0;max-width:320px"><img src="assets/img/founder.jpg" alt="Waqar Ahmad Rawan, Founder and Managing Partner of Rawan Law" width="420" height="570" loading="lazy"></figure>
  <div class="intro"><span class="kicker">Leadership</span><h2>Waqar Ahmad Rawan, Founder and Managing Partner</h2>
   <p>Advocate High Court. Leads the firm's litigation and advisory practice before the courts and quasi-judicial forums of Pakistan. LLM in Human Rights Law.</p>
   <a class="btn dark" href="founder.html">Our people</a></div>
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">Insights</span><h2>Legal insights</h2>
  <p>Plain-language explainers on everyday legal questions in Pakistan.</p></div>
  {insight_cards(3)}
  <div class="btns"><a class="btn dark" href="insights.html">All insights</a></div>
 </div>
</section>
"""
    page("index.html", "Rawan Law (RLAC) | Litigation & Corporate Advisory, Islamabad",
         "Law firm in G-11, Islamabad: litigation before courts and tribunals, FIA and white-collar defence, banking, corporate, family, guardianship and inheritance.",
         body, extra)

    # ---------- About
    values = [("Preparation", "We read the file, the law and the procedure before we give a view, and we explain the options and the risks plainly."),
              ("Honesty", "We tell clients what we think their position is, including when the news is not what they hoped for. We do not promise outcomes."),
              ("Confidentiality", "What clients tell us stays with us. We never publish client names or case details."),
              ("Research", "Our managing partner's background in empirical legal research means we look at how courts actually decide similar questions.")]
    body = phead("About RLAC", "Rawan Law – Advocates &amp; Corporate Consultants is an Islamabad law firm founded on 1 January 2024 by Waqar Ahmad Rawan, Advocate High Court.", "About") + f"""
<section class="band">
 <div class="wrap split">
  <div class="intro">
   <span class="kicker">Who we are</span><h2>A practice built on courtroom work</h2>
   <p>RLAC is a law partnership founded on 1 January 2024 by Waqar Ahmad Rawan, Advocate High Court, who leads it as Founder and Managing Partner. The firm represents individuals, businesses and organisations in civil litigation, constitutional and writ petitions, criminal matters and tribunal work, and advises companies on corporate law, contracts and compliance.</p>
   <p>Clients work directly with the managing partner, who personally oversees the preparation and argument of every matter.</p>
   <p>The name carries the tagline our clients and followers already know: <i>Your Legal Anchor</i>. A good lawyer should be the steady point in a stressful situation, someone who explains where you stand and what happens next.</p>
   <p>We also share free legal awareness material on <a href="{FB}" target="_blank" rel="noopener">Facebook</a>, <a href="{LI}" target="_blank" rel="noopener">LinkedIn</a>, <a href="{IG}" target="_blank" rel="noopener">Instagram</a>, <a href="{TH}" target="_blank" rel="noopener">Threads</a> and <a href="{YT}" target="_blank" rel="noopener">YouTube</a>, so that people understand their rights before they need a lawyer.</p>
  </div>
  <div>
   <ul class="facts">
    <li><b>Full name</b><span>{FIRM} (RLAC)</span></li>
    <li><b>Established</b><span>1 January 2024</span></li>
    <li><b>Founder and Managing Partner</b><span><a href="founder.html">Waqar Ahmad Rawan</a>, Advocate High Court</span></li>
    <li><b>Office</b><span>{ADDRESS}</span></li>
    <li><b>Forums</b><span>High Courts, district, special, banking and family courts; tribunals, regulators and quasi-judicial forums</span></li>
    <li><b>Languages</b><span>English, Urdu and Pashto</span></li>
   </ul>
  </div>
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">How we work</span><h2>Our approach</h2></div>
  <div class="grid">{''.join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in values)}</div>
 </div>
</section>
<section class="band green">
 <div class="wrap split">
  <div class="intro"><span class="kicker">Join RLAC</span><h2>Partners, associates and interns</h2></div>
  <div class="intro"><p>RLAC is a growing partnership. We welcome enquiries from advocates interested in partnership or association, and from law graduates and students looking for internships in litigation, corporate and research work.</p>
  <p>Send your CV and a short cover note to <a href="mailto:{EMAIL}" style="color:var(--gold-l)">{EMAIL}</a> with "Careers" in the subject line.</p></div>
 </div>
</section>
<section class="band">
 <div class="wrap split">
  <div class="intro"><span class="kicker">Who we work with</span><h2>Clients we serve</h2></div>
  <div><ul class="chips"><li>Individuals and families</li><li>Accused persons and complainants</li><li>Landlords and tenants</li><li>Heirs and estates</li><li>Start-ups and small businesses</li><li>Companies and employers</li><li>Government employees</li><li>NGOs and development programmes</li><li>Overseas Pakistanis</li><li>Students going abroad</li></ul></div>
 </div>
</section>
"""
    page("about.html", "About our law firm in Islamabad", "About Rawan Law – Advocates & Corporate Consultants (RLAC), an Islamabad law firm founded in January 2024 by Waqar Ahmad Rawan, Advocate High Court.", body)

    # ---------- Clients
    body = phead("Our clients", "RLAC acts for individuals, families, businesses, financial institutions and organisations in Pakistan and abroad.", "Clients") + f"""
<section class="band">
 <div class="wrap">
  <div class="grid four">{"".join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in CLIENTS)}</div>
  <p class="note">Client relationships are confidential. In line with the professional conduct rules for advocates, we do not publish client names or case details without consent.</p>
 </div>
</section>
"""
    page("clients.html", "Our clients", "Who RLAC acts for: individuals and families, overseas Pakistanis, companies, banks, employers, accused persons and NGOs, in Islamabad and across Pakistan.", body)

    # ---------- Practice areas
    body = phead("Practice areas", "Litigation before courts and quasi-judicial forums, FIA and white-collar defence, banking, corporate, family, inheritance and constitutional work.", "Practice areas") + f"""
<section class="band">
 <div class="wrap">
  {practice_cards(full=True)}
  <p class="note">Every matter is different: contact us for advice on yours.</p>
 </div>
</section>
"""
    page("practice-areas.html", "Practice areas", "RLAC practice areas: litigation before courts and tribunals (including writ petitions), corporate advisory, FIA and white-collar crime, banking, family, guardianship and inheritance.", body)

    # ---------- Experience
    studies = "".join(f'<article class="work"><div><div class="when">{w}</div><span class="tag">{s}</span></div><div><h3>{t}</h3><p>{d}</p><span class="stat">{n}</span></div></article>' for w, t, s, d, n in STUDIES)
    pract = "".join(f'<article class="work"><div><div class="when">{w}</div><span class="tag">{g}</span></div><div><h3>{t}</h3><p>{d}</p></div></article>' for w, t, d, g in PRACTICE_EXP)
    body = phead("Experience &amp; selected work", "RLAC is led by Waqar Ahmad Rawan. This is the experience he brings to every matter: justice-sector research, prosecution, litigation and advisory work.", "Experience") + f"""
<section class="band">
 <div class="wrap">
  <p class="callout"><b>Experience of our managing partner.</b> The work below reflects the professional roles of RLAC's managing partner, Waqar Ahmad Rawan. Client names and case details are never shared.</p>
  {figs().replace('class="figs"', 'class="figs" style="margin-bottom:10px"').replace('class="fig"', 'class="fig"')}
 </div>
</section>
<section class="band soft" style="padding-top:20px">
 <div class="wrap">
  <div class="intro"><span class="kicker">Research &amp; policy</span><h2>Justice-sector research and legal policy</h2>
  <p>Our managing partner has led national legal studies on programmes supported by the British High Commission and the U.S. Bureau of International Narcotics and Law Enforcement Affairs (INL), working with the Ministry of Law and Justice, the Ministry of Interior, the FIA, HEC and SECP.</p></div>
  {studies}
 </div>
</section>
<section class="band">
 <div class="wrap">
  <div class="intro"><span class="kicker">Courts &amp; advisory</span><h2>Prosecution, litigation and advisory work</h2>
  <p>Courtroom and advisory experience across criminal, civil, banking, service, refugee and corporate matters.</p></div>
  {pract}
  <h3 style="margin-top:40px">Courts and forums</h3>
  <ul class="chips"><li>Islamabad High Court</li><li>District courts, Islamabad</li><li>Civil and family courts</li><li>Banking Court, Peshawar</li><li>Federal Service Tribunal</li><li>National Industrial Relations Commission</li><li>FOSPAH</li></ul>
 </div>
</section>
"""
    page("experience.html", "Experience & selected work", "The experience RLAC's founder brings: national legal studies on the Anti-Rape Act, extradition, trafficking and justice digitalisation, plus prosecution, litigation and corporate advisory work.", body)

    # ---------- Founder
    tl = "".join(f'<li><time>{w}</time><h3>{t}</h3><div class="org">{o}</div>{f"<p>{d}</p>" if d else ""}</li>' for w, t, o, d in TIMELINE)
    body = phead("Waqar Ahmad Rawan", "Founder and Managing Partner, Rawan Law – Advocates &amp; Corporate Consultants · Advocate High Court", "Our people") + f"""
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr)">
  <figure class="portrait" style="margin:0"><img src="assets/img/founder.jpg" alt="Waqar Ahmad Rawan, Advocate High Court, founder of Rawan Law" width="420" height="570"></figure>
  <div class="intro">
   <span class="kicker">Profile</span><h2>Advocate High Court</h2>
   <p>Waqar Ahmad Rawan is an Advocate of the High Court based in Islamabad, and Founder and Managing Partner of RLAC, which he founded on 1 January 2024. Since September 2026 he has served as a Special Public Prosecutor with the Office of the Federal Prosecutor General, prosecuting narcotics cases brought by the Islamabad Police before the Islamabad High Court and district courts.</p>
   <p>At CODE Pakistan he worked on five studies for the British High Commission, first as Programme Associate (Legal Affairs) and then as Senior Legal Consultant, and on criminal justice digitalisation with INL and the National Center for State Courts. The work covered extradition and mutual legal assistance, irregular migration, the Anti-Rape (Investigation and Trial) Act 2021 and the regulation of student visa agents, and involved analysing nearly 1,000 decided cases.</p>
   <p>He spent four years at Remedium Advocates &amp; Corporate Consultants, rising from intern to Senior Associate, in civil, criminal, family, service, banking and corporate matters, and served as Litigation Consultant to the Chief Commissionerate for Afghan Refugees under the SHARP–IOM project.</p>
   <ul class="facts">
    <li><b>Enrolment</b><span>Advocate High Court</span></li>
    <li><b>Education</b><span>LLM in Human Rights Law, International Islamic University, Islamabad; LLB, Bahria University, Islamabad</span></li>
    <li><b>Research</b><span>Empirical legal research and national justice-sector studies on criminal law and procedure. <a href="experience.html">See selected work</a></span></li>
    <li><b>Languages</b><span>English, Urdu and Pashto</span></li>
   </ul>
  </div>
 </div>
</section>
{cms_people()}<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">Work with us</span><h2>Bring your matter to RLAC</h2>
  <p>Whether it is bail, a family dispute, a property claim or a corporate question, start with a short consultation. Tell us what happened and we will tell you, plainly, what the law allows and what we recommend.</p>
  <div class="btns"><a class="btn" href="contact.html">Book a consultation</a><a class="btn dark" href="legal-help.html">Find your legal problem</a></div></div>
 </div>
</section>
"""
    person_ld = {"@context": "https://schema.org", "@type": "Person", "name": "Waqar Ahmad Rawan", "jobTitle": "Founder and Managing Partner, Advocate High Court",
                 "image": SITE_URL + "/assets/img/founder.jpg", "url": SITE_URL + "/founder.html",
                 "worksFor": {"@type": "LegalService", "name": FIRM, "url": SITE_URL + "/"},
                 "alumniOf": [{"@type": "CollegeOrUniversity", "name": "International Islamic University, Islamabad"}, {"@type": "CollegeOrUniversity", "name": "Bahria University, Islamabad"}],
                 "knowsLanguage": ["English", "Urdu", "Pashto"]}
    page("founder.html", "Waqar Ahmad Rawan, Founder and Managing Partner", "Waqar Ahmad Rawan, Advocate High Court, Founder and Managing Partner of Rawan Law (RLAC), Islamabad.", body, f'<script type="application/ld+json">{json.dumps(person_ld)}</script>\n')

    # ---------- Insights
    body = phead("Legal insights", "Plain-language explainers on everyday legal questions in Pakistan. General information, not legal advice.", "Legal insights") + f"""
<section class="band">
 <div class="wrap">
  {daily_law_callout()}{case_law_callout()}
  {insight_cards(0)}
  <p class="note">New explainers are posted first on our <a href="{FB}" target="_blank" rel="noopener">Facebook page</a>, <a href="{LI}" target="_blank" rel="noopener">LinkedIn page</a>, <a href="{YT}" target="_blank" rel="noopener">YouTube channel</a> and <a href="{IG}" target="_blank" rel="noopener">Instagram</a>.</p>
 </div>
</section>
"""
    page("insights.html", "Legal insights", "Plain-language legal explainers from Rawan Law (RLAC): rights on arrest, bail, FIR registration, contracts, company registration, renting in Islamabad, succession certificates and visa agents.", body)

    # ---------- Contact
    topics = ["Civil suit / litigation", "Writ petition (High Court)", "Criminal case / bail", "Company / corporate law", "Legal opinion / contract", "Property / tenancy",
              "Inheritance / succession", "Family matter", "Service / employment", "Banking & recovery",
              "Legal research / policy consultancy", "Other"]
    opts = "".join(f"<option>{t}</option>" for t in topics)
    mapsrc = "https://maps.google.com/maps?q=" + MAP_Q.replace(" ", "+").replace(",", "%2C") + "&z=15&output=embed"
    maplink = "https://www.google.com/maps/search/?api=1&query=" + MAP_Q.replace(" ", "+").replace(",", "%2C")
    body = phead("Contact us", "Tell us briefly what your matter is about. We reply by email, phone or WhatsApp.", "Contact") + f"""
<section class="band">
 <div class="wrap split">
  <div>
   <h2>Send a message</h2>
   <form id="contact-form" novalidate>
    <div class="row">
     <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" autocomplete="name" required></div>
     <div class="field"><label for="f-phone">Phone / WhatsApp</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div>
    </div>
    <div class="row">
     <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
     <div class="field"><label for="f-city">City</label><input id="f-city" name="city" autocomplete="address-level2"></div>
    </div>
    <div class="field"><label for="f-topic">What is it about?</label><select id="f-topic" name="subject_area" required><option value="">Choose one</option>{opts}</select></div>
    <div class="field"><label for="f-message">Your message</label><textarea id="f-message" name="message" required placeholder="A short summary is enough. Please don't include confidential details yet."></textarea></div>
    <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="field"><label class="check"><input id="f-consent" type="checkbox" required> I understand that sending this form does not make me a client of RLAC, and that the website is general information, not legal advice.</label></div>
    <div class="btns" style="margin-top:6px"><button class="btn dark" type="submit">Send message</button><a class="btn" id="wa-send" href="{WA}" target="_blank" rel="noopener">{WA_SVG}Send on WhatsApp instead</a></div>
    <div id="form-status" class="status" role="status" aria-live="polite"></div>
   </form>
  </div>
  <div>
   <h2>Office</h2>
   <ul class="cinfo">
    <li>{icon("pin")}<span><b>Address</b>{ADDRESS}</span></li>
    <li>{icon("phone")}<span><b>Phone &amp; WhatsApp</b><a href="tel:{PHONE_INTL}">{PHONE_DISPLAY}</a> · <a href="{WA}" target="_blank" rel="noopener">Open WhatsApp chat</a></span></li>
    <li>{icon("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
   </ul>
   <div class="map" style="position:relative"><a href="{maplink}" target="_blank" rel="noopener" style="position:absolute;top:10px;left:10px;z-index:2;display:flex;gap:10px;align-items:center;background:#fff;color:#1C1D1F;padding:8px 12px 8px 8px;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.25);text-decoration:none;max-width:85%"><img src="assets/img/logo-512.png" alt="RLAC logo" width="44" height="44" style="border-radius:6px;flex:none"><span style="font-size:.82rem;line-height:1.35"><b>Rawan Law (RLAC)</b><br>{PHONE_DISPLAY}<br>rawanlaw.pages.dev</span></a><iframe src="{mapsrc}" title="Map showing the RLAC office near Ramna Police Station, G-11, Islamabad" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
   <p class="note"><a href="{maplink}" target="_blank" rel="noopener">Open in Google Maps</a>. Please call or message before visiting so we can make sure someone is available.</p>
  </div>
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">Questions</span><h2>Frequently asked questions</h2></div>
  <div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)}</div>
 </div>
</section>
"""
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    page("contact.html", "Contact a lawyer in G-11, Islamabad", "Contact Rawan Law (RLAC), G-11 Islamabad: email rawanlaw.info@gmail.com, call or WhatsApp 0333-933 2705, or send a message through the website.", body, f'<script type="application/ld+json">{json.dumps(faq_ld)}</script>\n')

    # ---------- Disclaimer
    body = phead("Disclaimer &amp; privacy", "Please read this before relying on anything on this website.", "Disclaimer") + f"""
<section class="band"><div class="wrap prose">
 <h2>Not legal advice</h2>
 <p>The content of this website, including the legal insights, is general information about the law in Pakistan. It is not legal advice and should not be relied on as such. The law changes and every case depends on its own facts. Please get advice from a qualified lawyer on your own matter.</p>
 <h2>No lawyer–client relationship</h2>
 <p>Using this website, or contacting us through it, by email or on WhatsApp, does not create a lawyer–client relationship. That relationship begins only when we have agreed in writing to act for you. Please do not send confidential or time-sensitive information until we have confirmed that we can take on your matter.</p>
 <h2>Professional conduct</h2>
 <p>This website is provided for information, in keeping with the rules of professional conduct that apply to advocates in Pakistan. It is not intended to advertise or solicit work. We do not publish client names, case details, results or fees, and nothing here is a promise of any outcome.</p>
 <h2>Experience described on this site</h2>
 <p>Where this website describes professional experience, research or cases, it refers to the professional experience of RLAC's managing partner, Waqar Ahmad Rawan, in the roles described, including roles held before and alongside RLAC.</p>
 <h2>Privacy</h2>
 <p>If you send us a message, we receive the details you enter (name, email, phone, city and message) by email, through a third-party form service (FormSubmit). We use them only to reply to you and keep them confidential. We do not sell or share them. This site uses no advertising or tracking cookies. The map on the contact page is provided by Google Maps, which has its own privacy policy. To ask us to delete your details, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
 <h2>External links</h2>
 <p>Links to other websites, including Facebook, LinkedIn and Google Maps, are for convenience. We are not responsible for their content.</p>
</div></section>
"""
    page("disclaimer.html", "Disclaimer & privacy", "Disclaimer, professional conduct and privacy notice for the Rawan Law (RLAC) website.", body)

    # ---------- 404
    body = phead("Page not found", "Sorry, that page doesn't exist. It may have moved.", "Not found") + """
<section class="band"><div class="wrap"><div class="btns"><a class="btn dark" href="index.html">Go to the home page</a><a class="btn" href="contact.html">Contact us</a></div></div></section>
"""
    page("404.html", "Page not found", "Page not found.", body)

    # ---------- Service pages (one per practice area, for local search)
    service_pages = []
    for pid, ic, t, lead, items in PRACTICE:
        slug, h1, desc, paras = SERVICE[pid]
        service_pages.append(slug)
        others = "".join(f'<li><a href="{SERVICE[o][0]}">{ot}</a></li>' for o, _, ot, _, _ in PRACTICE if o != pid)
        ld = {"@context": "https://schema.org", "@type": "Service", "name": h1, "serviceType": t, "description": desc,
              "areaServed": {"@type": "City", "name": "Islamabad"},
              "provider": {"@type": "LegalService", "name": FIRM, "url": SITE_URL + "/", "telephone": PHONE_INTL}}
        body = phead(h1, desc, f'<a href="practice-areas.html">Practice areas</a> / {t}') + f"""
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr)">
  <div class="prose">
   {"".join(f"<p>{x}</p>" for x in paras)}
   <h2>How we can help</h2>
   <ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>
   <p class="note">General information, not legal advice. Every matter is different: <a href="contact.html">contact us</a> for advice on yours.</p>
   <div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn dark" href="contact.html">Book a consultation</a></div>
  </div>
  <aside class="card"><h3>Other areas</h3><ul>{others}</ul>
   <h3 style="margin-top:1.2em">Office</h3><p>{ADDRESS}</p><p><a href="tel:{PHONE_INTL}">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></aside>
 </div>
</section>
"""
        page(slug, h1, desc, body, f'<script type="application/ld+json">{json.dumps(ld)}</script>\n', active="practice-areas.html")

    # ---------- Article pages
    article_pages = []
    for k, (i, slug, tp, t, b) in enumerate(POSTS):
        article_pages.append(slug + ".html")
        desc = plain(b)
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": desc,
              "image": SITE_URL + "/" + post_img(i), "inLanguage": "en-PK",
              "author": {"@type": "Person", "name": "Waqar Ahmad Rawan", "url": SITE_URL + "/founder.html"},
              "publisher": {"@type": "LegalService", "name": FIRM, "logo": SITE_URL + "/assets/img/logo-512.png"}}
        prev_ = POSTS[k - 1] if k > 0 else None
        next_ = POSTS[k + 1] if k + 1 < len(POSTS) else None
        nav = "".join(x for x in [
            f'<a class="btn dark" href="{prev_[1]}.html">&larr; {prev_[3]}</a>' if prev_ else "",
            f'<a class="btn dark" href="{next_[1]}.html">{next_[3]} &rarr;</a>' if next_ else ""])
        body = phead(t, tp + " · General legal information for Pakistan", f'<a href="insights.html">Legal insights</a> / {tp}') + f"""
<section class="band">
 <div class="wrap">
  <article class="post" style="border:0;padding-top:0"><img src="{post_img(i)}" alt="Illustration for: {t}" width="800" height="800"><div class="prose">{b}
   <p class="disc">General information, not legal advice. For advice on your own situation, <a href="contact.html">contact us</a>.</p>
   <p>Written by <a href="founder.html">Waqar Ahmad Rawan</a>, Advocate High Court.</p></div></article>
  <div class="btns">{nav}</div>
 </div>
</section>
"""
        page(slug + ".html", t, desc, body, f'<script type="application/ld+json">{json.dumps(ld)}</script>\n', active="insights.html")

    problem_pages = build_problems() + build_firm_pages() + build_faq_urdu() + build_daily_law() + build_case_law()

    # ---------- sitemap / robots
    pages = ["", "about.html", "practice-areas.html", "clients.html", "experience.html", "founder.html", "insights.html", "contact.html", "disclaimer.html"] + service_pages + article_pages + problem_pages
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE_URL}/{p.removesuffix('.html')}</loc><lastmod>2026-12-21</lastmod></url>\n" for p in pages) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")

if __name__ == "__main__":
    build()
    print("Built", sorted(p.name for p in OUT.glob("*.html")))
