"""Builds WordPress block pages and one preview.html from the text below."""
import html, re, pathlib
OUT = pathlib.Path(__file__).parent
SITE = "Gas Fireplace Guide"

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
 h("More guides"),
 ul('<a href="/insert-or-fireplace/">Gas insert or new gas fireplace?</a>','<a href="/installation/">What installation involves</a>','<a href="/natural-gas-or-propane/">Natural gas or propane?</a>',
    '<a href="/running-costs/">What it costs to run</a>','<a href="/care-and-safety/">Care and safety</a>'),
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
 p('A gas insert is made to fit inside an existing fireplace. Measure the opening’s width at the front and back, its height and its depth. Have the chimney inspected before you buy. <a href="/insert-or-fireplace/">Compare an insert with a new fireplace</a>.'),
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
("insert-or-fireplace", "Gas insert or new gas fireplace?", [
 p("If you already have a wood-burning fireplace, start by looking at a gas insert. If you have no fireplace, you need a complete gas fireplace, often called a built-in or zero-clearance model."),
 table([("","Gas insert","New gas fireplace"),
  ("Made for","An existing wood-burning fireplace","A wall with no fireplace, or a full replacement"),
  ("Venting","Usually liners run up the existing chimney","A new vent through a wall or the roof"),
  ("Building work","Often less, if the chimney is sound","Framing, wall finishing and a new vent route"),
  ("Main size limit","The opening you already have","The space you can frame, plus required clearances")]),
 h("What about gas logs?"),
 p("Gas logs sit in an open fireplace and are mostly chosen for looks. With vented logs, much of the heat goes up the chimney. Choose an insert or a fireplace if you want to heat the room."),
 h("Measure for an insert"),
 ul("Width at the front of the opening","Width at the back","Height at the front and back","Depth from front to back","Width and height of the surround you want to cover"),
 p("Compare these with the smallest opening listed in the insert’s manual, not only the size in the product name. A factory-built metal fireplace may not accept every insert, so check its manual too."),
 h("Have the chimney checked first"),
 p("A direct vent insert normally uses two liners, one to bring in air and one to carry out exhaust. The chimney must be clean, sound and large enough for both. Repairs can change your budget, so book the inspection before you order."),
 btn("See what installation involves", "/installation/")]),
("installation", "What gas fireplace installation involves", [
 p("The fireplace is only part of the job. Plan for gas, venting, electrical work, wall finishing and a permit before you compare prices."),
 h("The usual steps"),
 ul("A site visit to check the location, vent route and gas supply","A permit from your local building department, where required","Framing for a new fireplace, or preparing the opening for an insert",
    "Fitting the fireplace, vent and gas connection","Electrical work, if the model needs power","Inspection and a test run before the wall is closed or finished, as local rules require","Wall finishing, using materials the manual allows"),
 h("What changes the price"),
 ul("How far the gas line has to run","The length and route of the vent","Chimney repairs","Stone, tile or other wall finishes","Access for delivery and lifting"),
 h("Compare quotes fairly"),
 p("Ask at least two licensed installers for a written quote on the same model. Check that each one covers:"),
 ul("Vent parts and liners","Gas and electrical work","The permit and inspections","Wall repair and finishing","Removal of the old unit","Who handles warranty problems"),
 h("Buying online?"),
 p("Find your installer before you order. Some will not fit a unit bought elsewhere, and some warranties depend on who installs it. Ask the installer to confirm the model and the full list of vent parts."),
 p("<strong>Do not do the gas work yourself.</strong> A bad connection or vent can cause a fire, an explosion or carbon monoxide poisoning."),
 btn("Questions to ask a store", "/where-to-shop/")]),
("natural-gas-or-propane", "Natural gas or propane?", [
 p("Use the fuel your home already has, if you can. If a gas utility serves your home, that is usually natural gas. If you have a tank outside, it is usually propane. Your supplier can confirm."),
 table([("","Natural gas","Propane"),
  ("How it arrives","Through a utility pipe","By delivery to a tank"),
  ("How it is priced","Usually by the therm or by volume","By the gallon"),
  ("Energy","100,000 BTU in a therm","About 91,500 BTU in a gallon"),
  ("Plan for","The cost of running a pipe to the fireplace","Tank space, refills and any tank rental")]),
 h("The fireplace must match the fuel"),
 p("The two fuels need different burner parts and gas pressures. Running a fireplace on the wrong fuel is dangerous. Check the fuel type on the order before you pay, and on the unit’s label before it is installed."),
 h("Can you convert it later?"),
 p("Some models can be converted with a kit made for that exact model. Others cannot. Ask before you buy, and have a qualified gas technician do the work."),
 btn("Estimate running costs", "/running-costs/")]),
("running-costs", "What does a gas fireplace cost to run?", [
 p("You can estimate it with two numbers: the fireplace’s input in BTU per hour, and the price on your gas bill."),
 h("The sums"),
 ul("<strong>Natural gas:</strong> input ÷ 100,000 × your price per therm = cost per hour","<strong>Propane:</strong> input ÷ 91,500 × your price per gallon = cost per hour"),
 h("Fuel used in one hour"),
 table([("Input","Natural gas","Propane"),("20,000 BTU/hr","0.20 therms","0.22 gallons"),("30,000 BTU/hr","0.30 therms","0.33 gallons"),("40,000 BTU/hr","0.40 therms","0.44 gallons")]),
 h("An example"),
 p("Take a 30,000 BTU/hr fireplace. If natural gas costs $1.50 a therm, it costs about 45 cents an hour. If propane costs $2.50 a gallon, it costs about 82 cents an hour. These prices are only examples, so use the ones on your own bill."),
 p("This is the cost on the highest setting. A lower flame uses less gas."),
 h("Ways to use less"),
 ul("Pick a size that suits the room","Compare efficiency ratings, not only heat input","Use a thermostat or timer if the model has one","Ask whether the pilot light stays on all the time or lights only when needed"),
 btn("Find the right size", "/what-size/")]),
