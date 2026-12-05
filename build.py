#!/usr/bin/env python3
"""Harbour & Peak — static site generator. Edit content here, then run: python3 build.py"""
import json, html, datetime, pathlib
from art import KUNANYI_ART

SITE = "https://nymul-seam.github.io/harbour-and-peak/"
NAME = "Harbour & Peak"
TAG = "Private day journeys · Hobart"
PHONE_D, PHONE_T = "1300 975 707", "1300975707"          # set real numbers here before launch
SMS_D, SMS_T = "0491 570 156", "+61491570156"
EMAIL = "reservations@harbourandpeak.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=Brooke+Street+Pier+Hobart"
OUT = pathlib.Path(__file__).parent
e = html.escape
TODAY = datetime.date.today()

CSP = ("default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'none'; form-action 'none'; "
       "base-uri 'self'; object-src 'none'; upgrade-insecure-requests")

ICONS = """<svg width="0" height="0" class="sr" aria-hidden="true"><defs>
<symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.6 3.5h2.8l1.4 4.2-2 1.4a12 12 0 0 0 6.1 6.1l1.4-2 4.2 1.4v2.8c0 1-.8 1.8-1.8 1.8A16.9 16.9 0 0 1 4.8 5.3c0-1 .8-1.8 1.8-1.8Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M4 5.5h16v10H9l-5 4v-14Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="m4 7 8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M16 8V4H4v12h4" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<symbol id="i-music" viewBox="0 0 24 24"><path d="M9 18V6l11-2v12" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><circle cx="6.5" cy="18" r="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="17.5" cy="16" r="2.5" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 8h16M4 16h16" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M4 12h16m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-pause" viewBox="0 0 24 24"><path d="M8.5 6v12M15.5 6v12" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
<symbol id="i-replay" viewBox="0 0 24 24"><path d="M5 12a7 7 0 1 0 2.1-5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><path d="M4.5 4v4h4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-coin" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M14.5 9.2c-.6-.8-1.6-1.2-2.6-1.2-1.4 0-2.5.8-2.5 1.9 0 2.7 5.4 1.4 5.4 4.2 0 1.1-1.2 1.9-2.7 1.9-1.1 0-2.1-.5-2.7-1.3M12 6.5v11" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></symbol>
</defs></svg>"""
def ic(n): return f'<svg aria-hidden="true"><use href="#i-{n}"/></svg>'

# ---------------------------------------------------------------- content
STOPS = [
 dict(key="kunanyi", n="one", when="7:45 am", title="kunanyi / Mount Wellington", short="kunanyi", at="318,318", zoom=170, lab=(16, 32, "start"), pos="pos-peak", artfig=True,
  img="battery-point-kunanyi.webp", alt="Snow-dusted kunanyi / Mount Wellington rising above Hobart's sandstone cottages", plate_meta=[("50 min","at the summit"),("Morning","above the clouds")],
  open="We begin where Hobart's weather is made. At 1,271 metres, the summit of kunanyi looks down on the whole city, often from above a quiet sea of morning cloud.",
  facts=[("1,271 m","Summit height"),("~180 million yrs","Age of the dolerite"),("50 min","Time at the top")],
  story="kunanyi is the palawa name for the mountain that has watched over this place for as long as people have lived here, and today it carries both names. Its famous cliffs, the Organ Pipes, are dolerite: molten rock that cooled into giant columns around 180 million years ago.",
  special="Within half an hour of the city the road climbs from fern gullies to an alpine plateau of lichen and boulders. From the summit you can trace the River Derwent to Storm Bay and, on a clear morning, see Bruny Island, where we're heading next.",
  do=[("The summit boardwalk","An easy loop with your guide, naming every bay and ridge below."),("The Pinnacle lookout","Trace the whole of today's journey from one spot."),("Coffee above the clouds","Served with leatherwood honey shortbread."),("The Organ Pipes","Seen from the road on the slow drive down.")],
  know="Bring a warm layer. The summit is often much colder and windier than the waterfront, even in summer.", taste=None),
 dict(key="bruny", n="two", when="10:15 am", title="The Neck, Bruny Island", short="The Neck", at="472,805", zoom=170, lab=(14, 5, "start"),
  img="bruny-island-neck.webp", alt="Timber steps descend a dune to the narrow Neck of Bruny Island, with ocean on one side and a calm bay on the other",
  plate_meta=[("75 min","on the island"),("Car ferry","20 minutes each way")],
  open="A ribbon of dunes holds two islands together, with surf on one side and still water on the other. Climb the steps and you see all of it at once.",
  facts=[("~280","Timber steps to the lookout"),("20 min","Ferry crossing"),("1792","D'Entrecasteaux charts the channel")],
  story="Bruny Island is lunawanna-alonnah, home of the Nuenonne people for tens of thousands of years. At the top of the lookout stands a memorial to Truganini (1812–1876), a Nuenonne woman born here whose life spanned the most painful years of Tasmania's colonial history. The island's English name honours the French explorer Bruni d'Entrecasteaux, who charted these waters in 1792.",
  special="Few places let you stand on an isthmus this narrow and see an ocean beach and a sheltered bay in a single glance. The dunes are a protected rookery for little penguins and short-tailed shearwaters, and the boardwalk keeps their burrows safe.",
  do=[("The Kettering car ferry","Twenty unhurried minutes across the D'Entrecasteaux Channel."),("Truganini Lookout","Climb at your own pace for the view of both coasts."),("The Nuenonne story","Told by your guide at the memorial."),("A taste of the island","Bruny oysters and two island cheeses (Signature and Private).")],
  know="Penguins come ashore at dusk from September to February. On our morning visit you'll see their burrows, so please stay on the boardwalk.", taste=None),
 dict(key="dock", n="three", when="12:45 pm", title="Constitution Dock", short="Constitution Dock", at="470,328", zoom=120, lab=(-12, 4, "end"),
  img="constitution-dock-boats.webp", alt="Red and blue fishing trawlers moored at Constitution Dock at dusk, with Hobart's hills behind",
  plate_meta=[("90 min","for lunch and the wharves"),("Lunch","Mako Seafood")],
  open="Back on the waterfront, the fishing fleet is in, the yachts are tied up, and lunch comes from a restaurant that floats.",
  facts=[("1804","Hobart Town founded on the cove"),("1945","First Sydney to Hobart race"),("90 min","Lunch and free time")],
  story="Sullivans Cove is where Hobart Town began in 1804, and its docks have been the city's working heart ever since. Each New Year, Constitution Dock becomes the finish line of the Sydney to Hobart Yacht Race, first sailed in 1945, and crews and crowds fill the wharf.",
  special="Few capital cities let you eat local seafood while the boats that bring it in rock gently beside your table. Red and blue trawlers, gulls, salt air and hot chips: this is Hobart at its most honest.",
  do=[("Lunch at Mako Seafood","A floating seafood restaurant moored right on the dock."),("Wander the wharves","Elizabeth Street Pier, the fishing fleet and the yacht moorings."),("Hear the cove's story","From whaling port to the finish line of a famous race.")],
  know="Lunch includes a soft drink. Tell us about dietary needs when you reserve and we'll arrange an alternative.",
  taste=("Lunch · Mako Seafood","The Tassie fish basket","Golden battered fish, crumbed calamari rings and tempura prawns on hand-cut chips, with house tartare and a wedge of lemon. Eaten on a floating deck with the fishing fleet beside you.",("mako-fish-basket.webp", "A wicker basket of golden battered fish, crumbed calamari rings, tempura prawns and chips with tartare and lemon", "cut", 1400, 1032)),
  extra=("mako-seafood.webp","The painted front of Mako Seafood, a floating seafood restaurant at Constitution Dock","Mako Seafood, moored at Constitution Dock")),
 dict(key="battery", n="four", when="2:30 pm", title="Battery Point", short="Battery Point", at="494,360", zoom=120, lab=(16, 18, "start"), pos="pos-street",
  img="battery-point-kunanyi.webp", alt="Sandstone cottages on a Battery Point street with snow-dusted kunanyi / Mount Wellington behind",
  plate_meta=[("90 min","on foot, gently"),("Afternoon tea","in the village")],
  open="Up the old sandstone steps to a village that still feels like the 1800s, with the mountain you stood on this morning watching over its rooftops.",
  facts=[("48","Sandstone steps, cut by hand"),("1839","Kelly's Steps begun"),("1.5 km","A gentle heritage walk")],
  story="The suburb is named after the gun battery that once guarded the harbour from what is now Princes Park. In 1839 the whaling captain James Kelly cut a staircase into the cliff as his shortcut to the wharves, and Kelly's Steps are still the loveliest way up. At the top, Arthur Circus wraps a ring of Georgian cottages around a tiny village green.",
  special="This is one of Hobart's oldest neighbourhoods, and it looks the part: sandstone cottages, picket fences and old seafarers' pubs. Around Arthur Circus even the power lines are hidden underground, so the street looks much as it did.",
  do=[("Kelly's Steps","Climb the 1839 staircase cut into the cliff."),("Arthur Circus","Georgian cottages around a village green."),("St George's Church","Battery Point's landmark on the hill."),("Afternoon tea","Tea or coffee and something baked at a village café.")],
  know="The walk is hilly but slow. Your guide sets an easy pace, with plenty of pauses for photographs.", taste=None),
 dict(key="salamanca", n="five", when="4:30 pm", title="Salamanca Place", short="Salamanca Place", at="484,346", zoom=120, lab=(12, -8, "start"),
  img="salamanca-place-night.webp", alt="Salamanca Place at night: lit sandstone warehouses, a restaurant terrace and Parliament House glowing gold",
  plate_meta=[("Evening","galleries and dinner"),("8:30 pm","back at your hotel")],
  open="As the sandstone turns gold under the street lamps, the day ends where Hobart's trade once began.",
  facts=[("1812","The battle it's named after"),("6:00 pm","Dinner is served"),("8:30 pm","Back at your hotel")],
  story="Named after Wellington's victory at the Battle of Salamanca in 1812, this row of warehouses was built from sandstone quarried right behind it. They once stored whale oil, wool and grain for the port of Hobart Town. Today they hold galleries, bars and restaurants, and every Saturday the Salamanca Market fills the street.",
  special="It's a historic precinct that is still fully alive after dark. Parliament House sits at one end and the harbour at the other, and at night the whole street becomes Hobart's dining room.",
  do=[("Galleries and the Arts Centre","Free time among the warehouses' studios and shops."),("Dinner in sandstone","Three courses with matched Tasmanian wines (Signature and Private)."),("A twilight stroll","Back along the wharf to Brooke Street Pier, then home.")],
  know="Touring on a Saturday? Ask us to swap Battery Point and Salamanca so you can catch the market.",
  taste=("Dinner · Salamanca Place","Crisp-skinned Tasmanian salmon","Bruny Island oysters to begin, then Tasmanian salmon on spring vegetables and roasted cauliflower with a golden butter sauce, served in a sandstone warehouse that once stored whale oil.",("salamanca-salmon.webp", "Crisp-skinned Tasmanian salmon on spring vegetables and roasted cauliflower with a golden butter sauce", "cut wide", 497, 267))),
]

