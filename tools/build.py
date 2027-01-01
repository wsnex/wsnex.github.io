"""WSNex website ke saare pages yahan se bante hain:  python tools/build.py
Text, qeemat ya link badalna ho to sirf ye file badlein, HTML files nahi.
Site par email dikhana ho to WSNEX_EMAIL environment variable set kar ke chalayein."""
import json, os, datetime, html
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HERE = os.path.join(ROOT, "tools")
BASE = "https://wsnex.github.io/"
TODAY = datetime.date.today().isoformat()
V = "5"
WA = "923396258977"
MAIL = os.environ.get("WSNEX_EMAIL", "")
GVERIFY = "Z3AernG3mW_vq_OWJDS1UiOg6JPGv66r0JUou9-gtpY"
TABLES = json.load(open(os.path.join(HERE, "tables.json"), encoding="utf-8"))
mock = lambda k: open(os.path.join(HERE, "mocks", k + ".html"), encoding="utf-8").read()
esc = lambda s: html.escape(s, quote=True)
wa = lambda m: f"https://wa.me/{WA}?text=" + quote("Assalam-o-Alaikum WSNex, " + m)

WICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8.300 18.900L4 20Z"/><path d="M9 9.500c.3 3 2.500 5.200 5.500 5.500"/></svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#18212B"/><path d="M7 10l3.600 12L14 13l2 6 2-6 3.400 9L25 10" fill="none" stroke="#fff" stroke-width="2.600" stroke-linejoin="round" stroke-linecap="round"/><circle cx="25" cy="10" r="2.200" fill="#2FBF8F"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'


def btn(t, href, kind="solid", icon=False):
    ext = ' target="_blank" rel="noopener"' if href.startswith("https://wa.me") else ""
    return f'<a class="btn btn-{kind}" href="{esc(href)}"{ext}>{WICON if icon else ""}{t}</a>'


def fig(k, label):
    return f'<div class="figbox" data-fig="{k}" data-label="{label}"></div>'


def ax(k):
    return f'<div class="ax">{TABLES[k]}</div>'