("care-and-safety", "Gas fireplace care and safety", [
 h("If you smell gas"),
 p("<strong>Leave the building right away. Do not light anything, use switches or try to find the leak. Once you are safely outside, call your gas company or 911.</strong>"),
 h("If a carbon monoxide alarm sounds"),
 p("<strong>Get everyone outside to fresh air and call 911.</strong> Headache, dizziness, nausea, shortness of breath and confusion can all be signs of carbon monoxide poisoning. Do not go back in until responders say it is safe."),
 h("Every year"),
 p("Have a qualified technician inspect the fireplace and its vent. The U.S. Consumer Product Safety Commission advises a yearly professional inspection for appliances that burn fuel."),
 h("Turn it off and call a technician if you see"),
 ul("Soot on the glass, logs or wall","A flame that looks different from the one in the manual","A pilot light that keeps going out","New smells, or heavy condensation on nearby windows","Cracked or loose glass"),
 h("Everyday safety"),
 ul("The glass can cause serious burns, and stays hot after the fire is off. Use the safety screen, and keep children and pets away.","Keep furniture, curtains and decorations outside the clearances in the manual","Keep outside vents clear of snow, leaves and plants",
    "Fit carbon monoxide alarms on each level and near bedrooms, and test them often"),
 h("Cleaning"),
 p("Wait until the fireplace is off and fully cool. Use only the glass cleaner the manual recommends, since some cleaners damage the glass. Leave the burner, logs and gas parts to the technician."),
 ]),
("privacy-policy", "Privacy policy", [
 p("This page explains what information this site collects and why."),
 h("Reports you send us"),
 p("When you use the “Report a problem” button, we receive your message, the address of the page you were on and your email address if you choose to give it. We use this to fix problems and to reply. Reports are saved on this website and emailed to its administrator."),
 h("Store links"),
 p("Some links to stores are referral links. When you follow one, the store or its referral partner may use cookies to record that you came from this site. Their own privacy policies apply. We may be told that a sale took place so that a commission can be paid."),
 h("Website records"),
 p("Our web host may keep standard records of visits, such as IP address, browser type and the pages requested. These help keep the site running and secure."),
 h("Sharing"),
 p("We do not sell the information you send us. We share it only with companies that help run this site, or when the law requires it."),
 h("Your choices"),
 p('You can ask what we hold about you, or ask us to delete it. See the <a href="/contact/">contact page</a>.')]),
("contact", "Contact us", [
 p("Use the “Report a problem” button at the bottom of any page to reach us. It works for questions and corrections too. Add your email address if you would like a reply."),
 p("Please contact the store directly about an order, delivery, return or warranty. We cannot see your order."),
 p('<strong>This is not an emergency line.</strong> If you smell gas or a carbon monoxide alarm is sounding, <a href="/care-and-safety/">follow these steps</a>.')]),
]

secs = []
for i,(slug,title,blocks) in enumerate(PAGES,1):
    body = "\n\n".join(blocks)
    (OUT/f"{i:02d}-{slug}.html").write_text(f"{body}\n", encoding="utf-8")
    prev = re.sub(r"<!--.*?-->\n?","",body)
    prev = re.sub(r'href="/([a-z-]+)/"', r'href="#\1"', prev)
    secs.append(f'<section id="{slug}"><h1>{title}</h1>{prev}</section>')
nav = "".join(f'<a href="#{s}">{n}</a>' for s,n in [("home","Home"),("vent-types","Vent types"),("what-size","Size"),("where-to-shop","Where to shop"),("about","About"),("insert-or-fireplace","Insert or new"),("installation","Installation"),("natural-gas-or-propane","Fuel"),("running-costs","Running costs"),("care-and-safety","Safety"),("privacy-policy","Privacy"),("contact","Contact")])
css = """*{box-sizing:border-box}body{margin:0;font:18px/1.6 Georgia,serif;color:#26221f;background:#fff}
.d{background:#ffe9b8;padding:8px 20px;font:15px/1.4 system-ui,sans-serif}header{background:#26221f;color:#fff;padding:18px 20px;font-family:system-ui,sans-serif}
header b{font-size:21px;display:block}nav{display:flex;flex-wrap:wrap;gap:0 20px}nav a{color:#fff;padding:9px 0}
main{max-width:760px;margin:auto;padding:0 20px 60px}section{padding:44px 0;border-bottom:1px solid #d9d2ca}
h1{font-size:clamp(30px,6vw,44px);line-height:1.12;margin:0 0 16px;text-wrap:balance}h2{font-size:24px;line-height:1.25;margin:32px 0 8px}
a{color:#9a3412}.wp-block-button__link{display:inline-block;background:#9a3412;color:#fff;padding:12px 20px;border-radius:6px;text-decoration:none;font:600 16px system-ui,sans-serif;margin:8px 0}
figure{margin:20px 0;overflow-x:auto}table{border-collapse:collapse;width:100%;font:16px/1.45 system-ui,sans-serif}th,td{text-align:left;vertical-align:top;padding:10px;border-bottom:1px solid #d9d2ca;min-width:120px}"""
(OUT/"preview.html").write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{SITE} (draft)</title><style>{css}</style></head><body><div class="d">Draft, not live. All {len(PAGES)} pages are shown one after another.</div><header><b>{SITE}</b><nav>{nav}</nav></header><main>{"".join(secs)}</main></body></html>',encoding="utf-8")