LEGS = [
 dict(d="M478 338 C455 336 420 318 392 322 C365 326 342 312 318 318", when="7:45 am", to=STOPS[0]["title"], label="A 25-minute drive up the summit road", blurb="1,271 metres above the harbour", stop=0, zoom=170),
 dict(d="M318 318 C340 360 380 400 410 440 C440 480 436 530 424 570 C414 600 400 625 392 642 L422 676 C440 700 462 740 470 790 L472 805", when="10:15 am", to=STOPS[1]["title"], label="South via Kingston, then the Kettering car ferry", blurb="Truganini Lookout and the Nuenonne story", stop=1, zoom=170),
 dict(d="M472 805 C462 740 440 700 422 676 L392 642 C405 615 425 585 440 540 C455 490 468 430 474 390 C476 365 472 345 470 328", when="12:45 pm", to=STOPS[2]["title"], label="Back across the channel to Sullivans Cove", blurb="Lunch at Mako Seafood", stop=2, zoom=120),
 dict(d="M470 328 C476 332 480 338 484 346 C488 352 492 356 494 360", when="2:30 pm", to=STOPS[3]["title"], label="A slow stroll along the waterfront", blurb="Kelly's Steps and Arthur Circus", stop=3, zoom=120),
 dict(d="M494 360 C492 356 489 352 484 346", when="4:30 pm", to=STOPS[4]["title"], label="Down Kelly's Steps as the light turns gold", blurb="Galleries, then dinner in sandstone", stop=4, zoom=120),
 dict(d="M484 346 C482 342 480 340 478 338", when="8:15 pm", to="Brooke Street Pier", label="A twilight stroll back along the wharf", blurb="", stop=None, zoom=120),
]

FAQ = [
 ("What should I wear?","Layers, a warm windproof jacket and comfortable walking shoes. The summit of kunanyi can be much colder than the city, and there are about 280 steps at the Neck lookout and 48 at Kelly's Steps."),
 ("What happens if the mountain road is closed?","Snow and ice sometimes close the summit road. If that happens we take you to the Mount Nelson Signal Station lookout for a sweeping view of the city and the Derwent, then carry on as planned."),
 ("How much walking is there?","About 4 to 5 km across the whole day, at an easy pace with plenty of stops. The Neck lookout climb is optional, and your guide will always offer a gentler alternative."),
 ("Is the journey suitable for children?","Yes, for children aged 5 and over. Children aged 5 to 15 pay 30% less on shared journeys, and the Private Charter is ideal for families."),
 ("Can you cater for dietary needs?","Tell us when you reserve. We arrange vegetarian, gluten-free and other alternatives with the restaurants we dine at wherever we can."),
 ("Will we see penguins on Bruny Island?","Little penguins return to their burrows at dusk from September to February. Our visit is in the morning, so you'll see the rookery and boardwalk rather than the penguins themselves."),
 ("Where do we meet, and is pick-up included?","Shared journeys meet at Brooke Street Pier on Franklin Wharf at 7:30 am. Signature Day and Private Charter include hotel chauffeur pick-up and drop-off."),
 ("What is your cancellation policy?","Cancel more than 48 hours before your journey for a full refund. If we cancel because of severe weather, you can choose a full refund or a new date."),
 ("Can we visit Salamanca Market?","The market runs every Saturday. On Saturday journeys, ask us to swap Battery Point and Salamanca Place so you can catch it."),
 ("How many guests travel together?","Twelve at most on shared journeys, so everyone hears the stories and nobody waits long at a lookout. The Private Charter is just your party, up to six guests."),
]

