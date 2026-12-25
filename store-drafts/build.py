"""Builds WordPress pages and one preview.html for the store drafts."""
import pathlib, re, sys
OUT = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(OUT.parent / "fireplace-affiliate-draft"))
from build import h, p, ul, table, btn, css

CLOSED = "The shop is not open yet, and no orders are being taken."
def about(what):
    return ("about", "About the shop", [p(what), p(CLOSED)])

STORES = [
("copper-kettle-pantry", "Copper Kettle Pantry", "#8a3b12", [
 ("home", "Useful things for the kitchen and pantry", [
  p("Containers that fit your shelves, tools you reach for every day and cookware that is simple to look after."),
  btn("Read the pantry guide", "/pantry-guide/"),
  h("Storage"), p("Measure the shelf before you choose a container, including the height you need to lift it out."),
  h("Cooking and baking"), p("Check that a pan suits your stove and fits your oven, sink and cupboard."),
  p(CLOSED)]),
 ("pantry-guide", "Set up a pantry you can keep tidy", [
  p("Take everything out, check the dates and group what is left. Then you will know what storage you need."),
  h("What to keep where"),
  table([("Food","Storage"),("White flour and sugar","Airtight container in a cool, dry place"),("Whole-grain flour","Airtight container. The fridge or freezer keeps it fresh longer."),
         ("Spices","Closed jars, away from the stove and sunlight"),("Potatoes and onions","Cool, dark and airy, kept apart from each other")]),
  h("Choosing containers"),
  ul("Square containers use shelf space better than round ones","Clear sides show when you are running low","Wide openings are easier to scoop from and clean","Write the date on the container when you refill it"),
  h("Looking after copper"),
  p("Hand wash copper and dry it straight away. Do not cook acidic foods such as tomatoes in unlined copper, because the metal can get into the food.")]),
 about("A shop for kitchen tools, pantry storage and cookware.")]),
("muddy-paw-mercantile", "Muddy Paw Mercantile", "#25594a", [
 ("home", "Gear for walks, mud and everything after", [
  p("Collars, leads, towels and home basics for dogs that like to be outside."),
  btn("Find the right fit", "/fit-guide/"),
  h("Out on a walk"), p("Start with a collar or harness that fits, then match the lead to your dog’s size and strength."),
  h("Back at the door"), p("Keep a towel, a paw brush and a washable mat where you come in."),
  p(CLOSED)]),
 ("fit-guide", "Measure your dog for a collar or harness", [
  p("Use a soft tape measure while your dog is standing. Go by the maker’s size chart, since sizes vary between brands."),
  table([("Item","Where to measure","Check the fit"),("Collar","Around the neck, where the collar sits","Two fingers should fit underneath"),
         ("Harness","Around the widest part of the chest","Snug, without rubbing behind the front legs"),("Coat","From the base of the neck to the base of the tail","Legs and tail can move freely")]),
  h("Between two sizes?"), p("Compare the adjustment range of both sizes. Choose the one that puts your dog’s measurement near the middle."),
  h("Check gear often"),
  ul("Look for frayed stitching and cracked buckles","Recheck the fit as a puppy grows","Take away toys that are breaking into pieces"),
  p("Ask your vet if your dog coughs, limps or gets sore skin when wearing a collar or harness.")]),
 about("A shop for everyday dog gear and easy-clean home basics.")]),
("jewelry-store", "Jewelry store (name on hold)", "#3d4a63", [
 ("home", "Silver jewelry for everyday wear", [
  p("Simple necklaces, earrings, rings and bracelets, with the metal and measurements easy to find."),
  btn("Learn about silver", "/silver-guide/"),
  h("Know the metal"), p("Sterling silver and silver plate can look the same in a photo. Read the description before you compare prices."),
  h("Know the size"), p("Check chain length, pendant size and ring size against something you already wear."),
  p(CLOSED)]),
 ("silver-guide", "Sterling, plated or nickel silver?", [
  p("These names sound alike but mean different things."),
  table([("Name","What it is","What to expect"),("Sterling silver","At least 92.5% silver, often marked 925","Tarnishes, and can be polished"),
         ("Silver plated","A thin layer of silver over another metal","The layer can wear away"),("Nickel silver","A copper, nickel and zinc blend with no silver","Can bother skin that reacts to nickel")]),
  h("Keep silver bright"),
  ul("Put jewelry on after lotion and perfume","Take it off before swimming or cleaning","Wipe it with a soft cloth","Store it dry in a closed bag or box"),
  h("Sensitive skin"), p("Ask what every part is made of, including clasps, ear posts and any plating.")]),
 about("A shop for silver jewelry.")]),
]

tabs, bodies = [], []
for slug, name, color, pages in STORES:
    folder = OUT / slug; folder.mkdir(exist_ok=True)
    secs = []
    for i, (pg, title, blocks) in enumerate(pages, 1):
        body = "\n\n".join(blocks)
        (folder / f"{i:02d}-{pg}.html").write_text(body + "\n", encoding="utf-8")
        prev = re.sub(r"<!--.*?-->\n?", "", body)
        prev = re.sub(r'href="/([a-z-]+)/"', rf'href="#{slug}-\1"', prev)
        secs.append(f'<section id="{slug}-{pg}"><h2 class="t">{title}</h2>{prev.replace("<h2 ","<h3 ").replace("</h2>","</h3>")}</section>')
    tabs.append(f'<a href="#{slug}">{name}</a>')
    bodies.append(f'<div id="{slug}" style="--c:{color}"><div class="s"><h1>{name}</h1></div><main>{"".join(secs)}</main></div>')
extra = """html{scroll-padding-top:12px}.s{background:var(--c);color:#fff;padding:28px 20px}.s h1{margin:0;font-family:system-ui,sans-serif;font-size:clamp(26px,5vw,38px)}
.t{font-size:clamp(28px,5vw,40px);line-height:1.12;margin:0 0 16px;text-wrap:balance}h3{font-size:23px;line-height:1.25;margin:30px 0 8px}.wp-block-button__link{background:var(--c)}"""
(OUT / "preview.html").write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Three store drafts</title><style>{css}{extra}</style></head><body><div class="d">Drafts, not live. Pick a store to jump to it.</div><header><nav>{"".join(tabs)}</nav></header>{"".join(bodies)}</body></html>', encoding="utf-8")
