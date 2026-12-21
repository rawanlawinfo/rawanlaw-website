# Firm pages: overseas clients desk, how we work, careers. Loaded by build.py with exec(..., globals()).

def _cards(items):
    return '<div class="grid">' + "".join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in items) + "</div>"

def _cta(text):
    return f'<div class="btns" style="margin-top:26px"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn dark" href="contact.html">{text}</a></div>'

def build_firm_pages():
    # ---------- Overseas Pakistanis desk
    items = [
        ("A case registered while you are abroad", 'FIRs, FIA inquiries and court notices in Pakistan. We plan your return so you can face the case without avoidable arrest. See <a href="protective-bail-from-abroad-pakistan.html">protective bail from abroad</a>.'),
        ("Property in Pakistan", 'Illegal occupation (qabza), forged transfers, misuse of a power of attorney, unpaid rent and sale or purchase of property. See <a href="overseas-pakistani-property-dispute.html">property disputes for overseas Pakistanis</a>.'),
        ("Inheritance and succession", "Your share in a parent's estate, succession certificates, partition and the rights of female heirs. See <a href='inheritance-share-denied-pakistan.html'>inheritance share denied</a>."),
        ("Family matters across borders", 'Khula, talaq and divorce effectiveness certificates, maintenance, custody and the Hague Convention on child abduction. See <a href="international-child-abduction-hague-pakistan.html">child taken to or from Pakistan</a>.'),
        ("Business and contracts", 'Investing in or running a business in Pakistan: company and partnership set-up, contracts, partner disputes and recovery of money.'),
        ("Government and travel issues", 'Exit Control List and other travel restrictions, NADRA and passport problems, and writ petitions against government departments.'),
    ]
    steps = [
        ("1. Tell us what happened", "Send a short message on WhatsApp or email with your name, the city in Pakistan involved and a summary of the problem. Scanned documents are enough to start."),
        ("2. Consultation by call", "We speak by phone or WhatsApp call at a time that suits your time zone, explain your options and the time limits, and tell you what we need."),
        ("3. Power of attorney", "Where a case has to be filed, you sign a power of attorney, usually attested at the Pakistani embassy or consulate where you live, so that we can act for you."),
        ("4. Updates after every step", "We send you updates after hearings and important steps, so you know where your matter stands without having to travel."),
    ]
    body = phead("Overseas Pakistanis desk", "Legal help in Pakistan for Pakistanis living in the UK, Europe, the Gulf, North America and elsewhere, handled remotely wherever the law allows.", "Overseas clients") + f"""
<section class="band">
 <div class="wrap">
  <div class="intro"><span class="kicker">What we handle</span><h2>Your legal matters in Pakistan, while you live abroad</h2>
  <p>For Pakistanis abroad, distance, time zones and unfamiliar procedure make it easy for property, family and criminal matters at home to go wrong. We act for you in Islamabad and across Pakistan, and keep you informed throughout.</p></div>
  {_cards(items)}
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">How it works</span><h2>Working with us from abroad</h2></div>
  {_cards(steps)}
  <p class="note">Some steps, such as appearing for pre-arrest bail or recording evidence, may need you to be present in Pakistan. We tell you at the start which steps can be done remotely and which cannot.</p>
  {_cta("Contact the overseas desk")}
 </div>
</section>
"""
    ld = {"@context": "https://schema.org", "@type": "Service", "name": "Legal services for overseas Pakistanis", "serviceType": "Legal services",
          "provider": {"@type": "LegalService", "name": FIRM, "url": SITE_URL + "/"}, "areaServed": {"@type": "Country", "name": "Pakistan"},
          "description": "Property, inheritance, family, criminal and business matters in Pakistan handled for Pakistanis living abroad."}
    page("overseas-clients.html", "Lawyer for overseas Pakistanis in Islamabad", "Legal help in Pakistan for overseas Pakistanis: protective bail, property and qabza, inheritance, khula and custody, and business matters, handled remotely through Rawan Law (RLAC), Islamabad.", body, f'<script type="application/ld+json">{json.dumps(ld)}</script>' + chr(10))

    # ---------- How we work
    steps = [
        ("1. First conversation", "Call or WhatsApp us, email us, or meet us at our G-11 office by appointment. Tell us briefly what has happened and share any papers you have."),
        ("2. Clear advice", "We explain the law that applies, the right forum, the time limits, the realistic options and the likely steps, in plain English, Urdu or Pashto."),
        ("3. Agreed scope", "Before we start, we agree with you what we will do and on what terms, so there are no surprises later."),
        ("4. Action and updates", "We prepare and file your matter, appear for you, and update you after each hearing or important development."),
    ]
    values = [
        ("Confidentiality", "What you tell us stays with us. We never publish client names or case details, on this website or anywhere else."),
        ("Honest advice", "We tell you plainly where you stand, including the risks. No lawyer can promise a result, and we never do."),
        ("Preparation", "Every file is prepared on the assumption that it may have to be argued at the next level, up to the High Court."),
        ("Responsiveness", "Legal problems are stressful. We answer messages promptly and act quickly where time limits or liberty are at stake."),
    ]
    body = phead("How we work", "What to expect when you bring a matter to Rawan Law, from the first call to the final order.", "How we work") + f"""
<section class="band">
 <div class="wrap">
  <div class="intro"><span class="kicker">The process</span><h2>From first call to final order</h2></div>
  {_cards(steps)}
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <div class="intro"><span class="kicker">Our commitments</span><h2>What every client can expect</h2></div>
  {_cards(values)}
  {_cta("Book a consultation")}
 </div>
</section>
"""
    page("how-we-work.html", "How we work with clients", "How Rawan Law (RLAC), Islamabad works with clients: first conversation, clear advice, agreed scope, regular updates, confidentiality and honest advice.", body)

    # ---------- Careers
    body = phead("Careers and internships", "Rawan Law is a growing Islamabad partnership. We are glad to hear from people who want to build a serious litigation and advisory practice.", "Careers") + f"""
<section class="band">
 <div class="wrap">
  {_cards([
      ("Advocates and associates", "Advocates who want hands-on court work across civil, criminal, family, banking and corporate matters, and who take preparation seriously."),
      ("Future partners", "RLAC is a partnership and is open to discussions with experienced advocates who share its standards and want to grow a practice together."),
      ("Law students and interns", "Students who want real exposure to drafting, research and court proceedings in Islamabad. Internships are offered when a place is available."),
  ])}
  <div class="prose" style="margin-top:26px">
   <h2>How to apply</h2>
   <p>Email your CV and a short cover note to <a href="mailto:{EMAIL}">{EMAIL}</a>, with the subject line "Application: associate", "Application: partnership" or "Application: internship". Tell us what kind of work interests you and when you are available. We reply to applications that match our current needs.</p>
  </div>
 </div>
</section>
"""
    page("careers.html", "Careers and internships", "Careers at Rawan Law (RLAC), Islamabad: opportunities for advocates, future partners and law student interns.", body)

    return ["overseas-clients.html", "how-we-work.html", "careers.html"]