PKGS = [
 ("classic","The whole day, dinner your way","Classic Day","$295","per guest",["All five places with a local guide","Chauffeured coach and Bruny car ferry","Coffee on the summit","Lunch at Mako Seafood","Afternoon tea in Battery Point","A table reserved for dinner (pay as you go)"],""),
 ("signature","Everything, beautifully done","Signature Day","$425","per guest",["Everything in Classic Day","Hotel chauffeur pick-up and drop-off","Bruny oyster and cheese tasting","Three-course Salamanca dinner with matched Tasmanian wines"],"Our signature"),
 ("private","Your party, your pace","Private Charter","$2,450","up to 6 guests",["Everything in Signature Day","A private vehicle and personal guide","Your own start time and order","Linger wherever you like"],""),
]

# ---------------------------------------------------------------- shared chrome
NAV = [("index.html#journey","Journey","home"),("tour.html","The Day","tour"),("packages.html","Packages","packages"),("about.html","About","about"),("faq.html","FAQ","faq")]

def head(page, title, desc, path, intro=False, ld=()):
    url = SITE + path
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="en-AU"{' data-intro' if intro else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#4A1F2E">
<meta name="geo.region" content="AU-TAS"><meta name="geo.placename" content="Hobart"><meta name="geo.position" content="-42.8826;147.3312"><meta name="ICBM" content="-42.8826, 147.3312">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/img/og-image.jpg"><meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Manrope:wght@400;500;600;700&amp;display=block">
<link rel="stylesheet" href="assets/site.css">
<script src="assets/gate.js"></script>
{lds}
</head>
<body data-page="{page}">
<a class="skip" href="#main">Skip to content</a>
{ICONS}
<div class="grain" aria-hidden="true"></div>
""" + header(page)

def header(page):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if p == page and p != "home" else ""}>{t}</a>' for h, t, p in NAV)
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="index.html" aria-label="{e(NAME)}, home"><img src="assets/logo.svg" alt="" width="44" height="44"><span><b>Harbour &amp; Peak</b><small>{TAG}</small></span></a>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="contact.html"{' aria-current="page"' if page == "contact" else ''}>Reserve</a></nav>
<button class="icon-btn" type="button" data-amb aria-pressed="false" aria-label="Play music">{ic('music')}</button>
<button class="icon-btn menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu">{ic('menu')}</button>
</div></header>"""

def footer():
    return f"""<footer class="foot"><div class="wrap">
<div class="cols">
<div><a class="brand" href="index.html"><img src="assets/logo.svg" alt="" width="44" height="44"><span><b>Harbour &amp; Peak</b><small>{TAG}</small></span></a>
<p class="about">One unhurried day from the summit of kunanyi to lamplight in Salamanca, for twelve guests at most.</p></div>
<div><h3>Explore</h3><ul><li><a href="index.html#journey">The map journey</a></li><li><a href="tour.html">The day, hour by hour</a></li><li><a href="packages.html">Packages and prices</a></li><li><a href="about.html">About us</a></li><li><a href="faq.html">Questions</a></li></ul></div>
<div><h3>The five stops</h3><ul>{''.join(f'<li><a href="tour.html#{s["key"]}">{e(s["title"])}</a></li>' for s in STOPS)}</ul></div>
<div><h3>Reservations</h3><ul><li><a href="tel:{PHONE_T}">Call {PHONE_D}</a></li><li><a href="sms:{SMS_T}">Text {SMS_D}</a></li><li><a href="mailto:{EMAIL}">Email us</a></li><li><a href="{MAPS}" target="_blank" rel="noopener noreferrer">Brooke Street Pier, Hobart</a></li><li><a href="contact.html">Reserve your date</a></li></ul></div>
</div>
<p class="ack">We acknowledge the palawa people, the traditional and continuing custodians of lutruwita / Tasmania, and pay our respects to Elders past and present.</p>
<p class="legal">© <span data-year>{TODAY.year}</span> {e(NAME)}. All rights reserved.</p>
</div></footer>
<a class="float-call" href="tel:{PHONE_T}" aria-label="Call {e(NAME)}">{ic('phone')}</a>
<div class="toast" role="status"></div>
<script src="assets/site.js" defer></script>
</body>
</html>
"""

def page_hero(kicker, title_html, text, img, alt):
    return f"""<section class="page-hero"><img src="assets/img/{img}" alt="{e(alt)}" width="1200" height="800" fetchpriority="high">
<div class="wrap"><p class="kicker">{kicker}</p><h1>{title_html}</h1><p>{text}</p></div></section>"""

def crumbs(name, path):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE},{"@type":"ListItem","position":2,"name":name,"item":SITE+path}]}

ORG = {"@context":"https://schema.org","@type":"TravelAgency","name":NAME,"description":"Private and small-group day journeys of Hobart: kunanyi / Mount Wellington, Bruny Island's Neck, Constitution Dock, Battery Point and Salamanca Place.",
  "url":SITE,"logo":SITE+"assets/logo.svg","image":SITE+"assets/img/og-image.jpg","telephone":"+61"+PHONE_T,"email":EMAIL,"priceRange":"$295–$2,450",
  "address":{"@type":"PostalAddress","streetAddress":"Brooke Street Pier, Franklin Wharf","addressLocality":"Hobart","addressRegion":"TAS","postalCode":"7000","addressCountry":"AU"},
  "areaServed":["Hobart","Battery Point","Sandy Bay","Kingston","Bruny Island","Bellerive"]}
TRIP = {"@context":"https://schema.org","@type":"TouristTrip","name":"One day in Hobart: five places, two signature meals","provider":{"@type":"TravelAgency","name":NAME},
  "itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"TouristAttraction","name":s["title"]}} for i,s in enumerate(STOPS)]},
  "offers":[{"@type":"Offer","name":n,"price":p.strip("$").replace(",",""),"priceCurrency":"AUD"} for _,_,n,p,_,_,_ in PKGS]}

# ---------------------------------------------------------------- map
def stop_marker(i, s):
    dx, dy, anc = s["lab"]
    city = " city" if s["key"] in ("dock","battery","salamanca") else ""
    return f"""<g class="stop{city}" data-i="{i}" data-at="{s['at']}" tabindex="0" role="button" aria-label="Stop {i+1}: {e(s['title'])}, {s['when']}">
<circle class="halo" r="12"/><circle class="dot" r="11"/><text class="num" font-size="11">{i+1}</text><text class="plabel" x="{dx}" y="{dy}" font-size="17" text-anchor="{anc}">{e(s['short'])}</text></g>"""

def lab(at, text, size=15, cls="plabel", extra=""):
    return f'<g data-at="{at}"><text class="{cls}" font-size="{size}" {extra}>{e(text)}</text></g>'

