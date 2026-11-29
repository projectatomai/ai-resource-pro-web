# AI Resource Pro website

This is the editable static source edition of [AI Resource Pro](https://airesourcepro.com/), a Project ATOM site for hands-on AI tutorials. It includes the public landing page, four learning tracks, the searchable tutorial catalog, video listings, getting started, and about. The full articles and videos remain on the live site; this edition links to them without copying or embedding the media.

## Run locally

Use Python 3.9 or later. No package install, account, API key, database or network call is required to build or locally browse the catalog.

```sh
python3 tools/build.py
python3 tools/check-build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [localhost:8000](http://localhost:8000/). Only links to the original lessons or the live site need the internet. Search, topic, level, and format filters run in the browser. With JavaScript off, the complete tutorial listing is still visible.

Edit `content/catalog.json` for the track and lesson listings, `tools/build.py` for page structure, or `assets/site.css` and `assets/catalog.js` for styling and filters. Run the build and checks before opening a pull request. Serve `dist/` as the site root; it is set not to be indexed so previews don't compete with the live site. Remove that setting and change the references in the generator only if intentionally publishing your own independent edition.

## Scope, license, and artwork

- First-party source code and documentation in this repository are covered by the [MIT License](LICENSE).
- The three-path AIRP mark in `assets/airp-mark.svg` is rendered from the site's current first-party header logo. The mark artwork is available under [CC BY 4.0](video-templates/ARTWORK.md), outside the software license. The license grants no trademark rights; replace the mark if you are creating an unrelated site. Names of products mentioned in the catalog remain the property of their owners.
- No private backend, accounts, auth, analytics, cookies, admin components, media, user data, secret configuration, or private Git history is included. Video links and tutorial descriptions match the public catalog; linked material remains under its own terms.

## Video templates

The [video template kit](video-templates/) includes editable source for the AIRP 3D logo outro, shared film motion, original logo artwork, and a starter tutorial card.
