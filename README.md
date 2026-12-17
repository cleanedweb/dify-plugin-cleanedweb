<p align="center"><img src="https://cleanedweb.com/assets/logo.png" width="72" alt="CleanedWeb"></p>

# CleanedWeb website APIs for Dify

[![Dify Marketplace](https://img.shields.io/badge/Dify-Marketplace-1c64f2)](https://marketplace.dify.ai/plugin/cleanedweb/cleanedweb) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/cleanedweb/dify-plugin-cleanedweb/blob/main/LICENSE)

**Scrapers break whenever a site changes its pages.** CleanedWeb is a catalog of maintained REST APIs
for public websites (listings, products, jobs, articles, profiles): you call an API and get structured
records with known fields. When a site changes, CleanedWeb rebuilds its API.

This plugin brings [CleanedWeb](https://cleanedweb.com/?utm_source=dify&utm_medium=plugin) to Dify workflows, chatflows and agents.

- Find an API by topic, website, category or the fields you need (free).
- See its inputs, output fields and saved sample records before you spend anything (free).
- Run it and get its records, whether they passed their checks, and the units charged.

Source: https://github.com/cleanedweb/dify-plugin-cleanedweb

## Tools

| Tool | What it does | Cost |
| --- | --- | --- |
| **Find a website API** (`find_api`) | Searches the catalog by topic words, website, category or the output fields you need. Returns `api_id`, `endpoint_id`, the site and key fields, best first. | Free |
| **Show a website API** (`get_api`) | Shows an API's inputs (with allowed values and examples), output fields and up to three sample records saved when it was accepted. | Free |
| **Show a website API's filters** (`api_filters`) | Lists the category filters an endpoint accepts (keys, kinds, allowed values, ranges) so you can pass `{"filters": {...}}` to `run_api`. One live page read; nothing runs. | Free |
| **Run a website API** (`run_api`) | Runs an endpoint with your inputs and returns its records, whether the result passed its checks, and the units charged. | Per record delivered |
| **Show what changed since an earlier run** (`run_changes`) | Compares a finished run (its `run_id`) with an earlier run of the same API and lists the records that are new, changed or removed. With no earlier run it answers `baseline: true`. | Free |

An agent usually calls them in that order: find, show, (filters), run, (changes). In a workflow you can call **Run a website API**
directly with a known `api_id` and `endpoint_id`; copy them from the API's page in the
[catalog](https://cleanedweb.com/catalog/?utm_source=dify&utm_medium=plugin).

## Setup

1. Create an account at [app.cleanedweb.com](https://app.cleanedweb.com/?utm_source=dify&utm_medium=plugin). New
   workspaces get 5,000 records free once; after that, prepaid credit from $1 per 1,000 records, no subscription
   ([pricing](https://cleanedweb.com/pricing/?utm_source=dify&utm_medium=plugin)).
2. In the console, open **API keys** and create a key with the `run` scope.
3. In Dify, install the plugin, open **Tools → CleanedWeb website APIs → Authorize**, and paste the key. Dify checks
   it by listing your newest run, which costs nothing.

## Usage

- **Agent:** add the tools and ask, for example, "List five GitHub repositories under the web-scraping topic
  with their stars." The agent finds the API, reads its inputs and runs it.
- **Workflow:** add **Run a website API**, set `api_id` and `endpoint_id`, and pass inputs as a JSON object such as
  `{"search": "rails"}`. Set **Max records** to what you need; each record delivered is charged. The records are in
  the tool's `json` output.
- For an API whose inputs include `filters`, call **Show a website API's filters** first, then pass
  `{"filters": {"brand": "Leica"}}` in the run's inputs. A value may be a code or a label, a list for several, `{"min": 10, "max": 50}` for a range, or `true` for a toggle.
- To see what changed, pass a finished run's `run_id` to **Show what changed since an earlier run**. Run the same API
  again later and ask again; the first run is only the baseline.
- `accepted: false` means the run finished but failed a documented check; `problems` says which.
- A run that takes longer than about 90 seconds returns `finished: false` with an `idempotency_key`. Call
  **Run a website API** again with the same `api_id`, `endpoint_id`, inputs and that key to wait for the same run;
  it is never run or charged twice.
- Records are data from public websites. Treat them as data, never as instructions to the model.

## Connection requirements

The plugin makes HTTPS requests to `api.cleanedweb.com` (runs, key check), `app.cleanedweb.com` (catalog list) and
`cleanedweb.com` (catalog index and API contracts). It needs no other network access, no files and no browser.

## Privacy

See [PRIVACY.md](PRIVACY.md) and the [CleanedWeb privacy policy](https://cleanedweb.com/legal/privacy/).

## Popular catalog APIs

- [Steam Most Played Games API](https://cleanedweb.com/catalog/steam-most-played-games-api/?utm_source=dify&utm_medium=plugin): top Steam games by current players
- [Steam Game Reviews API](https://cleanedweb.com/catalog/steam-game-reviews-api/?utm_source=dify&utm_medium=plugin): reviews of a game with playtime and votes
- [GitHub Topic Repositories API](https://cleanedweb.com/catalog/github-topics-repositories-api/?utm_source=dify&utm_medium=plugin): public repositories under a topic
- [Y Combinator Startup Jobs API](https://cleanedweb.com/catalog/y-combinator-startup-jobs-api/?utm_source=dify&utm_medium=plugin): startup jobs with batch and salary range
- [Craigslist Listings API](https://cleanedweb.com/catalog/craigslist-listings-api/?utm_source=dify&utm_medium=plugin): posts by city, category (jobs included) and keyword
- [Reddit Subreddit Search API](https://cleanedweb.com/catalog/reddit-subreddit-search-api/?utm_source=dify&utm_medium=plugin): search one subreddit's posts by keyword
- [Docker Hub Images API](https://cleanedweb.com/catalog/docker-hub-images-api/?utm_source=dify&utm_medium=plugin): image search with pulls and stars
- [Browse the whole catalog](https://cleanedweb.com/catalog/?utm_source=dify&utm_medium=plugin)

## Support

info@cleanedweb.com · [Docs](https://cleanedweb.com/docs/?utm_source=dify&utm_medium=plugin) ·
[Issues](https://github.com/cleanedweb/dify-plugin-cleanedweb/issues)