def map_svg():
    grid = "".join(f'<line x1="{x}" y1="-500" x2="{x}" y2="1600"/>' for x in range(-800, 1601, 100)) + "".join(f'<line x1="-900" y1="{y}" x2="1700" y2="{y}"/>' for y in range(-500, 1601, 100))
    contours = "".join(f'<ellipse cx="318" cy="322" rx="{rx}" ry="{ry}" transform="rotate(-18 318 322)"/>' for rx, ry in [(92,62),(70,46),(50,32),(32,20),(16,10)])
    trails = "".join(f'<path class="route-trail" d="{l["d"]}"/>' for l in LEGS)
    ghost = "".join(f'<path class="route-ghost" d="{l["d"]}"/>' for l in LEGS[:3])
    stops = "".join(stop_marker(i, s) for i, s in enumerate(STOPS))
    return f"""<svg class="map" viewBox="170 170 560 820" preserveAspectRatio="xMidYMid meet" role="group" aria-labelledby="map-t" aria-describedby="map-d">
<title id="map-t">Illustrated map of the Harbour &amp; Peak day journey around Hobart</title>
<desc id="map-d">The route leaves Brooke Street Pier, climbs kunanyi, drives south to Kettering, crosses by ferry to the Neck on Bruny Island, then returns to Hobart's waterfront for Constitution Dock, Battery Point and Salamanca Place.</desc>
<g class="grid">{grid}</g>
<path class="land" d="M-900 -500 H430 V0 C436 60 444 120 448 180 C452 230 460 270 466 300 C470 315 464 322 468 330 L476 334 C482 338 490 346 496 356 C500 366 494 380 488 400 C480 430 470 460 462 500 C452 540 436 560 424 590 C412 615 398 630 390 645 C380 670 372 700 366 740 C360 790 352 850 344 900 C338 940 334 970 330 1000 L320 1600 H-900 Z"/>
<path class="land" d="M548 -500 V0 C540 60 534 120 536 180 C538 240 548 280 560 320 C572 350 590 380 620 410 C660 445 720 470 800 490 L1700 560 V-500 Z"/>
<path class="land" d="M1700 600 L800 640 C760 660 720 700 700 760 C690 800 700 860 720 900 C740 950 770 980 800 1000 L820 1600 H1700 Z"/>
<path class="land2" d="M420 660 C440 640 480 645 500 668 C520 690 512 730 492 752 C484 762 476 772 474 790 L472 820 C500 830 540 850 556 880 C572 912 566 960 540 1000 L545 1600 H425 L430 1000 C424 960 428 920 448 890 C460 872 466 850 468 822 L470 790 C460 770 440 750 428 726 C416 700 410 676 420 660 Z"/>
<g><path class="coast" d="M430 0 C436 60 444 120 448 180 C452 230 460 270 466 300 C470 315 464 322 468 330 L476 334 C482 338 490 346 496 356 C500 366 494 380 488 400 C480 430 470 460 462 500 C452 540 436 560 424 590 C412 615 398 630 390 645 C380 670 372 700 366 740 C360 790 352 850 344 900 C338 940 334 970 330 1000"/>
<path class="coast" d="M548 0 C540 60 534 120 536 180 C538 240 548 280 560 320 C572 350 590 380 620 410 C660 445 720 470 800 490"/>
<path class="coast" d="M420 660 C440 640 480 645 500 668 C520 690 512 730 492 752 C484 762 476 772 474 790 L472 820 C500 830 540 850 556 880 C572 912 566 960 540 1000 M430 1000 C424 960 428 920 448 890 C460 872 466 850 468 822 L470 790 C460 770 440 750 428 726 C416 700 410 676 420 660"/>
<path class="coast" d="M800 640 C760 660 720 700 700 760 C690 800 700 860 720 900 C740 950 770 980 800 1000"/></g>
<g class="contour">{contours}</g>
<g class="shimmer" stroke="#C9A96E" stroke-width=".6" fill="none" opacity=".25"><path d="M520 420c10-3 20-3 30 0M600 560c12-3 24-3 36 0M560 640c10-3 20-3 30 0M640 760c12-3 24-3 36 0M520 520c8-2 16-2 24 0"/></g>
<g class="city-detail"><path class="pierl" d="M465.5 325.5 h4.5 M469 329.5 h4 M474.5 336 l3 1.6"/><rect x="480.6" y="341.4" width="1.3" height=".7"/><rect x="482.4" y="342.6" width="1.3" height=".7"/><rect x="484.2" y="343.8" width="1.3" height=".7"/><rect x="486" y="345" width="1.3" height=".7"/><rect x="487.8" y="346.2" width="1.3" height=".7"/><path class="steps" d="M488.5 350.5 L491.5 355"/><circle cx="498" cy="364" r="1.6" fill="none" stroke="#C9A96E" stroke-width=".9" vector-effect="non-scaling-stroke"/></g>
{ghost}
<path class="ferry-line" d="M392 642 L422 676"/>
{trails}
{lab("455,150", "River Derwent", 17, "wlabel", 'transform="rotate(78)"')}
{lab("610,700", "Storm Bay", 18, "wlabel")}
{lab("392,930", "D'Entrecasteaux Channel", 14, "wlabel", 'transform="rotate(-80)"')}
{lab("380,262", "Hobart", 17)}{lab("300,560", "Kingston", 13)}{lab("318,650", "Kettering", 13)}{lab("500,930", "Bruny Island", 16)}{lab("600,290", "Bellerive", 13)}
<g data-at="680,240"><g stroke="#C9A96E" fill="none" stroke-width="1"><circle r="20"/><path d="M0 -28 L5 0 L0 28 L-5 0 Z" fill="#C9A96E" fill-opacity=".25"/><path d="M-28 0 L0 4 L28 0 L0 -4 Z"/></g><text y="-34" text-anchor="middle" class="plabel" font-size="12">N</text></g>
<g class="pier" data-at="478,338"><path d="M0 -9 L2.6 -2.6 L9 -2.6 L3.9 2 L5.8 9 L0 4.9 L-5.8 9 L-3.9 2 L-9 -2.6 L-2.6 -2.6 Z" fill="#C9A96E"/></g>
{stops}
<g class="coach" data-at="478,338"><circle class="ring" r="10"/><circle class="core" r="4"/></g>
</svg>"""

# ---------------------------------------------------------------- index pieces
INTRO = f"""<div class="intro" role="dialog" aria-modal="true" aria-label="Welcome to {e(NAME)}">
<button class="skip-intro" type="button">Skip intro</button>
<div>
<svg class="seal" viewBox="0 0 64 64" aria-hidden="true">
 <circle class="r1" cx="32" cy="32" r="29" fill="none" stroke="#C9A96E" stroke-width=".8"/>
 <circle class="r2" cx="32" cy="32" r="26.2" fill="none" stroke="#C9A96E" stroke-width=".4"/>
 <circle class="sn" cx="40.5" cy="23" r="3.6" fill="#D9A48F"/>
 <path class="pk" d="M11 39.5 L20.5 30 L24.5 33 L32 21.5 L38.5 30.5 L42 28.5 L53 39.5" fill="none" stroke="#F4EFE8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/>
 <path class="op" d="M30 26.5v6.5M32 24.5v9M34 27v6" stroke="#C9A96E" stroke-width=".7" stroke-linecap="round"/>
 <path class="wv" d="M13 44c3.2-2 6.3-2 9.5 0s6.3 2 9.5 0 6.3-2 9.5 0 6.3 2 9.5 0" fill="none" stroke="#C9A96E" stroke-width="1" stroke-linecap="round"/>
</svg>
<p class="word">Harbour &amp; Peak</p>
<p class="tag">Private day journeys in Hobart</p>
<div class="choices"><button class="btn ivory" type="button" data-sound>{ic('music')}Enter with music</button><button class="btn champ" type="button" data-quiet>Enter quietly</button></div>
<p class="hello" aria-live="polite"></p>
</div></div>"""

