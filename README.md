# Florida Man Archives 🌀

A mobile-first static website collecting strange Florida headlines. Real stories have source links and paraphrased summaries. A separate generator creates fictional headlines and labels every one as made up.

## Features

- Responsive, phone-first layout
- Search by headline, place, description, or source
- Category filters and sorting
- Source links on every real story
- Clearly separated fictional headline generator
- Scheduled RSS importer using GitHub Actions

## Run locally

Open `index.html` in a browser, or run a local static server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Enable GitHub Pages

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch **main** and folder **/(root)**, then save.
4. Wait for the Pages deployment. The site will be available at:
   `https://racingjj.github.io/FloridaManArchives/`

## Automatic updates

The workflow at `.github/workflows/update-stories.yml` runs every six hours and can also be started manually from **Actions → Update Florida headlines → Run workflow**. It imports the Florida Man Times RSS feed into `data/stories.json`.

The importer keeps matching odd-news headlines and preserves the starter archive. RSS availability and publisher feed contents can change, so check the source link for the full original report.

## Editorial rules

- Real headlines link to their publisher.
- Summaries are paraphrased, not copied as full articles.
- Allegations are described as allegations; people are presumed innocent unless proven guilty.
- Fictional headlines are explicitly labelled and never included in the real-news archive.
- This project is an independent fan-made archive and is not affiliated with Florida Man Times or any news organization.