# ---------------------------------------------------------------- products
P = [
 dict(slug="fooddesk-pro", name="FoodDesk Pro", group=0, state="Available now", plat="Windows, Android",
  line="Restaurant billing, kitchen tickets, stock and branches. Works offline.",
  title="FoodDesk Pro: Restaurant POS Software in Pakistan | WSNex",
  desc="Restaurant POS software for Pakistan that works offline: billing, kitchen tickets, rider copy, stock, recipes and branches. Rs 20,000 once, 7 days free.",
  h1="Restaurant POS that works offline",
  lead="FoodDesk Pro takes the order, prints the bill and the kitchen ticket, and hands the rider his copy. When the internet drops, nothing stops.",
  cta=[("Try it free for 7 days", "https://fooddeskpro.github.io/download.html", "solid", False), ("Ask for a demo", wa("I want a demo of FoodDesk Pro."), "line", True)],
  facts=[("Price", "Rs 20,000 once for one shop. No monthly rent."), ("Runs on", "Windows 10 and 11, staff phones on your Wi-Fi"), ("Made for", "Restaurants, fast food, cafés, pizza and BBQ, bakeries, dhabas and cloud kitchens")],
  feats=[("Fast billing", "Dine-in, takeaway and delivery, with item or bill discounts."), ("Kitchen tickets", "The bill and the kitchen ticket print together. The kitchen marks it ready."),
         ("Rider copy", "A separate slip for every home delivery."), ("Stock and recipes", "Each sale takes its ingredients out of stock. Purchases put them back."),
         ("Cash counter", "Cash, online and credit kept apart, for up to 10 counter PCs."), ("Day close", "Sales, expenses and stock in one report at night."),
         ("Branches", "A branch in another city works offline and syncs when internet is back."), ("Your printer, your logo", "80 mm and 58 mm thermal printers, with your logo on the bill.")],
  extra=("Which edition do you need?", ax("fooddesk")),
  about='<p>A restaurant counter gets busy for two hours and then has to close its books. FoodDesk Pro is built around those two jobs: take orders quickly, and have the day’s account ready at night.</p><p>Your data stays on your own PC, with an encrypted backup every day. Read more in Roman Urdu on <a href="https://fooddeskpro.github.io/">fooddeskpro.github.io</a>.</p>',
  faq=[("Does FoodDesk Pro work without internet?", "Yes. The whole shop runs offline. Internet is only needed for updates and for branches in other places."),
       ("How much does it cost?", "Rs 20,000 once for the offline edition, for one shop. The first 7 days are free."),
       ("Can I run more than one branch?", "Yes. The branches edition connects shops in different cities to one main PC, and each branch keeps working offline."),
       ("Can waiters take orders on their phones?", "Yes, on the same Wi-Fi as the main PC.")],
  app="BusinessApplication", price="20000", mock="fooddesk"),

 dict(slug="school-management", name="School Desk Pro", group=0, state="Coming soon", plat="Windows, Web, Android",
  line="Fees, attendance, exams, result cards and staff salaries.",
  title="School Management Software in Pakistan: School Desk Pro | WSNex",
  desc="School and academy management software for Pakistan: fees, attendance, exams, result cards, salaries and timetable. Works offline, in Urdu and English.",
  h1="School and academy management software",
  lead="School Desk Pro keeps fees, attendance, exams and staff in one place, the way Pakistani schools already work. It runs offline on the school PC.",
  cta=[("Tell me when it is ready", wa("please tell me when School Desk Pro is ready."), "solid", True), ("Contact form", "/#contact", "line", False)],
  facts=[("Status", "Coming soon"), ("Runs on", "Windows, web and Android"), ("Made for", "Private schools, academies, coaching centres and school chains")],
  feats=[("Admissions and families", "Student IDs from your school initials. Family IDs link brothers and sisters."), ("Fees", "Class fees editable per student, discounts, paper fund, part payments and receipts on WhatsApp."),
         ("Attendance", "Teachers mark on Android. Attendance machines and card scans work too."), ("Exams and result cards", "Two or three terms, behaviour marks beside subjects, your own pass rule."),
         ("Staff and salary", "Monthly or per period, late deductions, advances and salary slips."), ("Timetable", "The period chart is built for you, with teacher clashes shown in red."),
         ("School or academy", "Run as a school, an academy or both, with separate fees."), ("Urdu and English", "Every screen and printout in either language.")],
  about='<p>School Desk Pro comes from the team behind FoodDesk Pro, with the same idea: the office should be able to work when the internet is down.</p><p>Fee reminders to parents can go out through <a href="/whatsapp-bulk-sender">WSNex Sender</a>.</p>',
  faq=[("Does School Desk Pro work without internet?", "Yes. The offline edition runs on the school PC and needs no internet."), ("Can it handle a school and an academy together?", "Yes. Choose school, academy or both at setup, with separate fees for each."),
       ("Can parents get fee receipts on WhatsApp?", "Yes. Receipts can be printed or sent to parents on WhatsApp.")],
  app="BusinessApplication", mock="school"),

 dict(slug="whatsapp-bulk-sender", name="WSNex Sender", group=0, state="Coming soon", plat="Windows",
  line="Fee reminders and offers to your own customers, in English or Urdu.",
  title="WhatsApp Bulk Sender Software in Pakistan | WSNex Sender",
  desc="Send fee reminders, offers and order updates to your own customers on WhatsApp and email, in Urdu or English. Prepaid credit, refunds on failed messages.",
  h1="Message all your customers at once",
  lead="WSNex Sender sends fee reminders, offers and order updates on WhatsApp or email in one go. You see who received it and what it cost.",
  cta=[("Tell me when it is ready", wa("please tell me when WSNex Sender is ready."), "solid", True), ("Contact form", "/#contact", "line", False)],
  facts=[("Status", "Coming soon"), ("Runs on", "Windows"), ("Made for", "Schools, online stores, clinics, restaurants and any business messaging its own customers")],
  feats=[("Two ways to send", "The official WhatsApp Business API, or automation from your own number."), ("Email too", "Send the same message by email."),
         ("Prepaid credit", "See how many messages are left and top up when you need to."), ("Urdu and English", "Write in the language your customers read."),
         ("Refunds", "Failed WhatsApp messages come back to your credit."), ("Template check", "Warns you about a sender name or wording that WhatsApp may reject.")],
  about="<p>It is for reaching people who already know your business: parents of your students, customers who ordered from you. Please do not use it to message strangers, because that gets numbers blocked.</p>",
  faq=[("Does it support Urdu messages?", "Yes. Messages can be in English or Urdu."), ("What happens if a message fails?", "Failed WhatsApp messages are refunded to your credit."), ("Can I send emails as well?", "Yes, alongside WhatsApp.")],
  app="BusinessApplication", mock="sender"),

 dict(slug="nexops", name="NexOps", group=1, state="Available now", plat="Windows, Android",
  line="ONTs, cable and splitters: what came in, who took what, what is low.",
  title="NexOps: FTTH Stock Management Software for ISPs | WSNex",
  desc="FTTH stock management for ISPs and cable operators: ONT serials, cable by the metre, connections, complaints and team reports. Rs 3,000 once, 7 days free.",
  h1="FTTH stock management for ISPs",
  lead="NexOps records every ONT, splitter and metre of cable: what came in, which technician took it and which customer has it now.",
  cta=[("Try it free for 7 days", "https://nexopsapp.github.io/", "solid", False), ("Ask on WhatsApp", wa("I want to know about NexOps."), "line", True)],
  facts=[("Price", "Rs 3,000 once for a single user, Rs 12,000 once for an office team"), ("Runs on", "Windows and Android, without internet"), ("Made for", "Internet providers, cable operators and FTTH contractors with field teams")],
  feats=[("Serial and MAC tracking", "Scan an ONT and see its full history."), ("Cable by the metre", "Loops and drop cable are counted down as they are used."),
         ("Connection form", "Customer, package, area, DC and FAT, GPS and power reading."), ("Complaints", "What was fitted, what was taken out, and faulty devices."),
         ("Issue and transfer", "Stock moves between people only when the other side accepts it."), ("Low stock", "A warning before a job gets stuck."),
         ("Work report", "How many connections and complaints each person did."), ("Backup and export", "Weekly backup, with PDF and Excel reports.")],
  extra=("Single user or office?", ax("nexops")),
  about='<p>NexOps was built for real FTTH work, where stock leaves the store every day with different technicians. Staff phones join the office over Wi-Fi, so it needs no monthly fee.</p><p>Downloads are on <a href="https://nexopsapp.github.io/">nexopsapp.github.io</a>. For billing and OLT work see <a href="/isp-olt-management">ISP and OLT management</a>.</p>',
  faq=[("Does NexOps need internet?", "No. Phones and the office PC connect over Wi-Fi or a hotspot."), ("Can I bring my old data?", "Yes. Old data can be imported, with opening stock and its date."),
       ("Does it handle billing?", "No. NexOps is only for stock and field work.")],
  app="BusinessApplication", price="3000", mock="nexops"),

 dict(slug="isp-olt-management", name="ISP and OLT management", group=1, state="", plat="Web, Android",
  line="Switch customers on and off by bill, and keep fiber records.",
  title="ISP Billing and OLT Management Software in Pakistan | WSNex",
  desc="Tools for internet providers in Pakistan: see connected customers, switch internet off for unpaid bills, keep fiber records and FTTH stock.",
  h1="ISP billing and OLT management",
  lead="We configure OLTs and run fiber ourselves, so these tools solve daily problems: unpaid bills, missing stock and fiber nobody wrote down.",
  cta=[("Discuss your network", wa("I want to discuss ISP and OLT management."), "solid", True), ("OLT configuration", "/olt-configuration", "line", False)],
  facts=[("Runs on", "Web and Android"), ("Made for", "Internet service providers, cable operators and FTTH contractors")],
  feats=[("Billing control", "Internet goes off when a bill is unpaid and back on when it is paid."), ("Connected devices", "See every customer device on your network."),
         ("Fiber records", "Feeder cables, DCs, PONs, splitters, FATs and joints, written down."), ("FTTH stock", 'Cable, splitters and ONTs across your team, with <a href="/nexops">NexOps</a>.'),
         ("OLT setup", 'GPON and EPON OLTs <a href="/olt-configuration">configured by us</a>.'), ("Phone or PC", "Manage it from your computer or your phone.")],
  about='<p>WSNex comes from hands-on network work in Gujranwala. NexNet Manager handles customer billing control, <a href="/nexops">NexOps</a> handles FTTH stock, and a fiber documentation app keeps the network records.</p>',
  faq=[("Can the software cut internet for unpaid bills?", "Yes. A customer can be switched off when unpaid and back on when paid."), ("Do you configure OLTs?", "Yes, GPON and EPON. See the OLT configuration page."), ("Does it work on mobile?", "Yes, on PC and Android.")],
  app="BusinessApplication", mock="isp"),

 dict(slug="olt-configuration", name="OLT configuration", group=1, state="Service", plat="From Gujranwala",
  line="GPON and EPON OLTs set up for you, from VLANs to customer ONTs.",
  title="OLT Configuration Service in Pakistan: GPON and EPON | WSNex",
  desc="GPON and EPON OLT configuration for internet providers in Pakistan: uplink, VLANs, line and service profiles, ONT registration and fault finding.",
  h1="OLT configuration for GPON and EPON",
  lead="A new OLT, a new area on an old one, or ONTs that will not come online. We set it up from our office in Gujranwala.",
  cta=[("Send your OLT model", wa("I need OLT configuration. My OLT model is: "), "solid", True), ("Call 0339 6258977", "tel:+923396258977", "line", False)],
  facts=[("Works with", "GPON and EPON OLTs"), ("How", "From our office, once the OLT is reachable"), ("Made for", "Internet providers, cable operators and FTTH contractors")],
  feats=[("Uplink and VLANs", "The OLT joined to your router or switch, with the right VLANs on it."), ("Profiles", "Speed, line and service profiles that match your packages."),
         ("ONT registration", "ONTs added by serial number and given internet service."), ("Fault finding", "ONTs that are offline, show LOS or have weak power.")],
  extra=("Keep these ready", '<ul class="ready"><li><b>OLT brand and model</b><span>A photo of the label is enough</span></li><li><b>A way to reach it</b><span>Management IP, or a PC beside the OLT</span></li><li><b>Your VLAN plan</b><span>Which VLAN carries internet, IPTV or voice, if you use them</span></li><li><b>Packages</b><span>The speeds you sell</span></li><li><b>Live customers</b><span>Tell us if the OLT is already in use, so its configuration is saved first</span></li></ul>'),
  about='<p>We do this work on live networks ourselves. For stock and customer billing, see <a href="/nexops">NexOps</a> and <a href="/isp-olt-management">ISP and OLT management</a>.</p>',
  faq=[("Do you need to visit?", "If the OLT can be reached over the network, or from a PC beside it, the work can be done from our office."), ("Which brands do you work on?", "Send the model on WhatsApp and we will tell you whether we can do it.")],
  service=True, figure=("patch", "A patch panel with cables plugged in")),

 dict(slug="nexgrab", name="NexGrab", group=2, state="Free", plat="Windows, Android",
  line="Video downloader and IDM-style download manager.",
  title="NexGrab: Free Video Downloader for Windows and Android | WSNex",
  desc="Free video downloader and download manager by WSNex for Windows, Android and Chrome. HD video, MP3, playlists, pause and resume, speed limit.",
  h1="Free video downloader and download manager",
  lead="NexGrab saves videos up to 1080p or as MP3, and catches downloads from Chrome and Edge on your PC.",
  cta=[("Download NexGrab", "https://nexgrabapk.github.io/downloads.html", "solid", False), ("See the NexGrab site", "https://nexgrabapk.github.io/", "line", False)],
  facts=[("Price", "Free"), ("Runs on", "Windows 10 and 11, Android 7 and newer, Chrome and Edge"), ("Made for", "Anyone saving videos they are allowed to download")],
  feats=[("Video and MP3", "Up to 1080p, or the sound alone."), ("Playlists and lists", "A whole playlist, or many links from Excel."), ("Pause and resume", "A broken download carries on where it stopped."),
         ("Speed limit", "Hold one file back so the internet stays free for others."), ("Browser button", "A download button on videos in Chrome and Edge."), ("Built-in player", "Play videos and music inside the Android app.")],
  about='<p>NexGrab has its own site with guides, file checksums and a changelog: <a href="https://nexgrabapk.github.io/">nexgrabapk.github.io</a>.</p><p>Please download only content you own or have permission to download.</p>',
  faq=[("Is NexGrab free?", "Yes, on Windows, Android and as a browser extension."), ("Can it save audio only?", "Yes, as MP3."), ("Is there an iPhone app?", "No. NexGrab is for Windows and Android.")],
  app="MultimediaApplication", price="0", mock="nexgrab"),

 dict(slug="custom-pos", name="Custom software", group=None, state="", plat="Windows, Web, Android", line="",
  title="Custom POS Software Development in Pakistan | WSNex",
  desc="Custom POS and business software made in Gujranwala: pharmacy, grocery mart, garments, repair shop, clinic, wholesale and inventory. Offline, in Urdu or English.",
  h1="POS and business software made for you",
  lead="If a ready-made app does not fit, we build one around your items, your bills, your reports and your logo.",
  cta=[("Discuss your software", wa("I want custom software for my business."), "solid", True), ("Call 0339 6258977", "tel:+923396258977", "line", False)],
  facts=[("Runs on", "Windows, web or Android, offline where you need it"), ("Languages", "Urdu or English screens and printouts"), ("Made for", "Shops and businesses in Gujranwala, Punjab and across Pakistan")],
  feats=[("Pharmacy", "Batches, expiry alerts and stock."), ("Grocery and mart", "Barcode billing and inventory."), ("Garments", "Sizes, colours and branches."), ("Mobile and repair shop", "Job cards, repair status and pickup messages."),
         ("Clinic and lab", "Patients, tokens and reports."), ("Wholesale", "Ledgers, orders and dues."), ("Inventory", "Stock across more than one store."), ("Something else", "Tell us what you need.")],
  about="<p>We start with how your business runs day to day, then show you the screens. Nothing is built until you approve them. After that we install the software, train your staff and stay on WhatsApp.</p>",
  faq=[("Will the software work offline?", "Yes, we can build it to work offline and sync when internet is available."), ("Is it in Urdu?", "Screens and printouts can be in Urdu or English."), ("How do we start?", "Message 0339 6258977 on WhatsApp and tell us how your business works.")],
  service=True, mock="custom"),
]
GROUPS = [("For shops, restaurants and schools", "The counter and the office."), ("For internet providers", "From our own OLT and fiber work."), ("For everyone", "Free to use.")]
BY = {p["slug"]: p for p in P}