def sheet(i, s):
    nxt = STOPS[i+1] if i + 1 < len(STOPS) else None
    media = f'<img class="{s.get("pos","")}" src="assets/img/{s["img"]}" alt="{e(s["alt"])}" width="1200" height="800" loading="lazy" decoding="async">'
    meta = "".join(f'<span><b>{e(a)}</b>{e(b)}</span>' for a, b in s["plate_meta"])
    facts = "".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in s["facts"])
    dos = "".join(f'<li><span><b>{e(a)}</b>{e(b)}</span></li>' for a, b in s["do"])
    taste = ""
    if s.get("taste"):
        k, t, d, (im, alt, kind, w, h) = s["taste"]
        taste = f'<h3>On the plate <small>a signature dish</small></h3><div class="dish"><figure class="m {kind}"><img src="assets/img/{im}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure><div><p class="dk">{e(k)}</p><h4>{e(t)}</h4><p>{e(d)}</p></div></div>'
    extra = ""
    if s.get("artfig"):
        extra = f'<figure class="sheet-fig art-fig"><div class="art">{KUNANYI_ART}</div><figcaption class="soft">kunanyi at first light, illustrated for Harbour &amp; Peak</figcaption></figure>'
    if s.get("extra"):
        im, alt, cap = s["extra"]
        extra = f'<figure class="sheet-fig"><img src="assets/img/{im}" alt="{e(alt)}" width="1200" height="846" loading="lazy" decoding="async"><figcaption class="soft">{e(cap)}</figcaption></figure>'
    end_next = (f'<p class="next">Next stop · {nxt["when"]}</p><h4>{e(nxt["title"])}</h4>' if nxt else '<p class="next">Last stop of the day</p><h4>Your day, costed</h4>')
    return f"""<article class="sheet" id="stop-{s['key']}" data-i="{i}" role="dialog" aria-modal="true" aria-labelledby="h-{s['key']}" aria-hidden="true">
<button class="sheet-close" type="button" data-close>{ic('arrow')}Return to the map</button>
<header class="plate">{media}<div class="wrap cap"><p class="kicker">Stop {s['n']} · {s['when']}</p><h2 id="h-{s['key']}" tabindex="-1">{e(s['title'])}</h2><p class="when">{meta}</p></div></header>
<div class="narrow story">
<p class="open">{e(s['open'])}</p>
<div class="facts">{facts}</div>
<h3>The story <small>a little history</small></h3><p>{e(s['story'])}</p>
<h3>Why it's special</h3><p>{e(s['special'])}</p>
{extra}
<h3>What you'll do <small>on the journey</small></h3><ol class="dolist">{dos}</ol>
{taste}
<p class="goodtoknow"><strong>Good to know.</strong> {e(s['know'])}</p>
<div class="endzone"><svg class="ring" viewBox="0 0 72 72" aria-hidden="true"><circle class="bgc" cx="36" cy="36" r="32"/><circle class="fgc" cx="36" cy="36" r="32"/></svg>
{end_next}<button class="btn" type="button" data-close>Continue the journey {ic('arrow')}</button>
<p class="hint">Reached the end? We'll return you to the map in a moment.</p></div>
</div></article>"""

def costing_html(default="signature"):
    tabs = "".join(f'<button type="button" data-k="{k}" aria-pressed="false"><b>{n}</b><span>{p} {u}</span></button>' for k, _, n, p, u, _, _ in PKGS)
    return f"""<div data-costing data-default="{default}">
<div class="tabs" role="group" aria-label="Choose a package">{tabs}</div>
<p class="lbl">What's included, per guest</p>
<ul class="ledger"></ul>
<div class="guests">
<div><p class="lbl">Adults</p><div class="stepper"><button type="button" data-step="a:-1" aria-label="Fewer adults">−</button><output class="out-a" aria-live="polite">2</output><button type="button" data-step="a:1" aria-label="More adults">+</button></div></div>
<div><p class="lbl">Children (5–15)</p><div class="stepper"><button type="button" data-step="c:-1" aria-label="Fewer children">−</button><output class="out-c" aria-live="polite">0</output><button type="button" data-step="c:1" aria-label="More children">+</button></div></div>
</div>
<div class="sum" aria-live="polite"><div><small>Estimated total (AUD, GST inclusive)</small><span class="formula"></span></div><p class="total">$0</p></div>
<p class="fine capnote"></p>
<div class="send"><a class="btn" data-reserve href="contact.html">Reserve this journey {ic('arrow')}</a><a class="btn line" href="packages.html">Compare packages</a></div>
<p class="fine">Prices in Australian dollars, GST inclusive.</p>
</div>"""

COSTS_SHEET = f"""<article class="sheet" id="costs" role="dialog" aria-modal="true" aria-labelledby="h-costs" aria-hidden="true">
<button class="sheet-close" type="button" data-close>{ic('arrow')}Return to the map</button>
<div class="narrow story">
<p class="kicker">8:30 pm · back at the pier</p>
<h2 id="h-costs" tabindex="-1">Your day, <em>costed</em></h2>
<p class="lead">Five places, two signature meals and every ferry, coffee and story in between. Choose how you'd like to travel and see exactly where your money goes.</p>
{costing_html()}
<div class="endzone" data-manual><p class="next">That's the whole day</p><h4>Thank you for travelling with us</h4><button class="btn line" type="button" data-close>Return to the map</button></div>
</div></article>"""

