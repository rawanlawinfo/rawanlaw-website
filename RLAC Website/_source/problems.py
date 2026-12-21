# Plain-language "legal problem" pages, loaded by build.py with exec(..., globals()).
# Each page answers a question people search for, then leads to the contact page.
# General information only: no promises, no results, no fees.

PROBLEMS = [
 ("cheque-bounce-case-pakistan", "Contracts and money", "Cheque bounce case in Pakistan: what you can do",
  "A cheque given to you has bounced. Pakistani law offers both a criminal and a civil route.",
  ["<p>When a cheque is dishonoured, the person holding it usually has two separate remedies. They can be used together, but each has its own forum and requirements.</p>",
   "<p><b>Criminal route.</b> Section 489-F of the Pakistan Penal Code makes it an offence to dishonestly issue a cheque towards repayment of a loan or fulfilment of an obligation which is then dishonoured. The usual first step is an application to the police for registration of an FIR. If the police refuse, an application can be made to the Justice of Peace under section 22-A CrPC.</p>",
   "<p><b>Civil route.</b> A summary suit for recovery can be filed on the cheque under Order XXXVII of the Code of Civil Procedure. In a summary suit the defendant has to obtain the court's leave before being allowed to defend, which can make recovery quicker than an ordinary suit.</p>"],
  ["Keep the original cheque and the bank's return memo (the slip showing why it bounced).", "Collect any written proof of the loan or deal: agreements, receipts, messages.", "Send a legal notice demanding payment, where appropriate.", "Decide with your lawyer whether to file an FIR, a summary suit, or both."],
  [("Is a bounced cheque a criminal offence in Pakistan?", "It can be. Section 489-F PPC covers a cheque issued dishonestly towards a loan or obligation that is then dishonoured. Whether it applies depends on the facts, such as why the cheque was given."),
   ("Can I recover my money through a civil case?", "Yes. A summary suit under Order XXXVII CPC can be filed on the cheque. The criminal case punishes; the civil case is the usual way to get the money back."),
   ("Is there a time limit?", "Yes. Civil recovery claims are subject to limitation, so do not wait. Get advice as soon as the cheque is returned.")]),

 ("khula-procedure-pakistan", "Family", "Khula in Pakistan: how a wife can seek divorce through the court",
  "Khula is the right of a Muslim wife to seek dissolution of marriage through the Family Court.",
  ["<p>A wife who no longer wishes to continue the marriage can file a suit for dissolution of marriage on the basis of khula before the Family Court. In Islamabad, family cases are heard by the Family Courts under the West Pakistan Family Courts Act 1964. Other grounds for dissolution are listed in the Dissolution of Muslim Marriages Act 1939.</p>",
   "<p>The court first attempts reconciliation. Where reconciliation fails, the court can pass a decree for dissolution on the basis of khula. The court may direct the wife to return the dower (haq mehr) or benefits she received, depending on the facts.</p>",
   "<p>Claims for maintenance, dower, dowry articles and custody of children can often be joined with, or filed alongside, the khula suit.</p>"],
  ["Gather the nikahnama, CNICs and the children's B-forms or birth certificates.", "Note the dower amount and what was actually paid.", "List dowry articles and gifts, with any receipts or photographs.", "Meet a family lawyer to draft the suit and any related claims."],
  [("Does the husband have to agree to khula?", "No. Khula is granted by the court on the wife's suit. The husband is summoned and heard, but his consent is not required for the court to decide."),
   ("Will I have to return the haq mehr?", "The court may order return of the dower or other benefits received from the husband. The outcome depends on the facts of each case."),
   ("Can overseas Pakistani women file for khula?", "Yes. A suit can be filed through an attorney or counsel in Pakistan; ask us how the documents should be attested.")]),

 ("talaq-divorce-procedure-pakistan", "Family", "Talaq (divorce) procedure in Pakistan",
  "A husband's talaq must be followed by written notice under the Muslim Family Laws Ordinance 1961.",
  ["<p>Under section 7 of the Muslim Family Laws Ordinance 1961, a husband who pronounces talaq must give written notice to the Chairman of the concerned Union Council (or the equivalent local body in Islamabad) and send a copy to his wife.</p>",
   "<p>The Chairman constitutes an Arbitration Council to attempt reconciliation. Unless revoked, the talaq becomes effective after ninety days from the day the notice is delivered to the Chairman, or at the end of the pregnancy if the wife is pregnant.</p>",
   "<p>After the period ends, a divorce effectiveness certificate can be obtained from the Union Council, which is often needed for NADRA records, remarriage and travel documents.</p>"],
  ["Keep copies of the talaq deed and the notice sent to the Union Council.", "Make sure a copy reaches the wife and keep proof of delivery.", "Follow up for the divorce effectiveness certificate after ninety days.", "Settle dower, maintenance and custody, which do not end automatically."],
  [("Is a verbal talaq enough?", "The law requires written notice to the Chairman of the Union Council. Failing to give notice is an offence and causes problems later with records and remarriage."),
   ("When does the divorce take effect?", "Ninety days after notice reaches the Chairman, unless revoked, or when a pregnancy ends if that is later."),
   ("Does the wife still get her dower?", "Unpaid dower remains payable. Maintenance during the iddat period and the children's maintenance are separate rights.")]),

 ("child-custody-pakistan", "Family", "Child custody and guardianship in Pakistan",
  "Custody disputes are decided by the Guardian Court, with the child's welfare as the main consideration.",
  ["<p>Custody (hizanat) and guardianship of minors are decided by the Guardian Judge under the Guardians and Wards Act 1890. In Islamabad, the Family Courts also act as Guardian Courts.</p>",
   "<p>The court's main consideration is the welfare of the minor. It looks at the child's age and needs, each parent's circumstances, the child's own wishes where the child is old enough, and any other relevant factor. The parent who does not have custody is usually granted a visitation schedule.</p>",
   "<p>Where a child has been taken abroad, or brought to Pakistan from abroad, without consent, the Hague Convention on the Civil Aspects of International Child Abduction and related procedures may apply.</p>"],
  ["Collect the children's birth certificates or B-forms and school records.", "Write a short history of who has cared for the children and where they live.", "Keep messages and records about visits, expenses and any incidents.", "Seek advice quickly if there is a risk that a child will be taken out of the country."],
  [("Does the mother always get custody of young children?", "Not automatically. The court decides on the welfare of the child, though the mother's claim to custody of young children is given weight in many cases."),
   ("Can the other parent meet the children?", "Usually yes. The court can fix a visitation schedule, including meetings in court premises where needed."),
   ("What if my child is taken abroad?", "Act quickly. International cases can involve the Hague Convention and the courts of more than one country.")]),

 ("maintenance-for-wife-and-children-pakistan", "Family", "Maintenance for wife and children in Pakistan",
  "A wife and children can claim maintenance through the Family Court, including interim maintenance while the case is pending.",
  ["<p>A father is responsible for maintaining his children, and a husband for maintaining his wife during the marriage and the iddat period. Where maintenance is not paid, a suit can be filed before the Family Court.</p>",
   "<p>The Family Court can order interim maintenance while the case is pending, and can fix the amount of future maintenance. Past maintenance can also be claimed in many cases.</p>",
   "<p>Maintenance claims are often filed together with claims for dower, dowry articles or custody.</p>"],
  ["Note the husband's or father's job, income and assets, as far as you know them.", "List the children's school fees, medical and living expenses.", "Keep proof of any payments made or refused.", "Bring the nikahnama, CNICs and children's documents to the first meeting."],
  [("Can I get maintenance before the case ends?", "Yes. The Family Court can fix interim maintenance at an early stage of the case."),
   ("How is the amount decided?", "The court considers the payer's means and the reasonable needs of the wife and children."),
   ("What if the order is not obeyed?", "The decree can be executed through the Family Court, which has powers to enforce payment.")]),

 ("bail-in-islamabad", "Criminal", "How to get bail in Islamabad: pre-arrest and post-arrest bail",
  "Bail can be sought before arrest, to avoid it, or after arrest, to be released while the case continues.",
  ["<p><b>Pre-arrest bail</b> is sought under section 498 CrPC when a person fears arrest in a case. It is an extraordinary relief, and the court looks at whether the case appears to be motivated by ill will or is otherwise unjustified.</p>",
   "<p><b>Post-arrest bail</b> is sought under section 497 CrPC after arrest. In bailable offences bail is a right under section 496 CrPC. In non-bailable offences it is at the court's discretion, and the court considers the evidence, the seriousness of the offence and other factors.</p>",
   "<p>Bail applications are usually filed first before the Magistrate or Sessions Court, and then, if refused, before the Islamabad High Court.</p>"],
  ["Get a copy of the FIR, or its number and police station.", "Note the date of arrest or of any police notice.", "Collect documents that support your side of the story.", "Contact a criminal lawyer early: timing matters in bail matters."],
  [("Can I get bail before I am arrested?", "Yes. Pre-arrest bail can be sought under section 498 CrPC, but the court grants it only in suitable cases and you must appear in court. If you are abroad, see our guide on protective bail."),
   ("Is bail a right?", "In bailable offences, yes. In non-bailable offences it is at the court's discretion."),
   ("Where is a bail application filed in Islamabad?", "Usually first in the Magistrate's or Sessions Court, and then in the Islamabad High Court if it is refused.")]),

 ("illegal-possession-of-property-pakistan", "Property and inheritance", "Illegal possession (qabza) of property: Illegal Dispossession Act 2005",
  "Pakistani law provides criminal and civil remedies against illegal occupation (qabza) of property.",
  ["<p>The Illegal Dispossession Act 2005 allows the owner or lawful occupier of property to file a complaint before the Court of Session against a person who has entered into or taken possession of the property without lawful authority. The court can order the property to be restored.</p>",
   "<p>Civil remedies are also available. A suit under section 9 of the Specific Relief Act 1877 can be filed to recover possession by a person dispossessed without due course of law, but it must be filed within six months of dispossession. Other suits, such as for possession based on title, declaration and injunction, may also be appropriate.</p>",
   "<p>Acting quickly matters, both for evidence and for time limits.</p>"],
  ["Collect title documents: registry, mutation (intiqal), allotment letter or lease.", "Note the date you were dispossessed and keep photographs or videos.", "Keep utility bills and other proof that you were in possession.", "Speak to a property lawyer before taking matters into your own hands."],
  [("Can I file a criminal case for qabza?", "Yes. A complaint can be filed under the Illegal Dispossession Act 2005 before the Court of Session."),
   ("Is there a deadline?", "A suit under section 9 of the Specific Relief Act must be filed within six months of dispossession. Other remedies have their own time limits."),
   ("I live abroad. Can I still act?", "Yes. Overseas owners can act through a properly attested power of attorney and counsel in Pakistan.")]),

 ("recover-money-loan-pakistan", "Contracts and money", "How to recover money you lent in Pakistan",
  "If a loan or payment is not returned, a recovery suit can be filed in the civil court.",
  ["<p>Money lent to a friend, relative or business partner can be recovered through a civil suit for recovery. Where the claim is based on a cheque, promissory note or bill of exchange, a faster summary suit under Order XXXVII CPC may be available.</p>",
   "<p>Before filing, a legal notice demanding repayment is usually sent. It sets out the claim and often leads to settlement.</p>",
   "<p>Recovery suits are subject to limitation, so claims should not be left for years.</p>"],
  ["Collect proof of the payment: bank transfers, receipts, cheques or agreements.", "Keep messages in which the borrower admits the debt or promises to pay.", "Note the dates of the loan and of any part-payments.", "Send a legal notice through a lawyer before filing."],
  [("I gave cash with no written agreement. Can I still recover it?", "Possibly. Messages, witnesses and other evidence can prove a loan, but a case is easier with written proof."),
   ("What is a summary suit?", "A faster civil procedure under Order XXXVII CPC for claims based on negotiable instruments such as cheques. The defendant needs the court's leave to defend."),
   ("Can I also file a criminal case?", "Only where the facts amount to an offence, such as a dishonoured cheque under section 489-F PPC or cheating. A simple unpaid loan is usually a civil matter.")]),

 ("workplace-harassment-complaint-pakistan", "Workplace", "Workplace harassment complaint in Pakistan",
  "Harassment at the workplace can be reported to the organisation's inquiry committee or to the Ombudsperson.",
  ["<p>The Protection against Harassment of Women at the Workplace Act 2010, as amended in 2022, requires organisations to have an inquiry committee and a code of conduct. The 2022 amendment widened the definitions of workplace and harassment.</p>",
   "<p>A complaint can be made to the organisation's inquiry committee or directly to the Ombudsperson. For federal matters and Islamabad, that is the Federal Ombudsperson Secretariat for Protection against Harassment (FOSPAH). The Ombudsperson or committee can recommend penalties, and decisions can be challenged on appeal.</p>",
   "<p>Retaliation against a complainant or witness is itself a ground for complaint.</p>"],
  ["Write down each incident with dates, places and witnesses.", "Keep messages, emails and any other records.", "Check whether your organisation has an inquiry committee.", "Get advice on whether to complain internally or to the Ombudsperson."],
  [("Who can file a complaint?", "An employee or other person at the workplace who faces harassment can complain to the inquiry committee or the Ombudsperson."),
   ("Do I have to complain inside my organisation first?", "No. A complaint can be made directly to the Ombudsperson."),
   ("Can a decision be challenged?", "Yes. The law provides for representation or appeal against the decision.")]),

 ("cybercrime-complaint-pakistan", "Criminal", "Online harassment, blackmail or fraud: filing a cybercrime complaint",
  "Cybercrime in Pakistan is covered by the Prevention of Electronic Crimes Act 2016 and investigated by the NCCIA.",
  ["<p>The Prevention of Electronic Crimes Act 2016 (PECA) covers offences such as unauthorised access to data, electronic fraud, identity misuse, offences against a person's dignity or modesty, and cyberstalking.</p>",
   "<p>Since the 2025 amendments, cybercrime complaints are handled by the National Cyber Crime Investigation Agency (NCCIA), which took over this work from the FIA. Complaints are lodged with the NCCIA, which may conduct an inquiry and register a case.</p>",
   "<p>Cases under PECA are tried by designated courts. A lawyer can help prepare the complaint, follow up the inquiry and protect your privacy.</p>"],
  ["Take screenshots showing usernames, profile links, dates and times.", "Do not delete chats or accounts: they are evidence.", "Do not pay a blackmailer; stop contact and preserve the messages.", "Report the account to the platform as well as to the NCCIA."],
  [("Where do I report online harassment in Pakistan?", "To the National Cyber Crime Investigation Agency (NCCIA), which now handles cybercrime complaints under PECA."),
   ("Will my identity be protected?", "Courts and investigators can take steps to protect victims, especially in cases involving intimate images. Ask your lawyer about this at the start."),
   ("Can I be accused under PECA for a social media post?", "Yes, PECA contains offences relating to online content. If you receive a notice, get advice before appearing.")]),

 ("inheritance-share-denied-pakistan", "Property and inheritance", "Denied your share of inheritance? Your options in Pakistan",
  "Heirs, including women, have enforceable rights to their share of a deceased person's property.",
  ["<p>On a Muslim's death, the estate passes to the legal heirs in the shares fixed by Islamic law. If other family members refuse to give a share, a heir can file a suit for declaration, possession and partition before the civil court.</p>",
   "<p>Depriving a woman of her inheritance by deceitful or illegal means is an offence under section 498A of the Pakistan Penal Code. In Islamabad, the Enforcement of Women's Property Rights Act 2020 also allows a woman to complain to the Ombudsperson where she is denied possession or ownership of her property.</p>",
   "<p>To deal with bank accounts and movable assets, heirs need a succession certificate or letters of administration. In Islamabad these can be obtained through NADRA's Succession Facilitation Units where there is no dispute.</p>"],
  ["Collect the death certificate and the family registration certificate (FRC) from NADRA.", "Collect the deceased's property documents, mutation records and bank details.", "List all legal heirs.", "Get advice before signing any relinquishment deed or 'gift' of your share."],
  [("Can a sister be forced to give up her share?", "No. A share given up under pressure can be challenged, and depriving a woman of inheritance by illegal means is a crime."),
   ("How do I get a succession certificate in Islamabad?", "Through NADRA's Succession Facilitation Unit where the heirs agree; disputed cases go to court."),
   ("Is there a time limit to claim inheritance?", "A heir's right to inherit does not end simply because time has passed, but related claims and documents can raise limitation issues. Get advice early.")]),

 ("tenant-eviction-islamabad", "Property and inheritance", "Tenant not paying rent or not leaving? Eviction in Islamabad",
  "In Islamabad, eviction of tenants is governed by the Islamabad Rent Restriction Ordinance 2001.",
  ["<p>A landlord in Islamabad who wants a tenant evicted files an eviction petition before the Rent Controller under the Islamabad Rent Restriction Ordinance 2001. The Ordinance lists the grounds on which eviction can be ordered, such as failure to pay rent and the landlord's own genuine need for the premises.</p>",
   "<p>Tenants also have protections under the same law. Disputes about rent, deposits and repairs often turn on the written tenancy agreement.</p>",
   "<p>Self-help, such as cutting off utilities or forcibly removing a tenant, can expose a landlord to legal action. Use the legal process.</p>"],
  ["Keep the tenancy agreement and proof of ownership.", "Keep a record of rent received and missed payments.", "Send a written notice where required.", "Speak to a lawyer about the correct ground and the Rent Controller's procedure."],
  [("Which court hears eviction cases in Islamabad?", "The Rent Controller, under the Islamabad Rent Restriction Ordinance 2001."),
   ("Can I evict a tenant without going to court?", "No. Forcible eviction or cutting utilities can lead to legal action against the landlord."),
   ("I am a tenant facing eviction. What should I do?", "Do not ignore the notice. Keep proof of rent paid and get advice on your defence.")]),

 ("protective-bail-from-abroad-pakistan", "Criminal", "Protective bail for a case registered while you are abroad",
  "A case has been registered against you in Pakistan while you live or work abroad. Protective (transitory) bail can let you return and face it without being arrested at the airport.",
  ["<p>Overseas Pakistanis often learn of an FIR only when a relative is contacted by the police or when they are told they may be stopped on arrival. Returning without a plan can mean arrest at the airport and days in custody before a bail application is heard.</p>",
   "<p><b>Protective bail</b> is a short, time-bound order of a High Court that stops arrest for a few days so that the accused can appear before the court that actually has jurisdiction over the case and apply for pre-arrest bail there. It does not decide the case on merits. High Courts grant it under section 498 CrPC and, in some cases, under Article 199 of the Constitution.</p>",
   "<p><b>Applying from abroad.</b> Pakistani courts generally expect an accused seeking pre-arrest relief to be physically present in court. Courts have taken different views on whether protective bail can be granted while the person is still outside Pakistan: some High Court judgments have granted time-bound protective bail to allow a person to return and surrender, while others have refused until the person appears. The arrangements therefore have to be planned carefully, case by case, before you travel.</p>",
   "<p>If you have been declared a proclaimed offender, or your name is on a stop list or watch list, that also needs attention before travel.</p>"],
  ["Get the FIR number, police station and date, or a copy of the FIR through a relative.", "Do not ignore police notices sent to your Pakistan address.", "Speak to a criminal lawyer in Pakistan before you book your flight.", "Plan your return so you can appear before the High Court and then the trial court within the protective period.", "Keep your passport, CNIC/NICOP and travel records ready."],
  [("Can I get bail while I am still abroad?", "Courts generally require the accused to appear in person for pre-arrest bail. Some High Courts have granted short protective bail to let a person abroad return and surrender, but practice varies, so get advice on your case before you travel."),
   ("What is the difference between protective bail and pre-arrest bail?", "Protective bail is a short order to let you reach the proper court safely. Pre-arrest bail is then sought from that court, which looks at the case in more detail."),
   ("Will I be arrested at the airport?", "That depends on the case and on whether any travel or watch list entry exists. Planning the return with a lawyer reduces that risk.")]),

 ("false-fir-registered-against-me-pakistan", "Criminal", "A false FIR has been registered against me: what can I do?",
  "If you believe an FIR against you is false or motivated, Pakistani law gives you several options, starting with protecting yourself from arrest.",
  ["<p>An FIR is only the start of a criminal case. It records the complainant's version; it is not proof. The police must then investigate.</p>",
   "<p><b>Protect your liberty first.</b> Where arrest is feared, pre-arrest bail can be sought under section 498 CrPC. Courts look, among other things, at whether the case appears to be motivated by ill will.</p>",
   "<p><b>Put your side before the police.</b> You can join the investigation and give documents and witnesses showing your innocence. Where the investigation is unfair, applications can be made to senior police officers for a change of investigation, and the police may report that the case is false when submitting their report under section 173 CrPC.</p>",
   "<p><b>Quashment.</b> In suitable cases, the High Court can quash an FIR or proceedings under section 561-A CrPC or Article 199 of the Constitution, for example where the facts alleged do not make out any offence. Courts use this power sparingly.</p>",
   "<p>Making a false report to the police is itself an offence under the Pakistan Penal Code, and a false case can also lead to a claim for malicious prosecution once it ends in your favour.</p>"],
  ["Get a copy of the FIR and note the sections of law applied.", "Collect documents, messages and witnesses that show what really happened.", "Do not contact the complainant in a way that could be seen as pressure.", "See a criminal lawyer about pre-arrest bail before the police call you."],
  [("Can a false FIR be cancelled?", "Yes, in suitable cases: through the police report after investigation, by the trial court, or by the High Court quashing it where no offence is made out."),
   ("Should I join the investigation?", "Usually yes, with legal advice, especially once you have bail. It is your chance to put your evidence on record."),
   ("Can I take action against the person who filed it?", "A false report is an offence, and a claim for malicious prosecution may be possible after you are cleared.")]),

 ("quash-fir-pakistan", "Criminal", "How to get an FIR quashed in Pakistan",
  "Quashment ends criminal proceedings early. The High Court can do this only in limited situations.",
  ["<p>The High Court has inherent powers under section 561-A of the Code of Criminal Procedure, and constitutional jurisdiction under Article 199, to quash an FIR or criminal proceedings to prevent abuse of the process of the court or to secure the ends of justice.</p>",
   "<p>Courts generally quash an FIR where, even if everything in it is taken as true, no offence is made out; where the dispute is purely civil and has been given a criminal colour; or where there is a clear legal bar to the case. Courts are slow to quash where facts are disputed and need evidence, and often prefer that the accused first use remedies before the trial court, such as an application for acquittal under section 249-A or 265-K CrPC.</p>",
   "<p>Where the offence is compoundable and the parties settle, the compromise route under section 345 CrPC may also end the case.</p>"],
  ["Get a certified copy of the FIR and any police report filed.", "Identify why no offence is made out: our lawyer will check each section applied.", "Gather documents showing the dispute is civil, such as agreements or pending civil suits.", "Consider pre-arrest bail at the same time, since a quashment petition does not by itself stop arrest."],
  [("When will the High Court quash an FIR?", "Usually where the FIR, read as a whole, does not disclose any offence, or where continuing the case would clearly be an abuse of process."),
   ("Can a civil dispute be turned into a criminal case?", "It happens often, for example in money or property disputes. Courts can quash such cases where there is no criminal element."),
   ("Does filing for quashment stop my arrest?", "Not automatically. Pre-arrest bail is a separate remedy and may need to be sought alongside.")]),

 ("fraud-cheating-case-pakistan", "Criminal", "Fraud, cheating and forgery cases in Pakistan",
  "Whether you were cheated or have been accused of fraud, these cases often mix criminal and civil law.",
  ["<p>The Pakistan Penal Code deals with cheating (section 420), criminal breach of trust (section 406), and forgery and use of forged documents (sections 467, 468 and 471), among others. Many disputes over money, property deals, investments or business partnerships end up being reported under these sections.</p>",
   "<p><b>If you were defrauded,</b> you can report the matter to the police for registration of an FIR, and in certain cases to the FIA or other agencies depending on the nature of the fraud. A civil suit for recovery or for cancellation of a forged document can run alongside the criminal case.</p>",
   "<p><b>If you are accused,</b> the first questions are whether the facts amount to a criminal offence at all or are a civil dispute, whether pre-arrest bail is needed, and what documents show your side.</p>"],
  ["Keep all agreements, receipts, bank transfers and messages about the deal.", "Write a timeline of what was promised, paid and received.", "If documents were forged, keep the originals safe and note where the forged ones were used.", "Get advice before filing or responding, so the criminal and civil routes are used together."],
  [("Is not returning money always cheating?", "No. Cheating requires dishonest intention at the time of the deal. A simple failure to pay a debt is often a civil matter."),
   ("Can I recover my money through the criminal case?", "The criminal case aims at punishment. Recovery is usually pursued through a civil suit, though a settlement may come out of either."),
   ("Who investigates large frauds?", "Ordinary cases go to the local police. Some categories, such as certain banking, immigration or cross-border frauds, fall within the FIA's jurisdiction.")]),

 ("narcotics-case-lawyer-islamabad", "Criminal", "Narcotics case in Islamabad: bail and defence",
  "Narcotics cases under the Control of Narcotic Substances Act 1997 carry heavy punishments. Early legal advice matters.",
  ["<p>Cases involving possession or trafficking of narcotics are tried under the Control of Narcotic Substances Act 1997 (CNSA) before the Special Courts. Punishment depends largely on the type and quantity of the substance alleged to have been recovered.</p>",
   "<p>In bail and at trial, courts look closely at how the recovery was made and documented: the recovery memo, the witnesses, how samples were taken, sealed and kept in safe custody, when they reached the chemical examiner, and the chemical report itself. Gaps in this chain are often central to the defence.</p>",
   "<p>Families usually first contact a lawyer after an arrest. Bail is sought before the Special Court, and if refused, before the High Court.</p>"],
  ["Note the date, time and place of arrest and who was present.", "Get the FIR number and police station or agency (police or ANF).", "Do not sign statements without legal advice.", "Contact a criminal lawyer quickly to assess bail."],
  [("Is bail possible in a narcotics case?", "It depends heavily on the quantity alleged and the facts. In smaller quantities bail is more commonly considered; in larger quantities courts are strict."),
   ("Which court hears narcotics cases?", "Special Courts constituted under the CNSA try these cases, with appeals and bail matters going to the High Court."),
   ("What is the chemical report?", "It is the laboratory report confirming what the recovered substance is. Its timing and the handling of samples are often challenged.")]),

 ("murder-case-bail-compromise-pakistan", "Criminal", "Murder and hurt cases: bail, trial and compromise",
  "Offences against the human body, including murder and hurt, are governed by the qisas and diyat provisions of the Pakistan Penal Code.",
  ["<p>Murder (section 302 PPC) and hurt (sections 332 to 337 PPC and onward) are among the most serious offences. Bail in such cases is granted with caution and depends on the material against each accused, including the role attributed to them in the FIR and in the evidence.</p>",
   "<p>Many of these offences are compoundable: the legal heirs of the victim, or the victim of hurt, may compromise under section 345 CrPC, sometimes against payment of badl-i-sulh or diyat. A compromise usually needs the court's permission and must involve all legal heirs, including minors through their guardians. In certain circumstances, for example where the offence falls under fasad-fil-arz, the court may still punish despite a compromise.</p>",
   "<p>These cases involve both parties' families and require careful handling of evidence, witnesses and, where it happens, settlement.</p>"],
  ["Get a copy of the FIR and note the role attributed to each accused.", "Collect evidence of any plea of alibi or self-defence early.", "If a compromise is discussed, identify all legal heirs of the deceased.", "Engage counsel for both the bail and trial stages."],
  [("Can a murder case be settled?", "Murder is compoundable by the legal heirs under section 345 CrPC, with the court's permission, but the court may still punish in some situations."),
   ("Who must agree to a compromise?", "All legal heirs of the deceased. The shares of minor heirs must be protected through the court."),
   ("Can an accused get bail in a murder case?", "Yes, in suitable cases, depending on the evidence, the role attributed and other factors. It is decided on the facts of each case.")]),

 ("fia-notice-case-islamabad", "Criminal", "Received an FIA notice or facing an FIA case?",
  "The Federal Investigation Agency investigates certain federal offences. A notice from the FIA should be handled with advice.",
  ["<p>The FIA investigates offences listed in the schedule to the Federal Investigation Agency Act 1974, including certain immigration and human smuggling offences, money laundering under the Anti-Money Laundering Act 2010, some banking frauds and corruption by federal employees. Cybercrime complaints are now handled by the National Cyber Crime Investigation Agency.</p>",
   "<p>The FIA usually begins with an inquiry and may send a notice calling a person to appear and answer questions or produce documents. An inquiry can later be converted into a case (FIR).</p>",
   "<p>Depending on the stage, the remedies include responding through counsel, pre-arrest bail before the competent court, and in suitable cases a petition before the High Court against an unlawful notice or inquiry.</p>"],
  ["Read the notice carefully: note the inquiry number, the officer and the date to appear.", "Do not ignore the notice, and do not appear without preparing.", "Collect the documents the notice asks for and any that support you.", "See a lawyer before the date given, especially if arrest is possible."],
  [("Do I have to appear when the FIA calls me?", "A lawful notice should be taken seriously. A lawyer can advise whether to appear, what to bring, and whether any protective step is needed first."),
   ("Can an FIA inquiry be challenged?", "In suitable cases, yes, for example where the notice is vague or the matter is outside the FIA's powers, through a petition in the High Court."),
   ("Does the FIA still handle cybercrime?", "Cybercrime work under PECA has moved to the National Cyber Crime Investigation Agency (NCCIA).")]),

 ("illegal-detention-habeas-corpus-pakistan", "Criminal", "A family member is in illegal custody: habeas corpus",
  "If someone has been picked up and is being held without lawful authority, the court can order them to be produced.",
  ["<p>Where a person is detained illegally, by police or by a private person, an application can be made to the Sessions Court (as Justice of Peace) or to the High Court under section 491 CrPC, or a petition filed in the High Court under Article 199 of the Constitution.</p>",
   "<p>The court can order a bailiff to search for and recover the detained person, or direct the authorities to produce them and explain the detention. If no lawful basis is shown, the court can order release.</p>",
   "<p>The law requires that an arrested person be produced before a magistrate within 24 hours, excluding travel time. Being held for days with no record is a warning sign that needs urgent action.</p>"],
  ["Write down when, where and by whom the person was taken, with any witnesses.", "Check with the local police station whether an arrest has been recorded.", "Keep photos, CCTV or messages that show the pick-up.", "Contact a lawyer immediately: these petitions are heard urgently."],
  [("Who can file a habeas corpus petition?", "Usually a close relative or anyone who knows of the detention can file it on the detained person's behalf."),
   ("How quickly can it be heard?", "Courts treat illegal detention as urgent, often hearing it the same or next day."),
   ("What if the person was legally arrested?", "If there is a lawful arrest in a case, the remedy is usually bail rather than habeas corpus.")]),

 ("criminal-appeal-against-conviction-pakistan", "Criminal", "Appeal against conviction or acquittal in Pakistan",
  "A conviction can be challenged in appeal, and a complainant can appeal against an acquittal, but strict time limits apply.",
  ["<p>A person convicted by a Magistrate can usually appeal to the Sessions Court, and a person convicted by a Sessions Court or Special Court to the High Court. A complainant or the State can appeal against an acquittal, with the time limits for such appeals being particularly short.</p>",
   "<p>While the appeal is pending, the appellate court can suspend the sentence and release the convict on bail in suitable cases, for example in short sentences or where the appeal is not decided within a reasonable time.</p>",
   "<p>Appeals are decided on the trial record, so the evidence recorded at trial, the reasoning of the judgment and any legal defects are what matter.</p>"],
  ["Obtain a certified copy of the judgment immediately.", "Note the date of the judgment: the limitation period runs from it.", "Collect the trial record, including statements of witnesses.", "Ask a lawyer to assess grounds for appeal and suspension of sentence."],
  [("How long do I have to file an appeal?", "Time limits are short and depend on the court and on whether it is against conviction or acquittal. Act within days, not months."),
   ("Can I get bail after conviction?", "The appellate court can suspend the sentence and grant bail in suitable cases while the appeal is pending."),
   ("Can new evidence be produced in appeal?", "Only in limited circumstances with the court's permission. Appeals mainly examine the existing record.")]),

 ("defamation-case-pakistan", "Criminal", "Defamation in Pakistan: civil suit or criminal case",
  "If someone has damaged your reputation by false statements, in person, in print or online, you have civil and criminal options.",
  ["<p><b>Civil remedy.</b> The Defamation Ordinance 2002 allows a person who has been defamed to sue for damages and other relief. A legal notice to the defendant is a required first step within a short period after you learn of the publication, followed by the suit.</p>",
   "<p><b>Criminal remedy.</b> Defamation is also an offence under sections 499 and 500 of the Pakistan Penal Code. Online defamation and fake profiles may also fall under the Prevention of Electronic Crimes Act 2016, with complaints going to the National Cyber Crime Investigation Agency.</p>",
   "<p>Truth and fair comment on matters of public interest are among the defences, so the facts and proof matter.</p>"],
  ["Save the statement or post: screenshots with date, time and link.", "Note when you first learned of it, because time limits are short.", "Record who saw it and how it affected you.", "Get advice before replying publicly."],
  [("Is there a time limit for a defamation claim?", "Yes. Under the Defamation Ordinance, notice must be given and the suit filed within short time limits, so act quickly."),
   ("Is online defamation covered?", "Yes. Social media posts can be defamatory, and PECA 2016 provides an additional criminal route."),
   ("Can I get the post removed?", "Removal can be sought through the platform, the regulator or the court, depending on the case.")]),

 ("dowry-and-dower-recovery-pakistan", "Family", "Recovering dowry articles and haq mehr (dower)",
  "A wife can recover unpaid dower and her dowry articles through the Family Court.",
  ["<p><b>Dower (haq mehr)</b> is the wife's right under the nikah. Prompt dower is payable on demand, and deferred dower becomes payable on divorce or death or as agreed. Unpaid dower can be claimed through a suit in the Family Court.</p>",
   "<p><b>Dowry articles and gifts</b> belong to the wife. Where they are kept back by the husband or his family, the Family Court can order their return or payment of their value. The Dowry and Bridal Gifts (Restriction) Act 1976 also deals with dowry.</p>",
   "<p>These claims are often filed together with suits for maintenance, khula or custody.</p>"],
  ["Keep the nikahnama, which records the dower and how it is payable.", "Make a list of dowry articles with approximate values, receipts and photos.", "Note who has the articles now.", "Bring witnesses who saw the articles given or taken."],
  [("Can I claim dower after divorce?", "Yes. Unpaid dower remains a debt owed to the wife and can be claimed after divorce."),
   ("What if I have no receipts for dowry?", "Photos, a list signed at the time, and witnesses can also be used to prove dowry."),
   ("Is there a time limit?", "Yes. Claims should be filed without delay; ask a lawyer about the limitation period for your claim.")]),

 ("court-marriage-pakistan", "Family", "Court marriage in Pakistan: what the law requires",
  "So-called court marriage is a nikah between two adults of their own free will, followed by registration.",
  ["<p>Pakistani law does not have a separate kind of marriage called court marriage. The term usually means a nikah performed by two adults of their own free choice, often with a lawyer's help, and registered with the nikah registrar under the Muslim Family Laws Ordinance 1961.</p>",
   "<p>Both parties must be adults and must consent freely. The nikahnama should be properly filled and registered with the Union Council or local body so it is recorded in NADRA's records. Superior courts have repeatedly held that an adult Muslim woman can marry of her own free will.</p>",
   "<p>Families sometimes respond with FIRs alleging abduction or with threats. In such cases, protection can be sought from the court, including through a petition to the High Court.</p>"],
  ["Both parties should bring original CNICs and photographs.", "Ensure the nikahnama is completed fully and registered, not just signed.", "Keep copies of the registered nikahnama and NADRA marriage certificate.", "If you fear threats or a false FIR, see a lawyer about protection quickly."],
  [("Is court marriage legal in Pakistan?", "Yes, if it is a valid nikah between consenting adults and is registered as the law requires."),
   ("Do we need our parents' permission?", "Superior courts have held that adult Muslims can marry of their own free will. Family consent is not a legal requirement for adults."),
   ("What if a false abduction case is filed?", "The court can be approached for protection and, where the woman is an adult who married by choice, such cases can be challenged.")]),

 ("second-marriage-permission-pakistan", "Family", "Second marriage in Pakistan: permission under section 6 MFLO",
  "A husband who wants to marry again during an existing marriage must first obtain permission from the Arbitration Council.",
  ["<p>Section 6 of the Muslim Family Laws Ordinance 1961 requires a man who wishes to contract another marriage while a marriage subsists to apply to the Chairman of the Union Council (or equivalent local body), stating the reasons and whether the existing wife or wives consent.</p>",
   "<p>An Arbitration Council considers the application and may grant permission if it is satisfied that the proposed marriage is necessary and just. Marrying again without permission is an offence punishable under the Ordinance, and the husband must pay the existing wife's dower immediately.</p>",
   "<p>A second marriage in breach of these rules can also be a ground for the first wife to seek dissolution of marriage under the Dissolution of Muslim Marriages Act 1939.</p>"],
  ["Wives: keep the nikahnama and any proof of the second marriage.", "Husbands: apply to the Union Council before contracting a second marriage.", "Note any notice received from the Arbitration Council.", "Ask a lawyer about a complaint, dower claim or dissolution, depending on your position."],
  [("Can a man marry again without his wife's consent?", "He must apply for permission under section 6 MFLO. The Arbitration Council considers the reasons and the existing wife's position."),
   ("What happens if he does not get permission?", "It is an offence punishable under the Ordinance, and the existing wife's dower becomes payable at once."),
   ("Can the first wife seek divorce?", "Yes. A second marriage in breach of the MFLO is a ground for dissolution under the 1939 Act.")]),

 ("international-child-abduction-hague-pakistan", "Family", "Child taken to or from Pakistan: the Hague Convention",
  "Pakistan is a party to the Hague Convention on the Civil Aspects of International Child Abduction, which provides for the prompt return of wrongfully removed children.",
  ["<p>Pakistan acceded to the 1980 Hague Convention on the Civil Aspects of International Child Abduction in 2016. Where a child habitually resident in one member country is wrongfully removed to, or kept in, another member country, the left-behind parent can seek the child's prompt return through the Central Authorities of the two countries and the courts.</p>",
   "<p>The Convention's focus is on returning the child to the country of habitual residence so that custody can be decided there. It has limited exceptions, for example where there is a grave risk of harm. Where the other country is not a party, or the Convention does not apply, remedies are usually sought in the Guardian Court or by a habeas corpus petition before the High Court.</p>",
   "<p>Time matters: applications made within a year of the removal are treated differently from later ones.</p>"],
  ["Note the date the child was removed or not returned.", "Gather the child's passport details, birth certificate and proof of where the child lived.", "Keep any foreign custody orders and messages about travel.", "Contact a lawyer immediately, and inform the police if you fear removal is imminent."],
  [("Does the Hague Convention apply to Pakistan?", "Yes. Pakistan acceded in 2016, though it applies only between Pakistan and countries that have accepted its accession."),
   ("Does the court decide who gets custody?", "Under the Convention, the court mainly decides whether the child should return. Custody is then decided in the country of habitual residence."),
   ("What if the other country is not a party?", "Remedies are then usually through the Guardian Court or a High Court habeas corpus petition.")]),

 ("guardianship-certificate-minor-property-pakistan", "Family", "Guardianship certificate for a minor's property or share",
  "To manage or sell property inherited by a minor, a guardian usually needs the Guardian Court's appointment and permission.",
  ["<p>When a child inherits a share in property, bank accounts or pension, banks and authorities usually ask for a guardianship certificate. The Guardian Court appoints a guardian of the minor's property under the Guardians and Wards Act 1890.</p>",
   "<p>A guardian of property cannot sell, mortgage or transfer the minor's immovable property without the court's permission, which is given only if it is necessary or clearly to the minor's advantage. The court may also ask how the sale proceeds will be kept for the child.</p>",
   "<p>Guardianship certificates are often needed together with succession certificates or letters of administration.</p>"],
  ["Gather the death certificate, family registration certificate and the child's B-form.", "List the property, accounts or pension the minor has inherited.", "Explain why the guardian needs to manage or sell the property.", "Ask a lawyer to file the guardianship petition."],
  [("Who can be appointed guardian?", "Usually a parent or close relative. The court decides in the minor's best interests."),
   ("Can the mother be guardian of property?", "Yes, the court can appoint the mother or another suitable person as guardian of the minor's property."),
   ("Can I sell the child's share?", "Only with the Guardian Court's prior permission, which is given where the sale is necessary or beneficial to the child.")]),

 ("womens-property-rights-complaint-islamabad", "Property and inheritance", "Women's property rights: complaint to the Ombudsperson",
  "A woman deprived of ownership or possession of her property, including inheritance, can complain to the Ombudsperson in Islamabad.",
  ["<p>The Enforcement of Women's Property Rights Act 2020 applies in the Islamabad Capital Territory. A woman who is deprived of ownership or possession of her property, by force, fraud or coercion, can file a complaint with the Ombudsperson, who is the Federal Ombudsperson for Protection against Harassment.</p>",
   "<p>The Ombudsperson can call for reports from the Deputy Commissioner and other officials, hear the parties, and order that possession or ownership be restored. A complaint can be filed even if a matter is not yet in court; where a case is already pending in court, special rules apply. Provinces have their own laws, such as the Punjab and Khyber Pakhtunkhwa women's property rights laws.</p>",
   "<p>Criminal law also protects women: depriving a woman of her inheritance by deceitful or illegal means is an offence under section 498A of the Pakistan Penal Code.</p>"],
  ["Collect proof of ownership or your share: inheritance mutation, registry or family tree.", "Note who is withholding the property and since when.", "Keep CNICs and the death certificate if the property is inherited.", "Get advice on whether to go to the Ombudsperson, the civil court, or both."],
  [("Who can complain under this law?", "Any woman in Islamabad deprived of ownership or possession of her property, including inherited property."),
   ("Is it faster than a civil case?", "The Ombudsperson process is intended to be quicker, and orders can direct officials to restore possession."),
   ("Is denying a woman her inheritance a crime?", "Yes. Section 498A PPC makes depriving a woman of inherited property by deceitful or illegal means an offence.")]),

 ("partition-of-joint-property-pakistan", "Property and inheritance", "Partition of joint or inherited property",
  "When co-owners or heirs cannot agree on dividing property, the court can partition it or order its sale.",
  ["<p>Inherited houses, plots and agricultural land are often held jointly by several heirs. Any co-owner can ask for partition. Where agreement is not possible, a suit for partition can be filed in the civil court, and in some cases revenue partition is sought before the revenue authorities for agricultural land.</p>",
   "<p>Where property cannot be divided conveniently, the court can order its sale and distribution of proceeds under the Partition Act 1893. Accounts of rent or income received by one co-owner can also be claimed.</p>",
   "<p>Before partition, each heir's share must be clear, which depends on the applicable law of inheritance and the inheritance mutation or succession documents.</p>"],
  ["Gather title documents, inheritance mutations and the family tree.", "Note who is in possession of each part and who collects rent.", "Try a written family settlement first where possible.", "Ask a lawyer whether civil or revenue partition fits your property."],
  [("Can one heir block the sale of joint property?", "No co-owner can be forced to stay joint forever. Any co-owner can seek partition through the court."),
   ("What if the property cannot be divided?", "The court can order a sale and divide the proceeds according to shares."),
   ("Do I need to be in possession to ask for partition?", "No. A co-owner is treated as being in possession through the other co-owners.")]),

 ("fake-registry-cancellation-of-document-pakistan", "Property and inheritance", "Fake registry or forged property documents",
  "If someone has transferred your property using forged documents, you can seek cancellation and file a criminal case.",
  ["<p>Forged sale deeds, fake powers of attorney and impersonation at the registrar's office are common in property fraud. A suit can be filed in the civil court under section 39 of the Specific Relief Act 1877 for cancellation of a void or voidable document, usually along with a declaration and an injunction to stop further transfer.</p>",
   "<p>Forgery and use of forged documents are offences under sections 467, 468 and 471 of the Pakistan Penal Code, so an FIR can also be sought. Where the fraud involves a housing society or authority, a complaint there can help freeze further transfers.</p>",
   "<p>Acting early matters, because a forged title can be sold on to third parties.</p>"],
  ["Get certified copies of the disputed registry, mutation and the registrar's record.", "Keep your original title documents safe.", "Check whether a power of attorney was used, and obtain a copy.", "Ask a lawyer about an injunction to stop further transfers."],
  [("Can a forged registry be cancelled?", "Yes. The civil court can cancel it and declare your title, and stop further dealings meanwhile."),
   ("Should I file an FIR as well?", "Often yes. Forgery is a criminal offence, and the criminal and civil cases can run together."),
   ("I am overseas. Can I still act?", "Yes, through a properly attested power of attorney and counsel in Pakistan.")]),

 ("overseas-pakistani-property-dispute", "Property and inheritance", "Property disputes for overseas Pakistanis",
  "Property in Pakistan illegally occupied, sold or mismanaged while you are abroad can be protected through the courts.",
  ["<p>Overseas Pakistanis often face illegal occupation, misuse of a power of attorney, unpaid rent, or relatives denying their share of inheritance. The same remedies are available to them as to residents: complaints under the Illegal Dispossession Act 2005, civil suits for possession, cancellation and injunction, and partition or recovery suits.</p>",
   "<p>You can act through a lawyer under a special power of attorney attested by the Pakistani mission abroad, or through the procedures provided for overseas Pakistanis. Some courts and authorities have special arrangements for overseas Pakistanis' cases.</p>",
   "<p>Revoking or limiting an old general power of attorney is often the first protective step.</p>"],
  ["Send us copies of title documents and any agreements.", "Tell us what powers of attorney you have given, and to whom.", "Get a power of attorney attested at the Pakistani embassy or consulate for your lawyer.", "Keep evidence of the occupation or misuse: photos, messages, documents."],
  [("Do I need to travel to Pakistan?", "Often not for most of the case. A lawyer can act under an attested power of attorney, though some steps may need your presence."),
   ("Can I cancel a power of attorney I gave a relative?", "Yes. It can be revoked, and the revocation should be recorded and notified to the relevant offices."),
   ("Are there special forums for overseas Pakistanis?", "Some special arrangements exist; we can advise on the forum that fits your case.")]),

 ("specific-performance-of-contract-pakistan", "Contracts and money", "Specific performance: forcing a seller to complete a deal",
  "If a seller backs out of an agreement to sell property, the court can order the deal to be completed.",
  ["<p>Under the Specific Relief Act 1877, a court can order a party to perform a contract instead of only paying damages. This remedy is common in property deals where the buyer has paid earnest money (bayana) under an agreement to sell and the seller refuses to transfer.</p>",
   "<p>Specific performance is a discretionary remedy. Courts usually expect the buyer to show that they were ready and willing to perform their part, often by depositing the balance price in court. The suit must be filed within the limitation period, generally three years from the date fixed for performance or from refusal.</p>",
   "<p>Where the property may be sold to someone else, a temporary injunction can be sought to stop the transfer while the case is pending.</p>"],
  ["Keep the original agreement to sell and receipts of the bayana.", "Collect proof that you were ready to pay the balance: bank statements or a pay order.", "Note the date fixed for completion and the date of refusal.", "Ask a lawyer about filing with an injunction application."],
  [("Can the court force a seller to sell?", "Yes, in suitable cases. The court can order the seller to execute the sale deed, and can execute it through the court if the seller refuses."),
   ("Do I have to deposit the balance amount?", "Courts often direct the buyer to deposit the balance price to show readiness and willingness."),
   ("What is the time limit?", "Generally three years from the date fixed for performance, or from when the seller refused if no date was fixed.")]),

 ("contract-drafting-vetting-pakistan", "Contracts and money", "Contract drafting and vetting before you sign",
  "Most disputes start with a badly written agreement. A lawyer's review before signing costs far less than a court case later.",
  ["<p>We draft and review agreements under Pakistani law, including agreements to sell property, tenancy agreements, partnership deeds, shareholder and joint venture agreements, service and employment contracts, supply and distribution agreements, NDAs, and settlement deeds.</p>",
   "<p>When vetting a contract, we check that the parties are correctly named and authorised, the payment terms and deadlines are clear, the obligations of each side are measurable, there are proper termination, penalty and dispute resolution clauses, stamp duty and registration requirements are met, and the agreement is enforceable under the Contract Act 1872 and other relevant laws.</p>",
   "<p>For property deals, we also check the title chain, mutations and society records before money changes hands.</p>"],
  ["Send us the draft and tell us what you want to achieve.", "Do not pay advance amounts before the agreement is vetted.", "Share background documents: title papers, company documents, earlier drafts.", "Tell us your deadline so we can prioritise the key risks."],
  [("Does an agreement need to be on stamp paper?", "Many agreements attract stamp duty, and some documents must be registered to be fully effective. We check this as part of vetting."),
   ("Is a WhatsApp agreement binding?", "A contract can be formed without a formal document, but proving its terms is harder. A written, signed agreement is far safer."),
   ("Can you review an English or Urdu agreement?", "Yes. We review agreements in both languages.")]),

 ("breach-of-contract-damages-pakistan", "Contracts and money", "Breach of contract: claiming damages in Pakistan",
  "When a party fails to do what a contract requires, the other can claim compensation for the loss caused.",
  ["<p>Under section 73 of the Contract Act 1872, a party who suffers loss because of a breach of contract can claim compensation for loss that naturally arose from the breach or that both parties knew was likely when they made the contract. Section 74 deals with agreed penalty or liquidated damages clauses.</p>",
   "<p>Depending on the contract and the loss, the remedies include a suit for damages, recovery of money paid, specific performance, or arbitration where the contract has an arbitration clause. A legal notice before filing often leads to settlement.</p>",
   "<p>The injured party is also expected to take reasonable steps to limit its loss.</p>"],
  ["Keep the contract, any amendments and all correspondence.", "Write down what the other party failed to do, and when.", "Gather evidence of your loss: invoices, receipts, lost orders.", "Check whether the contract requires arbitration or notice before suing."],
  [("How much compensation can I claim?", "Compensation for loss that naturally flows from the breach, which you must prove. Remote or indirect losses are usually not recoverable."),
   ("What if the contract has a penalty clause?", "Under section 74, the court awards reasonable compensation up to the agreed amount, not automatically the full penalty."),
   ("Must I go to arbitration?", "If the contract has a valid arbitration clause, the court may stay a suit and send the dispute to arbitration.")]),

 ("banking-court-recovery-suit-defence", "Business and banking", "Bank filed a recovery suit against you: banking court defence",
  "Bank recovery suits are heard by Banking Courts under the Financial Institutions (Recovery of Finances) Ordinance 2001, and the first deadline comes quickly.",
  ["<p>When a bank or financial institution claims that a customer has defaulted on a loan, lease or finance facility, it files a recovery suit in the Banking Court under the Financial Institutions (Recovery of Finances) Ordinance 2001.</p>",
   "<p>A defendant cannot defend the suit as of right. They must apply for leave to defend within thirty days of being served with the summons, setting out specific grounds, including disputed amounts, with supporting documents. If leave is refused or not sought in time, the court can pass a decree.</p>",
   "<p>Banks may also sell mortgaged property in certain circumstances under the Ordinance, and borrowers may challenge wrongful charges, markup calculations or the sale process.</p>"],
  ["Note the date the summons was served: the thirty days run from then.", "Collect the finance agreement, statements of account and repayment proof.", "Note any amounts you dispute and why.", "Contact a banking lawyer immediately to prepare the leave to defend application."],
  [("How long do I have to respond?", "An application for leave to defend must be filed within thirty days of service of summons."),
   ("Can I challenge the amount the bank claims?", "Yes. The leave application should state the disputed amounts and the basis, with documents."),
   ("Can the bank sell my mortgaged property?", "The Ordinance allows sale of mortgaged property in certain circumstances, which can be challenged if the procedure is not followed.")]),

 ("business-partner-dispute-pakistan", "Business and banking", "Dispute with a business partner or co-shareholder",
  "Disputes between partners or shareholders can be settled through the right forum, whether the business is a partnership or a company.",
  ["<p><b>Partnerships.</b> Under the Partnership Act 1932, a partner can seek dissolution, rendition of accounts and their share of the business in the civil court. A registered partnership deed and books of account make these claims much easier to prove.</p>",
   "<p><b>Companies.</b> Disputes in private companies, such as exclusion from management, oppression of minority shareholders or misuse of company funds, can be taken to the court under the Companies Act 2017. Issues can also be raised with the SECP in some matters.</p>",
   "<p>Many partnership and shareholder agreements require arbitration or mediation first. Early negotiation, with a clear view of your legal position, often saves the business.</p>"],
  ["Gather the partnership deed or memorandum, articles and shareholder agreement.", "Collect bank statements, accounts and records of contributions.", "Keep messages and minutes of meetings about the dispute.", "Check for an arbitration clause before going to court."],
  [("Can I get my share out of a partnership?", "Yes, through dissolution and rendition of accounts, by agreement or through the court."),
   ("What if majority shareholders shut me out?", "The Companies Act 2017 provides remedies for oppression and mismanagement through the court."),
   ("Is an unregistered partnership enforceable?", "An unregistered firm faces restrictions on suing third parties, but partners can still seek dissolution and accounts.")]),

 ("federal-tax-ombudsman-complaint", "Tax, service and government", "Federal Tax Ombudsman complaint against FBR",
  "If the FBR or a tax officer has treated you unfairly, delayed a refund or acted arbitrarily, you can complain to the Federal Tax Ombudsman.",
  ["<p>The Federal Tax Ombudsman was set up under the Establishment of the Office of Federal Tax Ombudsman Ordinance 2000 to deal with maladministration by the Federal Board of Revenue and its officers. Maladministration includes decisions that are contrary to law or arbitrary, neglect, delay, inefficiency, corruption and discourteous treatment.</p>",
   "<p>Common complaints include delayed income tax and sales tax refunds, wrongful attachment of bank accounts, arbitrary assessments, failure to decide applications, and harassment by officials. Filing a complaint is free, and it can be filed directly by the taxpayer or through a representative.</p>",
   "<p>The FTO cannot take up matters that are already pending before a court or tribunal, and complaints are generally to be made within six months of when the taxpayer learned of the matter. The FTO makes recommendations to the FBR, and a party can make a representation to the President against the FTO's findings.</p>"],
  ["Collect the tax notices, orders and correspondence involved.", "Keep proof of applications or refund claims and their dates.", "Write a short timeline of what the FBR did or failed to do.", "Check that the matter is not already before a court or appellate forum."],
  [("Does it cost anything to complain to the FTO?", "No. Complaints to the FTO are free of charge."),
   ("Can the FTO help with delayed refunds?", "Yes. Refund delays are among the most common complaints the FTO handles."),
   ("Can I go to the FTO if my appeal is pending?", "Generally no. The FTO does not take up matters that are pending before a court or tribunal.")]),

 ("wafaqi-mohtasib-complaint", "Tax, service and government", "Complaint against a federal department: Wafaqi Mohtasib",
  "If a federal government agency has delayed or mishandled your matter, the Wafaqi Mohtasib (Federal Ombudsman) can intervene, free of cost.",
  ["<p>The Wafaqi Mohtasib was established under the Establishment of the Office of Wafaqi Mohtasib (Ombudsman) Order 1983 to deal with maladministration by federal government agencies, such as delay, neglect, arbitrary decisions and inefficiency. Common complaints concern utility companies, pensions, NADRA, passports, Pakistan Post and other federal bodies.</p>",
   "<p>Complaints are free and simple to file. Tax matters against the FBR go to the Federal Tax Ombudsman, and banking complaints to the Banking Mohtasib instead.</p>",
   "<p>For matters the ombudsman cannot resolve, or where a legal right is involved, a writ petition in the High Court may be the appropriate remedy.</p>"],
  ["Make a written application to the department first and keep proof.", "Collect the documents showing the delay or wrong decision.", "Write a short, factual summary of the complaint.", "Ask us whether the ombudsman or the High Court is the better forum."],
  [("Is the Wafaqi Mohtasib free?", "Yes. There is no fee for filing a complaint."),
   ("Which complaints go to other ombudsmen?", "FBR tax matters go to the Federal Tax Ombudsman, banking complaints to the Banking Mohtasib, and workplace harassment to the Federal Ombudsperson for Protection against Harassment."),
   ("Can I go to court instead?", "Where a legal right is involved, a writ petition in the High Court may be available.")]),

 ("writ-petition-against-government-department", "Tax, service and government", "Writ petition against a government department",
  "When a government body acts unlawfully, refuses to act, or violates your fundamental rights, the High Court can intervene under Article 199.",
  ["<p>Article 199 of the Constitution allows the High Court to direct a person performing functions in connection with the affairs of the Federation, a province or a local authority to do what the law requires, or to stop doing what the law does not permit. It also covers illegal detention and the enforcement of fundamental rights.</p>",
   "<p>Common examples include refusal to issue documents or licences, cancellation of allotments, unlawful demolitions, delays in pension, exclusion from tenders, unlawful notices and blacklisting. A writ petition is usually available only where there is no other adequate remedy provided by law.</p>",
   "<p>In Islamabad, such petitions are filed in the Islamabad High Court. Petitions should be filed promptly, since unexplained delay can defeat them.</p>"],
  ["Collect the order, notice or record of the department's refusal.", "Keep copies of your applications and their receipt.", "Note whether the law gives an appeal or other remedy against the order.", "Bring all correspondence to your meeting."],
  [("Can I file a writ petition against any government decision?", "Usually only where the action is unlawful and there is no other adequate remedy, such as a statutory appeal."),
   ("Where is a writ filed in Islamabad?", "In the Islamabad High Court for federal and ICT bodies, depending on the matter."),
   ("Is there a time limit?", "There is no fixed period, but petitions filed after unexplained delay can be dismissed.")]),

 ("service-tribunal-appeal-civil-servant", "Tax, service and government", "Civil servant dismissed, demoted or denied promotion",
  "Federal civil servants challenge most service decisions before the Federal Service Tribunal, after a departmental appeal.",
  ["<p>Federal civil servants facing dismissal, removal, compulsory retirement, reduction in rank, denial of promotion or other adverse action can usually file a departmental appeal or representation first, and then an appeal before the Federal Service Tribunal under the Service Tribunals Act 1973.</p>",
   "<p>Disciplinary proceedings are usually conducted under the Civil Servants (Efficiency and Discipline) Rules 2020. Defects such as no show-cause notice, no inquiry where one was required, or no opportunity to be heard are common grounds of challenge.</p>",
   "<p>Employees of statutory bodies and corporations who are not civil servants may have different remedies, such as a writ petition or a labour forum, depending on their service rules.</p>"],
  ["Collect the show-cause notice, inquiry report and final order.", "Note the date you received each order, because time limits are strict.", "Keep your appointment letter and service record.", "See a service lawyer before the departmental appeal deadline passes."],
  [("Do I have to file a departmental appeal first?", "Usually yes. The Tribunal generally hears appeals after the departmental appeal or representation is decided or the waiting period passes."),
   ("Is there a time limit?", "Yes, and it is short. Delay is a common reason for appeals failing."),
   ("I work for a government corporation. Can I go to the Tribunal?", "It depends on whether you are a civil servant and on your organisation's rules. We can advise on the right forum.")]),

 ("exit-control-list-name-removal-pakistan", "Tax, service and government", "Name on the Exit Control List or a travel ban",
  "If you have been stopped from leaving Pakistan, or your name has been placed on a stop list, there are ways to challenge it.",
  ["<p>The federal government can prohibit a person from leaving Pakistan under the Exit from Pakistan (Control) Ordinance 1981, by placing their name on the Exit Control List (ECL). Other lists, such as the Passport Control List and the Provisional National Identification List, are also used to stop travel.</p>",
   "<p>A person whose name has been placed on such a list can usually seek review from the Ministry of Interior. Where the placement is unlawful, unreasoned, or was made without giving a hearing, a writ petition can be filed in the High Court.</p>",
   "<p>Courts have repeatedly recognised that freedom of movement is a fundamental right that can only be restricted in accordance with law.</p>"],
  ["Note where and when you were stopped, and what you were told.", "Request in writing the reason for placing your name on the list.", "Collect any case papers that may be the basis for the ban.", "Ask a lawyer about review and a High Court petition."],
  [("How do I know if my name is on the ECL?", "Often people learn of it at the airport. A lawyer can make enquiries and request the order."),
   ("Can the ECL decision be challenged?", "Yes, through review by the Ministry of Interior and, where unlawful, a writ petition in the High Court."),
   ("Can I travel for medical treatment or work?", "Permission for a particular trip can sometimes be sought from the government or the court.")]),

 ("wrongful-termination-pakistan", "Workplace", "Wrongfully terminated or salary not paid?",
  "Employees and workers in Pakistan can challenge unfair dismissal and recover unpaid salary and dues before labour forums or courts.",
  ["<p>The right forum depends on your status. Workers covered by labour laws can usually raise a grievance with the employer and then approach the Labour Court or, for establishments operating in more than one province, the National Industrial Relations Commission (NIRC). Managerial staff and contract employees often rely on their contract and the civil courts.</p>",
   "<p>Claims commonly include reinstatement, back benefits, unpaid salary, gratuity, provident fund, leave encashment and notice pay. Government employees have separate remedies through service tribunals or writ petitions.</p>",
   "<p>Labour grievances have short time limits, so act soon after the termination or refusal to pay.</p>"],
  ["Keep your appointment letter, contract, salary slips and termination letter.", "Note the date of termination and any reasons given.", "Collect proof of unpaid dues: bank statements, messages, HR emails.", "Get advice quickly on the forum and the deadline."],
  [("Can I be fired without notice?", "It depends on your contract and the law that applies to you. Many workers are entitled to notice or pay in lieu, and to a fair procedure."),
   ("Where do I file a labour case?", "Usually before the Labour Court, or the NIRC for trans-provincial establishments. Some employees must use the civil courts."),
   ("Can I claim unpaid salary after leaving?", "Yes. Unpaid wages and dues can be claimed, but within time limits.")]),
]