# ---------------------------------------------------------------- layout
def head(title, desc, path, ld, extra=""):
    url = BASE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0b4636">
<meta name="google-site-verification" content="{GVERIFY}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="WSNex"><meta property="og:type" content="website">
<meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{BASE}og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={V}">{extra}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="/">{LOGO}WSNex</a>
<nav class="nav" id="nav" aria-label="Main"><a href="/#products">Products</a><a href="/custom-pos">Custom software</a><a href="/olt-configuration">OLT service</a><a href="/#contact">Contact</a></nav>
<button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
</div></header>
<main id="main">
"""


def foot():
    cols = [("Business software", ["fooddesk-pro", "school-management", "whatsapp-bulk-sender", "custom-pos"]), ("For ISPs", ["nexops", "isp-olt-management", "olt-configuration"]), ("Free app", ["nexgrab"])]
    c = "".join(f'<div><h2>{t}</h2><ul>' + "".join(f'<li><a href="/{s}">{BY[s]["name"]}</a></li>' for s in ss) + "</ul></div>" for t, ss in cols)
    return f"""</main>
<footer class="foot"><div class="wrap">
<div><a class="brand" href="/">{LOGO}WSNex</a><p>Software house in Gujranwala. Desktop, web and Android software for businesses in Pakistan.</p><p><a href="https://wa.me/{WA}">WhatsApp 0339 6258977</a></p></div>{c}
<p class="legal">© {TODAY[:4]} WSNex, Gujranwala, Punjab, Pakistan</p>
</div></footer>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
"""


def feats(items):
    k = 4 if len(items) % 4 == 0 else 3
    return f'<ul class="feat f{k}">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ul>"


def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{esc(q)}{CHEV}</summary><p>{esc(a)}</p></details>" for q, a in items) + "</div>"


def prod(p):
    st = f'<i class="state{" soon" if p["state"] == "Coming soon" else ""}">{p["state"]}</i>'
    return f'<li><a href="/{p["slug"]}"><b>{p["name"]}</b>{st}<span>{p["line"]}</span><em>{p["plat"]}</em></a></li>'


def page(p):
    url = BASE + p["slug"]
    ld = [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "WSNex", "item": BASE}, {"@type": "ListItem", "position": 2, "name": p["name"], "item": url}]},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]
    if p.get("service"):
        ld.insert(0, {"@type": "Service", "name": p["name"], "description": p["desc"], "url": url, "areaServed": "PK", "provider": {"@id": BASE + "#org"}})
    else:
        a = {"@type": "SoftwareApplication", "name": p["name"], "applicationCategory": p["app"], "operatingSystem": p["plat"], "description": p["desc"], "url": url, "publisher": {"@id": BASE + "#org"}}
        if "price" in p:
            a["offers"] = {"@type": "Offer", "price": p["price"], "priceCurrency": "PKR"}
        ld.insert(0, a)
    vis = mock(p["mock"]) if p.get("mock") else fig(*p["figure"])
    what = {"custom-pos": "What we build", "olt-configuration": "What we set up", "isp-olt-management": "What you get"}.get(p["slug"], f'What {p["name"]} does')
    body = f"""<section class="hero p-hero"><div class="wrap">