def index():
    legs = e(json.dumps([{k: l[k] for k in ("when","to","label","blurb","stop","zoom")} for l in LEGS]))
    pips = "".join(f'<button type="button"><i></i><span>{e(s["short"])}</span><span class="sr"> stop {i+1}, {s["when"]}</span></button>' for i, s in enumerate(STOPS))
    sheets = "".join(sheet(i, s) for i, s in enumerate(STOPS))
    return head("home", f"{NAME} | Private one-day journeys of Hobart",
        "An unhurried private day in Hobart: kunanyi at dawn, Bruny Island's Neck, lunch on Constitution Dock, Battery Point and dinner in Salamanca Place.",
        "", intro=True, ld=(ORG, TRIP)) + INTRO + f"""
<main id="main" tabindex="-1">
<section class="hero" aria-labelledby="hero-h">
<div class="bg"><img src="assets/img/hero-waterfront-sunset.webp" alt="Hobart's waterfront at sunset, pink and gold clouds reflected in the harbour" width="2000" height="1333" fetchpriority="high"></div>
<div class="wrap">
<p class="kicker rv">Hobart, Tasmania</p>
<h1 id="hero-h" class="rv">Your one day in Hobart <em>begins here.</em></h1>
<p class="sub rv">Follow the journey on our living map: from the summit of kunanyi at first light to lamplight in Salamanca, one stop and one story at a time.</p>
<div class="ctas rv"><a class="btn ivory" href="#journey" data-begin>Begin the journey {ic('arrow')}</a><a class="btn line" href="tour.html">Read the day</a></div>
<div class="meta rv"><span><b>5 places</b>mountain, island, harbour</span><span><b>2 meals</b>lunch on the dock, dinner in sandstone</span><span><b>12 guests</b>at most</span><span><b>From $295</b>per guest</span></div>
</div></section>

<section class="journey" id="journey" aria-label="Interactive journey map" data-legs="{legs}">
{map_svg()}
<div class="hud-top"><div class="status" tabindex="-1" aria-live="polite"><small>7:30 am</small><b>Brooke Street Pier</b><span>Your day begins on Franklin Wharf.</span></div>
<div class="controls"><button class="icon-btn" type="button" data-pause aria-pressed="false" aria-label="Pause the journey">{ic('pause')}</button><button class="icon-btn" type="button" data-replay aria-label="Replay from the start">{ic('replay')}</button><button class="icon-btn" type="button" data-costs aria-label="Skip to your day, costed">{ic('coin')}</button></div></div>
<div class="hud"><nav class="pips" aria-label="Jump to a stop">{pips}</nav></div>
<div class="startcard js-only"><div class="on-start"><p class="kicker center">7:30 am · Brooke Street Pier</p><h2>Shall we begin?</h2><p>Your coach waits on Franklin Wharf. Watch the route unfold, and each place will open like a page in a travel journal. Read to the end and we'll carry you on to the next stop.</p></div>
<div class="on-done"><p class="kicker center">Journey complete</p><h2>Until next time, Hobart</h2><p>Replay the day, or reserve your date and we'll take care of everything else.</p></div>
<div class="row"><button class="btn ivory" type="button" data-begin>Begin the journey {ic('arrow')}</button><a class="btn champ on-done" href="contact.html">Reserve</a><a class="link on-start" href="tour.html">Prefer to read? See the day</a></div></div>
</section>
{sheets}
{COSTS_SHEET}

<section class="section" aria-labelledby="why-h">
<div class="wrap split">
<div class="fade"><p class="kicker">The Harbour &amp; Peak way</p><h2 id="why-h">A day <em>composed,</em> not crammed</h2>
<p class="lead">Most tours race between viewpoints. We built one day and refined it until every hour felt right: the mountain while the air is still, the island when the light is high, the harbour for lunch and Salamanca as the lamps come on.</p>
<a class="link" href="tour.html">See the day, hour by hour {ic('arrow')}</a></div>
<figure class="fade"><img src="assets/img/brooke-street-pier.webp" alt="Walkers on Hobart's waterfront promenade as a white ferry crosses the bright blue harbour" width="1200" height="801" loading="lazy" decoding="async"><figcaption>Franklin Wharf, where every journey begins</figcaption></figure>
</div>
<div class="wrap cols3 fade">
<div><p class="n">i.</p><h3>Small by design</h3><p>Twelve guests at most, so everyone hears the stories and nobody waits long at a lookout.</p></div>
<div><p class="n">ii.</p><h3>Stories, not stops</h3><p>From the Nuenonne people of Bruny to the whalers of Battery Point, every place comes with its history.</p></div>
<div><p class="n">iii.</p><h3>Tasmania on the plate</h3><p>Lunch beside the fishing fleet, oysters on the island and dinner in a sandstone warehouse.</p></div>
</div></section>

<section class="section dark" aria-labelledby="plates-h"><div class="wrap">
<div class="fade center"><p class="kicker">Two signature plates</p><h2 id="plates-h">Tasmania, <em>on the plate</em></h2><p class="lead">The cold, clean waters around Hobart produce some of Australia's finest seafood. We've built the day around tasting it where it lands.</p></div>
<div class="plates2">
<article class="plate2 fade"><figure class="halo"><img class="cut" src="assets/img/mako-fish-basket.webp" alt="A wicker basket of golden battered fish, crumbed calamari rings, tempura prawns and chips with tartare and lemon" width="1400" height="1032" loading="lazy" decoding="async"></figure>
<p class="dk">Lunch · 12:45 pm · Mako Seafood, Constitution Dock</p><h3>The Tassie fish basket</h3><p>Golden battered fish, crumbed calamari and tempura prawns on hand-cut chips, eaten on a floating deck beside the fishing fleet.</p>
<ul class="notes"><li>Battered fish</li><li>Calamari</li><li>Tempura prawns</li><li>House tartare</li></ul></article>
<article class="plate2 fade"><figure class="halo"><img class="cut wide" src="assets/img/salamanca-salmon.webp" alt="Crisp-skinned Tasmanian salmon on spring vegetables with a golden butter sauce" width="497" height="267" loading="lazy" decoding="async"></figure>
<p class="dk">Dinner · 6:00 pm · Salamanca Place</p><h3>Crisp-skinned Tasmanian salmon</h3><p>Bruny Island oysters to begin, then salmon on spring vegetables with a golden butter sauce, in a sandstone warehouse once used for whale oil.</p>
<ul class="notes"><li>Bruny oysters</li><li>Tasmanian salmon</li><li>Spring vegetables</li><li>Matched wines</li></ul></article>
</div></div></section>

<section class="section wine cta-band" aria-labelledby="cta-h"><div class="wrap fade">
<p class="kicker center">Reservations</p><h2 id="cta-h">Your coach waits on <em>Franklin Wharf</em></h2>
<p class="lead">Choose a package, pick your date and we'll handle every ferry, table and story in between.</p>
<div class="row"><a class="btn ivory" href="contact.html">Reserve your date {ic('arrow')}</a><a class="btn line" href="packages.html">View packages</a></div>
</div></section>
</main>
""" + footer()