CAT_ORDER = ["Criminal", "Family", "Property and inheritance", "Contracts and money", "Business and banking", "Tax, service and government", "Workplace"]
HOME_PICKS = ["bail-in-islamabad", "protective-bail-from-abroad-pakistan", "false-fir-registered-against-me-pakistan", "khula-procedure-pakistan", "child-custody-pakistan",
              "illegal-possession-of-property-pakistan", "inheritance-share-denied-pakistan", "womens-property-rights-complaint-islamabad", "cheque-bounce-case-pakistan",
              "specific-performance-of-contract-pakistan", "workplace-harassment-complaint-pakistan", "federal-tax-ombudsman-complaint"]

def short_title(t):
    return t.split(":")[0].split("?")[0]

def problem_chips():
    by = {p[0]: p for p in PROBLEMS}
    return '<ul class="chips">' + "".join(f'<li><a href="{s}.html">{short_title(by[s][2])}</a></li>' for s in HOME_PICKS if s in by) + '<li><a href="legal-help.html"><b>All legal problems &rarr;</b></a></li></ul>'

def build_problems():
    slugs = []
    for s, cat, t, lead, paras, steps, faqs in PROBLEMS:
        slugs.append(s + ".html")
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
        others = "".join(f'<li><a href="{o[0]}.html">{short_title(o[2])}</a></li>' for o in PROBLEMS if o[0] != s and o[1] == cat)
        if not others:
            others = "".join(f'<li><a href="{o[0]}.html">{o[2].split(":")[0]}</a></li>' for o in PROBLEMS if o[0] != s)[:2000]
        body = phead(t, lead, f'<a href="legal-help.html">Legal help</a> / {cat}') + f"""
<section class="band">
 <div class="wrap split" style="grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr)">
  <div class="prose">
   {"".join(paras)}
   <h2>What to do now</h2>
   <ul>{"".join(f"<li>{x}</li>" for x in steps)}</ul>
   <h2>Common questions</h2>
   {"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)}
   <p class="note">General information about the law in Pakistan, not legal advice. Every case turns on its own facts: <a href="contact.html">contact us</a> for advice on yours.</p>
   <div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn dark" href="contact.html">Book a consultation</a></div>
  </div>
  <aside class="card"><h3>Related problems</h3><ul>{others}</ul>
   <p><a href="legal-help.html">All legal problems &rarr;</a></p>
   <h3 style="margin-top:1.2em">Talk to a lawyer</h3><p>{ADDRESS}</p><p><a href="tel:{PHONE_INTL}">{PHONE_DISPLAY}</a> (call or WhatsApp)<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></aside>
 </div>
</section>
"""
        page(s + ".html", t, lead, body, f'<script type="application/ld+json">{json.dumps(ld)}</script>\n', active="legal-help.html")

    cats = [c for c in CAT_ORDER if any(p[1] == c for p in PROBLEMS)] + [c for c in dict.fromkeys(p[1] for p in PROBLEMS) if c not in CAT_ORDER]
    groups = "".join(
        f'<div class="card pgroup"><h3>{c}</h3><ul>' + "".join(f'<li><a href="{p[0]}.html">{p[2]}</a></li>' for p in PROBLEMS if p[1] == c) + "</ul></div>"
        for c in cats)
    search = ('<p><label for="psearch" style="font-weight:600">Search your problem</label><br>'
              '<input id="psearch" type="search" placeholder="e.g. bail, khula, qabza, cheque, tax, harassment" '
              'style="width:100%;max-width:560px;padding:12px 14px;margin-top:8px;border:1px solid #c9c4b8;border-radius:6px;font:inherit"></p>'
              '<p id="pnone" class="note" hidden>No guide matches that yet. <a href="contact.html">Tell us about your problem</a> and we will advise you.</p>')
    script = ("<script>(function(){var i=document.getElementById('psearch');if(!i)return;i.addEventListener('input',function(){"
              "var q=i.value.toLowerCase().trim(),any=false;document.querySelectorAll('.pgroup').forEach(function(g){var n=0;"
              "g.querySelectorAll('li').forEach(function(li){var m=!q||li.textContent.toLowerCase().indexOf(q)>-1;li.hidden=!m;if(m)n++;});"
              "g.hidden=n===0;if(n)any=true;});document.getElementById('pnone').hidden=any;});})();</script>")
    body = phead("Legal problems we help with", "Find your problem below for a plain-language guide to the law in Pakistan, then talk to us about your own case.", "Legal help") + f"""
<section class="band">
 <div class="wrap">
  {search}
  <p class="callout"><b>Roman Urdu mein parhna chahte hain?</b> Khula ka tareeqa, zamanat, qabza, wirasat aur doosre aam sawalat ke jawab: <a href="aksar-pooche-jane-wale-sawal.html">Aksar pooche jane wale sawal &rarr;</a></p>
  <div class="grid">{groups}</div>
  {cms_qa()}
  <p class="note">Don't see your problem? We handle civil, criminal, family, property, corporate, banking, tax, service and constitutional matters across Pakistan. <a href="contact.html">Tell us briefly what it is about</a>.</p>
 </div>
</section>
{script}
"""
    page("legal-help.html", "Legal problems we help with in Islamabad", "Plain-language guides to legal problems in Pakistan: bail and protective bail, false FIR, khula, custody, qabza, inheritance, women's property rights, contracts, tax ombudsman, harassment and more.", body, active="legal-help.html")
    return ["legal-help.html"] + slugs
