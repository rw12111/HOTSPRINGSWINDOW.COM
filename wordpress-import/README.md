# Load a site into WordPress

One file per site. Every page arrives as a **draft**, so visitors see nothing until you publish.
Use a brand new WordPress site. Do not load these into Hot Springs Window, Apparel & Corsets or a Bargain Bin site.

1. In DreamHost, add a new site with WordPress. Use its free `dreamhosters.com` address if you do not want to buy a domain.
2. In that site's dashboard, set the name under **Settings > General**.
3. Under **Settings > Permalinks**, choose **Post name** and save. The page links need this.
4. Go to **Tools > Import > WordPress**, choose **Install Now**, then **Run Importer**.
5. Choose the file for that site, upload it and assign the pages to your own user.
6. Under **Pages**, replace every `[FILL IN: ...]`, then check and publish the pages you want.
7. Under **Settings > Reading**, choose a static page and pick the home page.
8. Delete the "Sample Page" that WordPress adds by itself. It is public from the start.

WordPress makes its own Privacy Policy draft. Edit that one to match how the site really works.

For Gas Fireplace Guide, join the stores' referral programs and swap in your links before launch.
For the three shops, keep them unpublished until the supplier, costs, seller and payments are settled.

Rebuild after a text change: `python3 wordpress-import/build.py`