def tour():
    items = [("7:30 am","Meet","Brooke Street Pier","Meet your guide on Franklin Wharf, or be collected from your hotel on Signature and Private journeys.","brooke-street-pier.webp","Hobart's waterfront promenade with a ferry on the harbour", None)]
    for s in STOPS:
        items.append((s["when"], f"Stop {s['n']}", s["title"], s["open"] + " " + s["special"].split(". ")[0] + ".", s["img"], s["alt"], s["key"]))
    items.append(("8:30 pm","Home","Back at your hotel","A twilight stroll along the wharf to Brooke Street Pier, then a chauffeured ride home.","hero-waterfront-sunset.webp","Hobart's waterfront glowing at sunset", None))
    lis = ""
    for t, k, title, text, img, alt, key in items:
        media = f'<div class="mini-art">{KUNANYI_ART}</div>' if img is None else f'<img src="assets/img/{img}" alt="{e(alt)}" width="1200" height="800" loading="lazy" decoding="async">'
        lis += f"""<li class="fade"{f' id="{key}"' if key else ''}><time>{t}<small>{k}</small></time><div><h3>{e(title)}</h3><p>{e(text)}</p>{'<a class="link" href="index.html#journey">Open it on the map ' + ic('arrow') + '</a>' if key else ''}</div>{media}</li>"""
    return head("tour", f"The day, hour by hour | {NAME}", "Our one-day Hobart itinerary from 7:30 am to 8:30 pm: kunanyi, Bruny Island's Neck, Constitution Dock, Battery Point and Salamanca Place.", "tour.html", ld=(TRIP, crumbs("The Day","tour.html"))) + f"""
<main id="main" tabindex="-1">
{page_hero("The itinerary", "The day, <em>hour by hour</em>", "Thirteen unhurried hours, five remarkable places and two signature meals, in the order the light suggests.", "brooke-street-pier.webp", "Hobart's waterfront on a bright afternoon")}
<section class="section"><div class="wrap">
<div class="fade"><p class="kicker">From pier to pillow</p><h2>One route, <em>perfectly paced</em></h2><p class="lead">Every timing below is a guide. Your host adjusts for weather, ferries and the occasional irresistible detour.</p></div>
<ol class="tl">{lis}</ol></div></section>
<section class="section dark"><div class="wrap">
<div class="fade"><p class="kicker">Before you travel</p><h2>Included, and <em>good to know</em></h2></div>
<div class="cols3 fade">
<div><p class="n">Included</p><h3>Every journey</h3><p>Local guide, chauffeured transport, Bruny car ferry, summit coffee, lunch at Mako Seafood, Battery Point afternoon tea and your printed journal map.</p></div>
<div><p class="n">Not included</p><h3>On Classic Day</h3><p>Dinner (we reserve the table), hotel pick-up and the Bruny tasting. All three are included on Signature Day and Private Charter.</p></div>
<div><p class="n">Bring</p><h3>For the day</h3><p>Warm layers and a windproof jacket, walking shoes, sunscreen, a water bottle and a camera with a spare battery.</p></div>
</div></div></section>
<section class="section cta-band"><div class="wrap fade"><h2>Ready when <em>you are</em></h2><div class="row"><a class="btn" href="contact.html">Reserve your date {ic('arrow')}</a><a class="btn line" href="index.html#journey">Take the map journey</a></div></div></section>
</main>""" + footer()

def packages():
    cards = "".join(f"""<article class="pk{' feat' if b else ''} fade">{f'<span class="flag">{b}</span>' if b else ''}<p class="kick">{e(tl)}</p><h3>{n}</h3><p class="price">{p}<small>{u}</small></p>
<ul>{''.join(f'<li>{ic("check")}<span>{e(x)}</span></li>' for x in li)}</ul><a class="btn{' ivory' if b else ' line'}" href="contact.html#{k}">Reserve {n} {ic('arrow')}</a></article>""" for k, tl, n, p, u, li, b in PKGS)
    rows = [("All five places with a local guide","y","y","y"),("Chauffeured transport and Bruny ferry","y","y","y"),("Summit coffee and Battery Point afternoon tea","y","y","y"),("Lunch at Mako Seafood","y","y","y"),
            ("Hotel pick-up and drop-off","–","y","y"),("Bruny oyster and cheese tasting","–","y","y"),("Three-course dinner with matched wines","Table reserved","y","y"),("Private vehicle and personal guide","–","–","y"),("Group size","Up to 12","Up to 12","Your party, up to 6")]
    tr = "".join(f'<tr><th scope="row">{e(r[0])}</th>' + "".join(f'<td>{"<span class=y>Included</span>" if v == "y" else e(v)}</td>' for v in r[1:]) + "</tr>" for r in rows)
    return head("packages", f"Packages and prices | {NAME}", "Three ways to spend one day in Hobart: Classic Day from $295, Signature Day $425 with dinner and wine, or a Private Charter for up to six.", "packages.html", ld=(TRIP, crumbs("Packages","packages.html"))) + f"""
<main id="main" tabindex="-1">
{page_hero("Packages", "Three ways to <em>spend the day</em>", "The same five places and the same unhurried pace, whichever you choose. The difference is in the details.", "salamanca-place-night.webp", "Salamanca Place glowing at night")}
<section class="section"><div class="wrap">
<div class="fade center"><p class="kicker">Choose your journey</p><h2>Every package, <em>all five places</em></h2></div>
<div class="pk3">{cards}</div></div></section>
<section class="section tint"><div class="wrap">
<div class="fade"><p class="kicker">Side by side</p><h2>Compare the <em>details</em></h2></div>
<div class="fade"><table class="cmp"><caption class="sr">Package comparison</caption><thead><tr><th scope="col">What's included</th><th scope="col">Classic</th><th scope="col">Signature</th><th scope="col">Private</th></tr></thead><tbody>{tr}</tbody></table></div>
</div></section>
<section class="section"><div class="wrap ledger-wrap">
<div class="fade"><p class="kicker">Transparent pricing</p><h2>See exactly <em>where it goes</em></h2><p class="lead">Every package itemised, line by line. Adjust your party and the estimate updates instantly.</p>
<div class="card"><h3>Fair print</h3><p class="soft">Children aged 5 to 15 pay 30% less on shared journeys. Full refund if you cancel more than 48 hours ahead. If severe weather cancels your day, choose a refund or a new date.</p></div></div>
<div class="fade">{costing_html()}</div>
</div></section>
</main>""" + footer()

def about():
    return head("about", f"About us | {NAME}", "Harbour & Peak is a small Hobart house that runs one beautifully paced day journey, for twelve guests at most.", "about.html", ld=(ORG, crumbs("About","about.html"))) + f"""
<main id="main" tabindex="-1">
{page_hero("About us", "A small house with a <em>big harbour</em>", "We run one journey, and we run it with care: the Hobart we love, in the order the day suggests.", "constitution-dock-boats.webp", "Fishing trawlers moored at Constitution Dock at dusk")}
<section class="section"><div class="wrap split">
<div class="fade"><p class="kicker">Our philosophy</p><h2>Fewer places, <em>deeper stories</em></h2>
<p class="lead">Hobart rewards people who slow down. So instead of a dozen photo stops, we chose five places that each tell part of the city's story, and gave each one room to breathe.</p>
<p>Our guides are locals who know the history behind the views: the Nuenonne people of Bruny Island, the whalers who cut Kelly's Steps, and the sandstone trade that built Salamanca. They'll also know where the best fish basket is.</p></div>
<figure class="fade"><img src="assets/img/mako-seafood.webp" alt="The painted front of Mako Seafood at Constitution Dock" width="1200" height="846" loading="lazy" decoding="async"><figcaption>Lunch is served on the water at Constitution Dock</figcaption></figure>
</div></section>
<section class="section dark"><div class="wrap">
<div class="fade"><p class="kicker">What we promise</p><h2>Three things we <em>never compromise</em></h2></div>
<div class="cols3 fade">
<div><p class="n">i.</p><h3>Unhurried</h3><p>Thirteen hours for five places. If a view deserves another ten minutes, it gets them.</p></div>
<div><p class="n">ii.</p><h3>Intimate</h3><p>Twelve guests at most on shared journeys. Private Charters are just your party.</p></div>
<div><p class="n">iii.</p><h3>Local</h3><p>Tasmanian produce, local restaurants and stories told with respect for those who came first.</p></div>
</div></div></section>
<section class="section"><div class="narrow fade">
<p class="kicker">Travelling lightly</p><h2>Care for <em>the places we visit</em></h2>
<p class="lead">We keep to the boardwalks at the Neck, where little penguins and shearwaters nest in the dunes, and we travel in small groups to tread lightly on busy lookouts.</p>
<p class="ack">We acknowledge the palawa people, the traditional and continuing custodians of lutruwita / Tasmania, and pay our respects to Elders past and present.</p>
</div></section>
<section class="section wine cta-band"><div class="wrap fade"><h2>Come and see <em>for yourself</em></h2><div class="row"><a class="btn ivory" href="contact.html">Reserve your date {ic('arrow')}</a><a class="btn line" href="index.html#journey">Take the map journey</a></div></div></section>
</main>""" + footer()

