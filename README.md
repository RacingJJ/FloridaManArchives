# Florida Man Archives 🌀

A mobile-first, source-linked archive of unusual Florida news. It includes Florida Man and Florida Woman headlines, animal stories, odd local news, and a clearly separated fictional headline generator.

## Features
- Phone-first responsive website
- Search by headline, summary, location, or publisher
- Category filters generated from archive data
- Newest, oldest, and A–Z sorting
- Publisher/source directory
- Source links on every real story
- Separate fictional headline generator
- Hourly RSS checks from two verified publisher feeds
- Content filters that skip graphic, sexual, weapon, drug, alcohol, and other age-inappropriate stories
- Duplicate detection by canonical story URL

## Run locally
```bash
python -m http.server 8000
```
Open http://localhost:8000.

## Enable GitHub Pages
1. Open Settings → Pages in this repository.
2. Under Build and deployment, choose Deploy from a branch.
3. Select branch main and folder /(root), then save.
4. When deployment finishes, the site should be available at https://racingjj.github.io/FloridaManArchives/.

## Automatic updates
The GitHub Actions workflow runs at the start of every hour (UTC) and can also be started manually from Actions → Update Florida headlines → Run workflow.

Automated feeds:
- Florida Man Times — https://floridamantimes.com/feed.xml
- FloridaMan.com — https://floridaman.com/feed/

The importer adds new, source-linked entries, keeps existing archive entries, and avoids duplicates. It applies a conservative topic filter so stories involving graphic violence, sexual content, weapons, drugs, alcohol, or similar unsuitable subjects are not imported. If one feed is temporarily unavailable, the other feed is still checked.

The source directory also links to Flamingo Magazine, ClickOrlando, News4JAX, WPLG Local 10, and Florida Daily. These are curated places to browse; they are not currently scraped automatically. The site does not claim to contain every Florida story on the internet. Hourly checks also do not guarantee that a publisher has posted a new story.

## Editorial rules
- Real entries link to the publisher's original report or a roundup containing the story.
- Summaries are paraphrased; full articles are not copied.
- Allegations are described as allegations; people are presumed innocent unless proven otherwise.
- Fictional headlines are labelled and kept separate from real reporting.
- This is an independent fan-made project and is not affiliated with the listed publishers.
