"""Builds the guide pages for gasfireplaceguide.dreamhosters.com and one preview.html.

guide.css is copied from the live "36-inch" page, plus a last line for lists, tables and the alert box.
"""
import pathlib, re
OUT = pathlib.Path(__file__).resolve().parent
LIVE = "https://gasfireplaceguide.dreamhosters.com"
PHONE = '<a href="tel:+15012988577">(501) 298-8577</a>'
PERMITS = '<a href="https://www.hotspringsar.gov/561/Permits-Inspections">City of Hot Springs Permits &amp; Inspections</a>'
CSS = (OUT / "guide.css").read_text(encoding="utf-8").strip()

def p(t): return f"<p>{t}</p>"
def ul(*items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def table(head, *rows):
    t = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="scroll"><table><thead><tr>{t}</tr></thead><tbody>{b}</tbody></table></div>'
def alert(title, text): return ("alert", title, p(text))
def sec(title, *body): return ("facts", title, "".join(body))

# slug, WordPress page title, short link name, line above the heading, heading, introduction, sections, closing heading, closing text, button
GUIDES = [
("gas-fireplace-installation-hot-springs-ar", "Gas Fireplace Installation in Hot Springs, AR", "What installation involves", "Installation", "What happens when you install a gas fireplace?",
 "The fireplace is only part of the job. Gas, venting, framing and the wall finish all affect the plan and the price.", [
 sec("The usual steps", ul("<strong>Tell us about the room.</strong> Send your ZIP code, fuel, wall width and what is on the other side of the wall.",
   "<strong>Review the site.</strong> We check the wall, vent route and utility connections.",
   "<strong>Agree on the total.</strong> You get one written total for the fireplace and installation.",
   "<strong>Confirm permits.</strong> Any permits your address needs must be in place before work begins.",
   "<strong>Install and test.</strong> The fireplace, vent and gas connection are fitted, checked and tested, and you are shown how to use the controls.")),
 sec("What can change the price", p("Our starting prices include the fireplace and installation. These can change your total:"),
   ul("A new or longer gas line","The length and route of the vent","Framing and electrical work","Stone, tile, a mantel or other custom finishes","Access for delivery")),
 sec("Permits in Hot Springs", p(f"Inside the city limits, check with {PERMITS} about your address. Outside the city, check with the office responsible for your property. Ask every installer who arranges the permits and whether the fees are in the quote.")),
 sec("Leave the gas work to a professional", p("A bad gas connection or vent can cause a fire, an explosion or carbon monoxide poisoning. Ask any installer, including us, to show that they hold the license your job requires.")),
 ], "Want a price for your room?", "with your ZIP code and the approximate width of the wall. No order or deposit is taken.", "Request an installed price"),

("gas-insert-or-new-fireplace", "Gas Insert or New Gas Fireplace?", "Gas insert or new fireplace?", "Replacing a fireplace", "Gas insert or new gas fireplace?",
 "What you have now decides which one to look at. An insert goes inside a fireplace you already have. A new gas fireplace is built into the wall.", [
 sec("How they compare", table(("","Gas insert","New gas fireplace"),
   ("Made for","An existing wood-burning fireplace","A blank wall, or a full replacement"),
   ("Venting","Usually liners run up the existing chimney","A new vent through a wall or the roof"),
   ("Building work","Often less, if the chimney is sound","Framing, wall finishing and a new vent route"),
   ("Main size limit","The opening you already have","The space you can frame, plus required clearances"))),
 sec("What we offer", p('The six fireplaces on our <a href="/#compare">price list</a> are not inserts. They suit a blank wall, or a project that replaces the old fireplace. If you already have a fireplace, tell us what is there and we’ll check whether one of them could work.')),
 sec("Measure what you have", ul("Width of the opening at the front and back","Height at the front and back","Depth from front to back","The wall around the opening, including any mantel or hearth"),
   p("Take a photo of the whole wall too. It will be useful when we call.")),
 sec("If you are leaning toward an insert", p("Have the chimney inspected before you order one. A direct vent insert normally uses two liners, one to bring in air and one to carry out exhaust. The chimney must be clean, sound and large enough for both.")),
 ], "Not sure what your wall needs?", "and tell us what is there now, or choose “Help me choose” on the form.", "Ask about your fireplace"),

("what-size-gas-fireplace", "What Size Gas Fireplace Do I Need?", "What size do I need?", "Size and heat", "What size gas fireplace do you need?",
 "There are two sizes to think about: how wide the fireplace looks on the wall, and how much heat it makes. Check both.", [
 sec("Compare our six models", table(("Model","Glass, width × height","Fireplace, width × height × depth","Maximum BTU/h"),
   ("Traditional 30″","25.69 × 23.69 in.","30 × 34.63 × 14 in.","15,000"),("Traditional 36″","30.69 × 23.69 in.","35 × 34.63 × 15.75 in.","18,000"),
   ("Traditional 42″","37.69 × 23.69 in.","42 × 34.63 × 18.31 in.","22,000"),("Traditional 46″","41.69 × 23.69 in.","46 × 34.63 × 18.31 in.","22,000"),
   ("Linear 36″","30.75 × 16.75 in.","35.94 × 39.06 × 15.75 in.","17,500"),("Linear 46″","41.65 × 16.75 in.","46.94 × 39.06 × 18.31 in.","24,000")),
   p("These are planning figures, not framing sizes. Never frame or cut to them. Your installer must follow the manual for the exact model.")),
 sec("How much heat does the room need?", p("A rough starting point is 20 to 30 BTU per hour of heat for each square foot. High ceilings, large windows and poor insulation push the number up."),
   table(("Room size","Rough starting range"),("300 sq ft","6,000 to 9,000 BTU/h"),("500 sq ft","10,000 to 15,000 BTU/h"),("800 sq ft","16,000 to 24,000 BTU/h")),
   p("A fireplace delivers less heat than the gas it burns, so ask for the heat output of the exact model. If you want it as a main source of heat, ask for a proper heat loss calculation.")),
 sec("Too big can be a problem", p("A fireplace with more heat than the room needs can make it uncomfortable. If you want a wide look in a smaller room, ask how low the flame can be turned down.")),
 sec("Leave room around it", p("The finished wall needs more space than the fireplace alone. Allow for framing, clearances, the vent, and any mantel, stone or television. We check the full enclosure before confirming that a model fits.")),
 ], "Have your wall width handy?", "with the wall width, ceiling height and ZIP code, and we’ll help you narrow it down.", "Ask which size fits"),

("direct-vent-gas-fireplace", "Direct Vent, B-Vent or Vent-Free Gas Fireplace?", "Direct vent or vent-free?", "Vent types", "Direct vent, B-vent or vent-free?",
 "The vent type decides where a fireplace can go and which air it uses. The six fireplaces on our price list are direct vent.", [
 sec("How they compare", table(("Type","Where the exhaust goes","Air for the flame","Good to know"),
   ("Direct vent","Outside, through a wall or the roof","Drawn from outside","Sealed glass front. Works on many walls without a chimney."),
   ("B-vent","Outside, through the roof","Drawn from the room","Needs a vertical vent. More heat is lost up the vent."),
   ("Vent-free","Stays in the room","Drawn from the room","Adds moisture and combustion byproducts to the air. Not allowed everywhere."))),
 sec("Why we list direct vent", p("The fire is sealed off from the room. It takes its air from outside and sends its exhaust back outside, so it does not use up the air in your room.")),
 sec("Will it work on your wall?", p("An outside wall is often the simplest place, because the vent can have a short route. An inside wall may need a vent up through the roof. The route also has to keep the right distance from windows, doors and other openings."),
   p("Tell us what is on the other side of the wall and whether there is a floor above. We check the vent route before confirming a price.")),
 ], "Wondering where the vent would go?", "and describe the wall, or send the details on the form.", "Ask about your wall"),

("natural-gas-or-propane-fireplace", "Natural Gas or Propane Fireplace?", "Natural gas or propane?", "Fuel", "Natural gas or propane?",
 "Start with the fuel your home already has. If you pay a gas utility, it is probably natural gas. If you have a tank outside, it is probably propane.", [
 sec("How they compare", table(("","Natural gas","Propane"),("How it arrives","Through a utility pipe","By delivery to a tank"),("How it is priced","Usually by the therm or by volume","By the gallon"),
   ("Energy","100,000 BTU in a therm","About 91,500 BTU in a gallon"),("Plan for","Running a pipe to the fireplace","Tank space, refills and any tank rental"))),
 sec("Our fireplaces and your fuel", p("The six models on our price list are shown for natural gas. Propane needs the correct conversion kit for the exact model and a qualified installer. If your home uses propane, ask us whether the kit is available and what it costs.")),
 sec("Never run a fireplace on the wrong fuel", p("The two fuels need different burner parts and gas pressures. Using the wrong one is dangerous. Make sure your written estimate names the fuel, and check the label on the unit before it is installed.")),
 sec("No gas at the house?", p("Ask your gas utility whether it serves your address and what a new connection costs. If it does not, ask a propane supplier about a tank. Get those prices before you settle on a fireplace.")),
 ], "Not sure which fuel you have?", "and we’ll help you work it out. You can also leave the form set to “Not sure yet”.", "Ask about your fuel"),

("gas-fireplace-running-costs", "How Much Does a Gas Fireplace Cost to Run?", "What does it cost to run?", "Running costs", "What does a gas fireplace cost to run?",
 "You can estimate it from two numbers: how much gas the fireplace burns in an hour, and the price on your gas bill.", [
 sec("Work it out", ul("<strong>Natural gas:</strong> BTU per hour ÷ 100,000 × your price per therm","<strong>Propane:</strong> BTU per hour ÷ 91,500 × your price per gallon"),
   p("Use the fireplace’s gas input, which is on its label or in its manual. The answer is the cost for one hour on the highest setting.")),
 sec("Fuel used in one hour", table(("Gas input","Natural gas","Propane"),("15,000 BTU/h","0.15 therms","0.16 gallons"),("18,000 BTU/h","0.18 therms","0.20 gallons"),("24,000 BTU/h","0.24 therms","0.26 gallons"))),
 sec("An example", p("Take a fireplace that burns 18,000 BTU per hour. If natural gas costs $1.50 a therm, it costs about 27 cents an hour. If propane costs $2.50 a gallon, it costs about 49 cents an hour."),
   p("Those prices are only examples. Use the ones on your own bill, and remember that a lower flame uses less.")),
 sec("Ways to use less", ul("Choose a size that suits the room","Turn the flame down once the room is warm","Turn it off when you leave the room","Ask how the pilot light works, and whether it stays on between uses")),
 ], "Comparing models?", "and ask about the gas input and controls for the one you like.", "Ask about a model"),

("gas-fireplace-safety-and-care", "Gas Fireplace Safety and Care", "Safety and yearly care", "Safety and care", "Gas fireplace safety and care",
 "Know what to do in an emergency, have the fireplace checked every year, and keep the safety barrier in place.", [
 alert("If you smell gas", "<strong>Leave the building right away. Do not light anything, use switches or look for the leak. Once you are safely outside, call your gas company or 911.</strong>"),
 alert("If a carbon monoxide alarm sounds", "<strong>Get everyone outside to fresh air and call 911. Do not go back in until responders say it is safe.</strong> Headache, dizziness, nausea, shortness of breath and confusion can all be signs of carbon monoxide poisoning."),
 sec("Once a year", p('Have a qualified technician inspect the fireplace and its vent. The U.S. Consumer Product Safety Commission advises a yearly professional inspection for appliances that burn fuel. <a href="https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center/Carbon-Monoxide-Questions-and-Answers">Read its carbon monoxide guide</a>.')),
 sec("Turn it off and call a technician if you see", ul("Soot on the glass, logs or wall","A flame that looks different from the one in the manual","A pilot light that keeps going out","New smells, or heavy condensation on nearby windows","Cracked or loose glass")),
 sec("Every day", ul("The glass can cause serious burns, and stays hot after the fire is off. Keep the safety barrier on, and keep children and pets away.","Keep furniture, curtains and decorations outside the clearances in the manual",
   "Keep the outside vent clear of leaves, plants and snow","Fit carbon monoxide alarms on each level and near bedrooms, and test them often")),
 sec("Cleaning", p("Wait until the fireplace is off and fully cool. Use only the glass cleaner the manual recommends. Leave the burner, logs and gas parts to the technician.")),
 ], "Planning a new fireplace?", "with questions about a new installation. For an emergency, call 911 or your gas company, not us.", "Request an installed price"),
]

HEADER = ('<div class="wrap nav"><a class="logo" href="/"><i aria-hidden="true"></i>Gas Fireplace Guide</a><nav aria-label="Fireplace options">'
          '<a href="/#compare">All six prices</a><a href="/#inquiry">Request a quote</a><a href="tel:+15012988577">(501) 298-8577</a></nav></div>')

def main_part(g):
    slug, _, _, kicker, h1, intro, sections, last_h, last_p, button = g
    body = "\n".join(f'<section class="{c}"><h2>{t}</h2>{b}</section>' for c, t, b in sections)
    more = ul(*[f'<a href="/{o[0]}/">{o[2]}</a>' for o in GUIDES if o[0] != slug])
    return (f'<section class="opening"><div class="wrap"><p class="kicker">Hot Springs, Arkansas · {kicker}</p><h1>{h1}</h1><p>{intro}</p></div></section>\n'
            f'<div class="wrap">{body}\n<section class="facts"><h2>More guides</h2>{more}</section></div>\n'
            f'<section class="last"><div class="wrap"><h2>{last_h}</h2><p>Call {PHONE} {last_p}</p><a class="ask" href="/#inquiry">{button} →</a></div></section>')

TAIL = '<div class="wrap tail"><a href="/#compare">Compare all six fireplaces</a><a href="/#privacy">Privacy</a><a href="#start">Back to top ↑</a></div>'

def build():
    parts = []
    for i, g in enumerate(GUIDES, 1):
        page = f'<style>\n{CSS}\n</style><div class="gf guide" id="start">{HEADER}\n{main_part(g)}\n{TAIL}</div>'
        (OUT / f"{i:02d}-{g[0]}.html").write_text(f"<!-- wp:html -->\n{page}\n<!-- /wp:html -->\n", encoding="utf-8")
        parts.append(f'<div id="{g[0]}">{main_part(g)}</div>')
    body = HEADER + "".join(parts) + TAIL
    for g in GUIDES: body = body.replace(f'href="/{g[0]}/"', f'href="#{g[0]}"')
    body = re.sub(r'href="/(#[a-z]+)?"', lambda m: f'href="{LIVE}/{m[1] or ""}"', body)
    (OUT / "preview.html").write_text(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
        f'<title>Gas Fireplace Guide drafts</title><style>{CSS}</style></head><body><p style="margin:0;padding:8px 20px;background:#ffe9b8">Drafts, not live. All {len(GUIDES)} guides are shown one after another.</p>'
        f'<div class="gf guide" id="start">{body}</div></body></html>', encoding="utf-8")

if __name__ == "__main__":
    build()