def faq():
    items = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    return head("faq", f"Questions | {NAME}", "Answers about our Hobart day journey: what to wear, walking, weather, children, dietary needs, penguins, pick-up and cancellations.", "faq.html", ld=(ld, crumbs("FAQ","faq.html"))) + f"""
<main id="main" tabindex="-1">
{page_hero("Questions", "Everything you'd <em>like to know</em>", "Can't find your answer? Call or text us and a real person will reply.", "battery-point-kunanyi.webp", "Battery Point cottages with kunanyi behind")}
<section class="section"><div class="narrow faq">
<div class="faqbar"><label class="lbl" for="faq-q">Search the questions</label><input id="faq-q" type="text" placeholder="Try penguins, walking or weather"></div>
{items}<p class="empty">No matches. Call us on {PHONE_D} and we'll answer it personally.</p>
</div></section>
<section class="section tint cta-band"><div class="wrap fade"><h2>Still <em>wondering?</em></h2><div class="row"><a class="btn" href="tel:{PHONE_T}">{ic('phone')}Call {PHONE_D}</a><a class="btn line" href="sms:{SMS_T}">{ic('chat')}Text {SMS_D}</a></div></div></section>
</main>""" + footer()

def contact():
    opts = "".join(f'<option value="{k}"{" selected" if k=="signature" else ""}>{n} ({p} {u})</option>' for k, _, n, p, u, _, _ in PKGS)
    return head("contact", f"Reserve your date | {NAME}", "Reserve a Harbour & Peak day journey in Hobart. Choose a package and date, and we'll confirm within one business day.", "contact.html", ld=(ORG, crumbs("Reserve","contact.html"))) + f"""
<main id="main" tabindex="-1">
{page_hero("Reservations", "Reserve <em>your date</em>", "Tell us when you'd like to travel. We'll confirm availability within one business day.", "hero-waterfront-sunset.webp", "Hobart's waterfront at sunset")}
<section class="section"><div class="wrap ledger-wrap">
<form id="enquiry" class="form fade" data-email="{EMAIL}" data-sms="{SMS_T}" novalidate>
<p class="kicker">Your journey</p>
<div class="row2"><div class="field"><label for="f-pkg">Package</label><select id="f-pkg" name="pkg">{opts}</select></div>
<div class="field"><label for="f-date">Preferred date</label><input id="f-date" name="date" type="date" required></div></div>
<div class="row2"><div class="field"><label for="f-adults">Adults</label><select id="f-adults" name="adults">{''.join(f'<option{" selected" if n==2 else ""}>{n}</option>' for n in range(1,9))}</select></div>
<div class="field"><label for="f-children">Children (5–15)</label><select id="f-children" name="children">{''.join(f'<option>{n}</option>' for n in range(0,7))}</select></div></div>
<p class="kicker">About you</p>
<div class="row2"><div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div></div>
<div class="row2"><div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="field"><label for="f-hotel">Where you're staying (optional)</label><input id="f-hotel" name="hotel" type="text"></div></div>
<div class="field"><label for="f-notes">Dietary needs, occasions or questions</label><textarea id="f-notes" name="notes"></textarea></div>
<p class="err" aria-live="assertive"></p>
<div><button class="btn" type="submit">Prepare my reservation {ic('arrow')}</button></div>
<div class="send hide"><a class="btn line" data-mail href="mailto:{EMAIL}">{ic('mail')}Send by email</a><a class="btn line" data-sms href="sms:{SMS_T}">{ic('chat')}Send by text</a><button class="btn line" type="button" data-copy>{ic('copy')}Copy</button></div>
<pre class="summary"></pre>
<p class="fine">Your request opens in your email or messages app, ready to send. We reply within one business day.</p>
</form>
<aside class="fade">
<div class="card"><h3>Meeting point</h3><p class="soft">Brooke Street Pier, Franklin Wharf, Hobart. Shared journeys depart at 7:30 am.</p><a class="link" href="{MAPS}" target="_blank" rel="noopener noreferrer">Open in Google Maps {ic('arrow')}</a></div>
<div class="card"><h3>Speak with us</h3><p class="soft">Reservations desk, 8 am to 6 pm, seven days.</p><p><a class="link" href="tel:{PHONE_T}">{ic('phone')}{PHONE_D}</a></p><p><a class="link" href="sms:{SMS_T}">{ic('chat')}Text {SMS_D}</a></p><p><a class="link" href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a></p></div>
<div class="card"><h3>What happens next</h3><ol class="dolist"><li><span><b>We confirm</b>Availability and your total, within one business day.</span></li><li><span><b>You secure it</b>A 20% deposit holds your seats.</span></li><li><span><b>We prepare</b>Your journal map and pick-up details arrive a week before.</span></li></ol></div>
</aside>
</div></section>
</main>""" + footer()

def write(name, text): (OUT / name).write_text(text, encoding="utf-8"); print("wrote", name)

PAGES = {"index.html": index, "tour.html": tour, "packages.html": packages, "about.html": about, "faq.html": faq, "contact.html": contact}
for n, f in PAGES.items(): write(n, f())
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'<url><loc>{SITE}{"" if n=="index.html" else n}</loc><lastmod>{TODAY}</lastmod></url>\n' for n in PAGES) + "</urlset>\n")
HDRS = ["Strict-Transport-Security: max-age=63072000; includeSubDomains; preload","X-Frame-Options: DENY","X-Content-Type-Options: nosniff",
        "Referrer-Policy: strict-origin-when-cross-origin","Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()",
        "Content-Security-Policy: " + CSP + "; frame-ancestors 'none'"]
write("_headers", "/*\n" + "".join("  " + h + "\n" for h in HDRS))
write(".htaccess", "Options -Indexes\nRewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n"
      '<FilesMatch "^(README\\.md|_headers|build\\.py|art\\.py)$">\n  Require all denied\n</FilesMatch>\n<IfModule mod_headers.c>\n'
      + "".join(f'  Header always set {h.split(": ",1)[0]} "{h.split(": ",1)[1]}"\n' for h in HDRS) +
      "</IfModule>\n<IfModule mod_expires.c>\n  ExpiresActive On\n  ExpiresByType image/webp \"access plus 1 year\"\n  ExpiresByType image/svg+xml \"access plus 1 year\"\n  ExpiresByType text/css \"access plus 1 month\"\n  ExpiresByType application/javascript \"access plus 1 month\"\n</IfModule>\n")