<div><p class="crumbs"><a href="/">WSNex</a> / {p["name"]}</p><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p><div class="acts">{"".join(btn(*c) for c in p["cta"])}</div></div>
<div class="show">{vis}</div></div></section>
<section class="sec facts"><div class="wrap"><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])}</dl></div></section>
<section class="sec"><div class="wrap"><h2>{what}</h2>{feats(p["feats"])}</div></section>
"""
    if p.get("extra"):
        body += f'<section class="sec"><div class="wrap"><h2>{p["extra"][0]}</h2>{p["extra"][1]}</div></section>\n'
    body += f"""<section class="sec"><div class="wrap split"><div><h2>Questions</h2><div class="prose">{p["about"]}</div></div>{faq(p["faq"])}</div></section>
<section class="end"><div class="wrap"><div><h2>Talk to the people who build it</h2><p>On WhatsApp or by phone, from Gujranwala.</p></div>{btn("WhatsApp 0339 6258977", wa("I am interested in " + p["name"] + "."), "solid", True)}</div></section>
<section class="sec more"><div class="wrap"><h2>More from WSNex</h2><ul>{"".join(f'<li><a href="/{q["slug"]}">{q["name"]}</a></li>' for q in P if q is not p)}</ul></div></section>
"""
    return head(p["title"], p["desc"], p["slug"], ld, f'\n<link rel="stylesheet" href="/assets/astryx.css?v={V}">' if 'class="ax"' in body else "") + body + foot()


def home():
    desc = "WSNex is a software house in Gujranwala building desktop, web and Android software for Pakistan: restaurant POS, school management, ISP stock and custom POS."
    org = {"@type": ["Organization", "ProfessionalService"], "@id": BASE + "#org", "name": "WSNex", "url": BASE, "logo": BASE + "apple-touch-icon.png", "image": BASE + "og-image.jpg", "telephone": "+92-339-6258977",
           "address": {"@type": "PostalAddress", "addressLocality": "Gujranwala", "addressRegion": "Punjab", "addressCountry": "PK"}, "areaServed": "PK", "description": desc, "sameAs": ["https://github.com/wsnex"]}
    ld = [org, {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "WSNex", "publisher": {"@id": BASE + "#org"}},
          {"@type": "ItemList", "name": "WSNex products", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + p["slug"], "name": p["name"]} for i, p in enumerate(P)]}]
    tabs = [("fooddesk-pro", "fooddesk"), ("school-management", "school"), ("nexops", "nexops"), ("whatsapp-bulk-sender", "sender")]
    panels = "".join(f'<div class="panel" role="tabpanel" id="p-{s}" aria-labelledby="t-{s}"{"" if i == 0 else " hidden"}>{mock(m)}</div>' for i, (s, m) in enumerate(tabs))
    tb = "".join(f'<button type="button" role="tab" id="t-{s}" aria-controls="p-{s}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{BY[s]["name"]}</button>' for i, (s, m) in enumerate(tabs))
    groups = "".join(f'<div class="group"><div><h3>{t}</h3><p>{d}</p></div><ul>{"".join(prod(p) for p in P if p["group"] == i)}</ul></div>' for i, (t, d) in enumerate(GROUPS))
    opts = "".join(f"<option>{p['name']}</option>" for p in P) + "<option>Something else</option>"
    mail_row = f'<li><span>Email</span><a href="mailto:{esc(MAIL)}">{esc(MAIL)}</a></li>' if MAIL else ""
    mail_btn = '<button type="button" class="btn btn-quiet" id="sendMail">Send by email</button>' if MAIL else ""
    body = f"""<section class="hero home"><div class="wrap">
