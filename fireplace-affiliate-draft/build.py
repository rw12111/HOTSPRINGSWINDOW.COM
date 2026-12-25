"""Builds WordPress block pages and one preview.html from the text below."""
import html, re, pathlib
OUT = pathlib.Path(__file__).parent
SITE = "Gas Fireplace Guide"  # working name

# Swap each address for your own referral link after you join the program.
SHOPS = {
 "Royal Fire Pits": "https://royalfirepits.com/collections/gas-fireplaces",
 "Modern Blaze": "https://modernblaze.com/collections/gas-fireplaces",
 "Woodland Direct": "https://www.woodlanddirect.com/fireplace/gas-fireplaces/",
}
NOTE = "Some links on this site are referral links. If you buy through one, we may earn a commission at no extra cost to you."

def h(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
def p(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def ul(*items):
    li = "".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items)
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{li}</ul>\n<!-- /wp:list -->'
def btn(text, url, shop=False):
    rel = ' target="_blank" rel="sponsored nofollow noopener"' if shop else ""
    return ('<!-- wp:buttons -->\n<div class="wp-block-buttons"><!-- wp:button -->\n<div class="wp-block-button">'
            f'<a class="wp-block-button__link wp-element-button" href="{html.escape(url)}"{rel}>{text}</a></div>\n<!-- /wp:button --></div>\n<!-- /wp:buttons -->')
def table(rows):
    head, *body = rows
    t = "<thead><tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr></thead><tbody>"
    t += "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body) + "</tbody>"
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table>{t}</table></figure>\n<!-- /wp:table -->'

PAGES = [
("home", "Choose a gas fireplace that fits your room", [
 p("Start with how the fireplace will vent, then work out how much heat the room needs. Those two answers rule out most of the wrong models before you compare looks."),
 btn("Compare vent types", "/vent-types/"),
 h("1. Pick a vent type"),
 p('Direct vent, B-vent and vent-free models have different wall, roof and room requirements. <a href="/vent-types/">See how they compare</a>.'),
 h("2. Work out the heat"),
 p('A model that is too large can make a small room uncomfortable. <a href="/what-size/">Estimate the size you need</a>.'),
 h("3. Compare stores"),
 p('Look at the full cost, including venting parts and freight delivery. <a href="/where-to-shop/">See stores and what to ask them</a>.'),
 p(NOTE)]),
("vent-types", "Direct vent, B-vent or vent-free?", [
 p("The vent type decides where a gas fireplace can go and how it uses the air in your home."),
 table([("Type","Where the exhaust goes","Air for the flame","Good to know"),
  ("Direct vent","Outside, through a wall or roof","Drawn from outside","Sealed glass front. Often the most flexible choice for a new install."),
  ("B-vent","Outside, through the roof","Drawn from the room","Needs a vertical vent. More room heat is lost up the vent."),
  ("Vent-free","Stays in the room","Drawn from the room","No vent pipe, but adds moisture and combustion byproducts to the air. Not allowed everywhere.")]),
 h("Before you choose vent-free"),
 p("California does not allow vent-free gas heaters in homes, and some other states and cities limit them. Rules can also be stricter for bedrooms and bathrooms. Ask your local building department before you order."),
 h("Already have a wood fireplace?"),
 p("A gas insert is made to fit inside an existing fireplace. Measure the opening’s width at the front and back, its height and its depth. Have the chimney inspected before you buy."),
 btn("Find the right size", "/what-size/")]),
("what-size", "What size gas fireplace do you need?", [
 p("Heat output is measured in BTU per hour. A common starting point is 20 to 30 BTU per hour for each square foot. Cold climates, high ceilings and poor insulation push the number up."),
 table([("Room size","Rough starting range"),("200 sq ft","4,000 to 6,000 BTU/hr"),("400 sq ft","8,000 to 12,000 BTU/hr"),
  ("600 sq ft","12,000 to 18,000 BTU/hr"),("1,000 sq ft","20,000 to 30,000 BTU/hr")]),
 p("This is only an estimate. A heating contractor can calculate the heat loss for your actual room."),
 h("Read the right number"),
 p("Input is the gas the fireplace burns. Output is the heat it delivers. Compare output with output, and look for a model that can turn down low enough for mild days."),
 h("Check these before ordering"),
 ul("Natural gas or propane, matched to your home’s supply","Framing size and clearance to anything that can burn","Vent route and the vent parts the maker requires",
    "Whether the ignition works in a power outage","Who will install it and pull the permit"),
 btn("Compare stores", "/where-to-shop/")]),
("where-to-shop", "Where to shop for a gas fireplace", [
 p("<strong>Referral links:</strong> " + NOTE),
 p("These online stores list gas fireplaces. We have not tested their products or service, and this is not a ranking.")]
 + [x for n,u in SHOPS.items() for x in (h(n), btn(f"See gas fireplaces at {n}", u, True))] +
 [h("Ask the store before you pay"),
 ul("Is this model in stock, and when will it ship?","Are the vent kit, trim and remote included?","Is delivery to the curb or inside the home?",
    "Who pays return freight, and is there a restocking fee?","Does the warranty require a licensed installer?"),
 h("Leave the gas work to a professional"),
 p("Use a licensed gas installer, get the permit your area requires, and keep working carbon monoxide alarms in the home.")]),
("about", "About this site", [
 p("This site explains the basics of choosing a gas fireplace. We do not sell, ship or install fireplaces. Orders, returns and warranties are handled by the store you buy from."),
 h("How we make money"),
 p(NOTE + " A commission does not change the price you pay."),
 h("Safety"),
 p("Our guides are general information. Follow the manufacturer’s manual and local code, and ask a licensed professional about your home.")]),
]

secs = []
for i,(slug,title,blocks) in enumerate(PAGES,1):
    body = "\n\n".join(blocks)
    (OUT/f"{i:02d}-{slug}.html").write_text(f"{body}\n", encoding="utf-8")
    prev = re.sub(r"<!--.*?-->\n?","",body)
    prev = re.sub(r'href="/([a-z-]+)/"', r'href="#\1"', prev)
    secs.append(f'<section id="{slug}"><h1>{title}</h1>{prev}</section>')
nav = "".join(f'<a href="#{s}">{n}</a>' for s,n in [("home","Home"),("vent-types","Vent types"),("what-size","Size"),("where-to-shop","Where to shop"),("about","About")])
css = """*{box-sizing:border-box}body{margin:0;font:18px/1.6 Georgia,serif;color:#26221f;background:#fff}
.d{background:#ffe9b8;padding:8px 20px;font:15px/1.4 system-ui,sans-serif}header{background:#26221f;color:#fff;padding:18px 20px;font-family:system-ui,sans-serif}
header b{font-size:21px;display:block}nav{display:flex;flex-wrap:wrap;gap:0 20px}nav a{color:#fff;padding:9px 0}
main{max-width:760px;margin:auto;padding:0 20px 60px}section{padding:44px 0;border-bottom:1px solid #d9d2ca}
h1{font-size:clamp(30px,6vw,44px);line-height:1.12;margin:0 0 16px;text-wrap:balance}h2{font-size:24px;line-height:1.25;margin:32px 0 8px}
a{color:#9a3412}.wp-block-button__link{display:inline-block;background:#9a3412;color:#fff;padding:12px 20px;border-radius:6px;text-decoration:none;font:600 16px system-ui,sans-serif;margin:8px 0}
figure{margin:20px 0;overflow-x:auto}table{border-collapse:collapse;width:100%;font:16px/1.45 system-ui,sans-serif}th,td{text-align:left;vertical-align:top;padding:10px;border-bottom:1px solid #d9d2ca;min-width:120px}"""
(OUT/"preview.html").write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{SITE} (draft)</title><style>{css}</style></head><body><div class="d">Draft, not live. All five pages are shown one after another.</div><header><b>{SITE}</b><nav>{nav}</nav></header><main>{"".join(secs)}</main></body></html>',encoding="utf-8")
