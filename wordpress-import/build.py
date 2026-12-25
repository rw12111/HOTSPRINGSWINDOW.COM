"""Builds one WordPress import file per site from the draft pages. Every page imports as a draft."""
import pathlib, sys
from xml.sax.saxutils import escape
sys.dont_write_bytecode = True
OUT = pathlib.Path(__file__).resolve().parent
ROOT = OUT.parent
sys.path.insert(0, str(ROOT / "fireplace-affiliate-draft"))
import build as fire
from build import h, p, ul
import importlib.util
spec = importlib.util.spec_from_file_location("stores", ROOT / "store-drafts" / "build.py")
stores = importlib.util.module_from_spec(spec); spec.loader.exec_module(stores)

CONTACT = ("contact", "Contact", [p("[FILL IN: business name, contact email and mailing address]"),
  p("[FILL IN: how soon you usually reply]")])
SHOP_PAGES = [CONTACT,
 ("shipping", "Shipping", [
  h("Where we ship"), p("[FILL IN: countries or states]"),
  h("Cost and timing"), p("[FILL IN: shipping cost, packing time and delivery time, confirmed with the supplier]"),
  h("Lost or damaged orders"), p("[FILL IN: who to contact, what to send and what you will do]")]),
 ("returns", "Returns", [
  h("Return window"), p("[FILL IN: number of days, counted from delivery]"),
  h("Condition and exceptions"), p("[FILL IN: condition required and any items that cannot be returned]"),
  h("Return postage and refunds"), p("[FILL IN: who pays return postage and how long refunds take]"),
  h("Wrong or faulty items"), p("[FILL IN: how you put these right]")])]

def wxr(name, pages):
    items = []
    for n, (slug, title, blocks) in enumerate(pages, 1):
        body = "\n\n".join(blocks)
        assert "]]>" not in body
        items.append(f"""<item><title>{escape(title)}</title><dc:creator>draft</dc:creator><content:encoded><![CDATA[{body}]]></content:encoded><excerpt:encoded><![CDATA[]]></excerpt:encoded>
<wp:post_id>{9000+n}</wp:post_id><wp:post_date>2026-12-25 12:00:00</wp:post_date><wp:comment_status>closed</wp:comment_status><wp:ping_status>closed</wp:ping_status><wp:post_name>{slug}</wp:post_name><wp:status>draft</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>{n}</wp:menu_order><wp:post_type>page</wp:post_type><wp:post_password></wp:post_password><wp:is_sticky>0</wp:is_sticky></item>""")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>{escape(name)}</title><link>https://example.com</link><description></description><language>en-US</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>https://example.com</wp:base_site_url><wp:base_blog_url>https://example.com</wp:base_blog_url>
{chr(10).join(items)}
</channel></rss>
"""
sites = [("gas-fireplace-guide", fire.SITE, fire.PAGES + [CONTACT])]
sites += [(slug, name, pages + SHOP_PAGES) for slug, name, _, pages in stores.STORES]
for slug, name, pages in sites:
    (OUT / f"{slug}.xml").write_text(wxr(name, pages), encoding="utf-8")
    print(slug, len(pages), "pages")