<h1>Tell us how you work.<br>We build the app.</h1>
<div><p class="lead">WSNex is a software house in Gujranwala. Billing, fees, stock or something only your shop needs: we make it, install it on your PC and train your staff.</p>
<div class="acts">{btn("Discuss your app", wa("I want an app for my business."), "solid", True)}{btn("Call 0339 6258977", "tel:+923396258977", "line")}</div></div>
<div class="show"><div class="tabs" role="tablist" aria-label="Apps we have built">{tb}</div>{panels}</div>
</div></section>
<section class="sec"><div class="wrap"><ol class="flow"><li><h2>You explain</h2><p>How you work, on WhatsApp or at your shop.</p></li><li><h2>You see the screens</h2><p>Nothing is built until you approve them.</p></li><li><h2>We install it</h2><p>And train your staff, then stay on WhatsApp.</p></li></ol></div></section>
<section class="sec" id="products"><div class="wrap"><h2>Apps we have built</h2>{groups}</div></section>
<section class="sec" id="custom"><div class="wrap split mid"><div><h2>Your own app, made around your shop</h2><p class="muted">Pharmacy, grocery mart, garments, mobile and repair shop, clinic, wholesale or inventory. Your items, your bills, your reports and your logo on the receipt.</p>
<ul class="checks"><li>Works without internet, and your data stays on your PC</li><li>Urdu or English screens and printouts</li><li>A licence locked to your PC</li><li>Installation, staff training and WhatsApp support</li></ul>{btn("See what we build", "/custom-pos", "quiet")}</div>{fig("exploded", "An app window opened into its layers")}</div></section>
<section class="sec" id="contact"><div class="wrap split"><div><h2>Start your app</h2><p class="muted">Write what you need. The message opens ready to send.</p>
<ul class="reach"><li><span>WhatsApp</span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">0339 6258977</a></li><li><span>Call</span><a href="tel:+923396258977">+92 339 6258977</a></li>{mail_row}<li><span>Based in</span>Gujranwala, Punjab</li></ul></div>
<form id="cform" data-mail="{esc(MAIL)}" novalidate>
<div class="row"><div class="field"><label for="fname">Your name</label><input id="fname" autocomplete="name" required></div><div class="field"><label for="fbiz">Business name</label><input id="fbiz" autocomplete="organization"></div></div>
<div class="row"><div class="field"><label for="fphone">Phone or WhatsApp</label><input id="fphone" type="tel" autocomplete="tel" placeholder="03xx xxxxxxx"></div><div class="field"><label for="fproj">Interested in</label><select id="fproj" required><option value="">Choose one</option>{opts}</select></div></div>
<div class="field"><label for="fmsg">What do you need?</label><textarea id="fmsg" required placeholder="For example: billing for 2 counters and home delivery"></textarea></div>
<div class="acts"><button type="button" class="btn btn-solid" id="sendWa">{WICON}Send on WhatsApp</button>{mail_btn}</div>
<p class="form-err" id="ferr" role="alert"></p></form></div></section>
"""
    return head("WSNex: Software House in Gujranwala, POS and Business Apps", desc, "", ld) + body + foot()


def write(f, s):
    with open(os.path.join(ROOT, f), "w", encoding="utf-8") as fh:
        fh.write(s)


write("index.html", home())
for p in P:
    write(p["slug"] + ".html", page(p))
# Website se hataye gaye products: purane links home par
for s in ("linkora", "nexmirror"):
    write(s + ".html", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>WSNex</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/#products"></head><body><a href="/#products">WSNex</a></body></html>')
nf = head("Page not found | WSNex", "This page does not exist.", "404", []).replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
write("404.html", nf + f'<section class="hero p-hero"><div class="wrap"><div><h1>This page does not exist</h1><p class="lead">The link may be old. Our products are on the home page.</p><div class="acts">{btn("Go to the home page", "/")}</div></div></div></section>' + foot())
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{s}</loc><lastmod>{TODAY}</lastmod></url>\n" for s in [""] + [p["slug"] for p in P]) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {BASE}sitemap.xml\n")
print("pages:", len(P) + 1, "| email:", "on" if MAIL else "off")
