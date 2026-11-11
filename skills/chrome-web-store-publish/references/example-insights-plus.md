# Worked example: Insights Plus for Apify v1.0.0 (November 2026)

These are the answers given for a real first submission. Use them to match the tone, length and
level of detail. Don't copy them for another extension: every fact here came from that
extension's own manifest and code.

## Facts gathered first

- Manifest: `permissions: ["storage"]`, no `host_permissions`.
- Content scripts:
  - `https://console.apify.com/*`: one MAIN-world script at `document_start` and one isolated-world
    script at `document_idle`.
  - `https://apify.com/*` and `https://www.apify.com/*`: isolated-world scripts.
- The MAIN-world script wraps the page's `fetch`/XHR to pick up the Console's bearer token. The
  token stays in the page and is only used for a fixed list of read-only analytics endpoints.
- Network hosts: `console-backend.apify.com` (analytics, with the user's session),
  `api.apify.com` (public data) and `gist.githubusercontent.com` (one public benchmark JSON file).
- Storage: `chrome.storage.local` holds a cache (5 to 15 minute freshness, 5 MB cap), settings,
  done and snooze decisions, a log of the last 20 errors, and load timings.
- Privacy policy: `PRIVACY.md` in the repo. It still had a `[NEED: contact email]` placeholder,
  which was flagged to fix before submitting.

## Zip

`npm run release:check` produced `dist/Insights-Plus-for-Apify-1.0.0.zip`: 49 files, 326 KB. It
contained manifest, LICENSE, content/, lib/, popup/ and icons/, and no demo files or screenshots.
The zip was built from a working tree with uncommitted changes, which was pointed out so the
committed code could be brought in line with what shipped.

## Category

**Developer Tools**, because the users are developers who publish on Apify. The fallback was
Productivity.

## Detailed description (about 3,700 of 16,000 chars)

```
See which of your Apify Actors earn, lose users or fail, without opening them one by one.

Insights Plus for Apify adds three things to Apify Console Insights: any date range, every Actor in one table, and your rank among other Apify Store builders. It's made for developers who publish Actors on Apify Store.

Every Insights page gets an Original / Plus switch, so Apify's own view is one click away. Any feature you don't use can be turned off in the popup.


IN APIFY CONSOLE

• Revenue for any date range
Pick 3, 6 or 12 months, or any two dates, and group revenue by day, week or month. Click a bar to see which Actors earned it. The whole range exports as one JSON file, in the same format as Apify's monthly analytics download.

• Every Actor in one table
The Actor portfolio ranks all your Actors by revenue, with profit, paying users, failed runs, and this month's pace against last month. Actors worth fixing, repricing or promoting are flagged.

[... further feature bullets ...]


PRIVACY

The extension asks for one permission: storage.

Your Console sign-in token stays inside the Console page. A small page script uses it to make a fixed list of read-only analytics requests, the same requests the Console makes, and refuses anything else. The token is never saved.

[...]


REQUIREMENTS
• Chrome 111 or newer
• An Apify account for the Console features

OPEN SOURCE
MIT licensed. Source code, changelog and issues: <repo URL>

"Apify" is a trademark of Apify Technologies s.r.o. This extension is independent and is not affiliated with or endorsed by Apify.
```

The pattern: the reason to install in the first line, a short paragraph on what it adds, features
grouped by surface with the outcome for the user, privacy described as what happens, then
requirements, the source link and the trademark disclaimer.

## Graphics

- **Store icon:** an original mark, three slanted bars in the host platform's three brand
  colours on a cream rounded tile, drawn as 96×96 artwork inside transparent padding. It borrows
  the colours, not the logo, so it reads as related to the platform without impersonating it.
- **Screenshots (5, 1280×800):** one feature per screenshot, captured from a demo account with
  made-up names and revenue. Each one uses the same template: brand line, a headline of about 52px
  naming the outcome, one subline, and a single window with a slim browser bar showing the real
  address. The window is cropped to the feature so the UI shows at about 100% scale.
- **Small promo tile and marquee:** the brand, one headline and a framed product view on cream.
- All were rendered from one HTML file with headless Chrome at 2×, then downscaled. The first
  version of the screenshots was redone because the headline, panel and image sat on three
  slightly different left edges, the frame was nested in a second frame, and the app's sidebar
  took about a fifth of each shot. `references/store-graphics.md` section 3 lists those fixes.

## Additional fields

- Official URL: left empty, since no site was verified in Search Console.
- Homepage URL: the GitHub repo. Support URL: its issues page.
- Mature content: off. Promo video: none.

## Single purpose

```
Insights Plus for Apify adds analytics views to Apify's own websites for developers who publish Actors on Apify Store. On Apify Console Insights (console.apify.com) it shows the developer's own Actor analytics for any date range, ranks all their Actors in one table, and lists what to fix first. On public Apify Store pages (apify.com) it shows run and user stats for Actors and builder profiles, with sorting and rankings. Everything the extension does is reading and displaying Apify analytics on Apify pages.
```

## storage justification

```
chrome.storage.local keeps, on the user's computer only: (1) cached responses from Apify's analytics API, so Insights pages open quickly. The cache is treated as fresh for 5 to 15 minutes, capped at 5 MB, and can be cleared from the popup. (2) The user's settings: which features are on, chosen date ranges, views and sort order. (3) Items the user marks done or snoozes in the Today and Quality lists. (4) A log of the last 20 errors from the extension's own code and load timings, used for an optional diagnostics report the user saves themselves. Nothing is synced or sent to the developer.
```

## Host permission justification

```
The extension declares no host_permissions. Its content scripts run only on Apify's own sites:

https://console.apify.com/* : adds the Plus analytics views to Console Insights. A script in the page context reuses the Console's existing sign-in session to make a fixed list of read-only analytics requests to console-backend.apify.com, the same requests the Console makes itself. The token stays in the page, is never stored, and is sent nowhere else.

https://apify.com/* and https://www.apify.com/* : shows public run, user and ranking stats on Apify Store Actor pages and builder profiles, using Apify's public API (api.apify.com) and one public benchmark JSON file.

No other sites are accessed.
```

## Data usage

| Box | Answer | Reason |
|---|---|---|
| Personally identifiable information | No | It doesn't read names, emails or IDs. |
| Health information | No | |
| Financial and payment information | Yes | It reads Actor revenue, costs and profit. |
| Authentication information | Yes | It uses the Console sign-in token. |
| Personal communications | No | |
| Location | No | The IP address GitHub sees is incidental, and the extension never reads it. |
| Web history | No | It runs only on Apify pages and doesn't record visits. |
| User activity | Yes (recommended, the user decides) | Wrapping fetch/XHR counts as network monitoring. |
| Website content | Yes | It reads Apify page content to add stats next to it. |

All three certifications were ticked. Remote code: **No**, because the benchmark file is JSON data.

## Privacy policy URL

```
https://github.com/Devansh-365/apify-insights-plus/blob/main/PRIVACY.md
```

## Distribution

- Payments: **Free of charge**
- Visibility: **Public**. Unlisted was offered as the soft-launch option.
- Regions: **All regions**

## After publishing

The listing went live at
`https://chromewebstore.google.com/detail/insights-plus-for-apify/hompbapnjiphobkegjlcijoanjapmnhc`.
Then:
- The README's `[NEED: listing URL once published]` became an "Add to Chrome" link.
- The header links row got an "Add to Chrome" entry.
- A shields.io badge was added:
  `https://img.shields.io/chrome-web-store/v/hompbapnjiphobkegjlcijoanjapmnhc`. It was checked to
  render "v1.0.0" before committing.
- The "load unpacked" steps stayed as a secondary "From source" option.
