# Changelog

## Unreleased

- Show a website API's filters (`api_filters`): lists an endpoint's category filters (keys, kinds, allowed values, ranges) for free, so `run_api` can be given `{"filters": {...}}`.
- Show what changed since an earlier run (`run_changes`): the records that are new, changed or removed between a finished run and an earlier run of the same API, for free.
- Requires the `cleanedweb` Python client 0.4.0 or later (`>=0.4.0,<0.5.0`).

## 0.1.0 (2026-11-23)

- First release: Find a website API, Show a website API and Run a website API, on the `cleanedweb` Python client.
