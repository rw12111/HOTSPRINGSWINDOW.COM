# Fireplace guides (drafts)

Seven guides for [gasfireplaceguide.dreamhosters.com](https://gasfireplaceguide.dreamhosters.com/). They match the design of the live 36-inch page and lead visitors to the quote form and phone number. Open `preview.html` to read them. They are not on the live site yet.

## Put them into WordPress
Create one page for each file. Open the page menu, choose **Code editor**, paste the whole file and save it as a draft.

| File | Page title | Address (slug) |
|---|---|---|
| `01-gas-fireplace-installation-hot-springs-ar.html` | Gas Fireplace Installation in Hot Springs, AR | `gas-fireplace-installation-hot-springs-ar` |
| `02-gas-insert-or-new-fireplace.html` | Gas Insert or New Gas Fireplace? | `gas-insert-or-new-fireplace` |
| `03-what-size-gas-fireplace.html` | What Size Gas Fireplace Do I Need? | `what-size-gas-fireplace` |
| `04-direct-vent-gas-fireplace.html` | Direct Vent, B-Vent or Vent-Free Gas Fireplace? | `direct-vent-gas-fireplace` |
| `05-natural-gas-or-propane-fireplace.html` | Natural Gas or Propane Fireplace? | `natural-gas-or-propane-fireplace` |
| `06-gas-fireplace-running-costs.html` | How Much Does a Gas Fireplace Cost to Run? | `gas-fireplace-running-costs` |
| `07-gas-fireplace-safety-and-care.html` | Gas Fireplace Safety and Care | `gas-fireplace-safety-and-care` |

Publish all seven together, because they link to each other. Then link to them from the home page.

## Before publishing
- Have the installer check the advice, the steps and the claims about our service.
- Install the feedback button from `../feedback-button` and send a test report.
- Check the model measurements against the live price list. They were copied on December 27, 2026.

## Change the text
Edit `build.py`, then run `python3 build.py`. If the live site's design changes, update `guide.css`.
