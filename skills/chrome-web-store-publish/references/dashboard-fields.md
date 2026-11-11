# Chrome Web Store Developer Dashboard: fields, options and limits

Each item is marked by where it came from:

- **[seen]**: copied from the live dashboard in November 2026. Exact wording.
- **[docs]**: from Chrome Web Store documentation (developer.chrome.com/docs/webstore), checked
  November 2026. Google changes these, so confirm against the live dashboard when it matters.

If the dashboard the user pastes disagrees with this file, trust the dashboard and say so.

## Contents
1. Package
2. Store listing tab: text and category
3. Store listing tab: graphic assets
4. Store listing tab: additional fields
5. Privacy tab
6. Distribution tab
7. Submitting, review and updates
8. Account

---

## 1. Package

| Item | Rule |
|---|---|
| Upload format | A `.zip` with `manifest.json` at the root [docs] |
| Maximum package size | 2 GB [docs] |
| Manifest version | New items must be Manifest V3 [docs] |
| Version | 1 to 4 dot-separated integers, each 0 to 65535, no leading zeros. Each upload must be higher than the last published version [docs] |
| Title | Comes from manifest `name`, up to 75 characters [docs] |
| Summary | Comes from manifest `description`, up to 132 characters [docs] |
| `key` / `update_url` in manifest | Remove both. The store assigns the key and serves updates [docs] |
| New publishers | Can publish up to two extensions at first (themes don't count) [docs] |

`scripts/inspect_extension.py` checks all of these.

## 2. Store listing tab: text and category

| Field | Limit / options | Notes |
|---|---|---|
| Detailed description | **16,000 characters** [seen] | Plain text. Line breaks are kept and markdown isn't rendered. Keyword stuffing is a rejection (Yellow Argon). |
| Category | One value from the list below [seen] | Required |
| Language | One primary language [docs] | Per-locale listings are possible |

### Category options [seen, exact order]

```
Productivity
Communication
Developer Tools
Education
Tools
Workflow & Planning
Lifestyle
Art & Design
Entertainment
Games
Household
Just for Fun
News & Weather
Shopping
Social Networking
Travel
Well-being
Make Chrome Yours
Accessibility
Functionality & UI
Privacy & Security
```

The dashboard groups these (productivity, lifestyle, "Make Chrome Yours"), but you choose one value.

## 3. Store listing tab: graphic assets

"Only the store icon and at least one screenshot are required." [docs]

| Slot | Size | Format | Required | Rules |
|---|---|---|---|---|
| Store icon | 128×128 [seen] | PNG [docs] | Yes | 96×96 artwork with 16px transparent padding on each side. Must work on light and dark backgrounds. No border, since the UI adds its own. An icon with no alpha is put in a frame with 12px rounded corners. [docs] |
| Screenshots | 1280×800 or 640×400 [seen] | JPEG or 24-bit PNG, **no alpha** [seen] | 1 required, up to 5 [seen] | Square corners, no padding (full bleed). Show the real user experience. 1280×800 is preferred, but the store currently shows them at 640×400, so text has to survive being halved. [docs] |
| Small promo tile | 440×280 [seen] | JPEG or 24-bit PNG, **no alpha** [seen] | No | Items without one are listed after items that have one. Can't be localized. [docs] |
| Marquee promo tile | 1400×560 [seen] | JPEG or 24-bit PNG, **no alpha** [seen] | No | Without one, the item can't be featured in the marquee. Can't be localized. [docs] |
| Global promo video | YouTube URL [seen] | — | No | |

Promo tile guidance [docs]:
- Communicate the brand rather than reusing a screenshot.
- It must still read when shrunk to half size.
- Assume a light grey page around it, so prefer saturated colour over large white areas.
- Fill the whole area with well-defined edges.
- Avoid text, or write it for the locale with the most users.
- Image review can take up to a week, and a rejected image shows the reason on the listing.

`scripts/check_images.py` checks the size and alpha of every file. `references/store-graphics.md`
explains how to make them.

## 4. Store listing tab: additional fields [seen]

| Field | Limit | Notes |
|---|---|---|
| Official URL | Choose from a list | "The pull-down for this field contains only those sites that have been verified as belonging to you" in Google Search Console. Leave it empty if no site is verified. [docs] |
| Homepage URL | 2,048 characters | Shown under Details. A GitHub repo or product site works. |
| Support URL | 2,048 characters | A GitHub issues page or support site works. |
| Mature content | On / off | Off unless the item is adult-oriented (Grey Nickel / Grey Lithium otherwise). |

## 5. Privacy tab [seen]

Dashboard intro: "The information provided in this form will be shared with the Chrome Web Store
team... accurate... will improve the review time... decrease the risk of this version being
rejected."

| Field | Limit | Notes |
|---|---|---|
| Single purpose description | **1,000 characters** | "An extension must have a single purpose that is narrow and easy-to-understand." |
| `<permission>` justification | **1,000 characters each** | One box per entry in `permissions` (for example, "storage justification"). "Remove any permission that is not needed... Requesting an unnecessary permission will result in this version being rejected." |
| Host permission justification | **1,000 characters** | "A host permission is any match pattern specified in the "permissions" and "content_scripts" fields of the extension manifest." Warning shown: "Due to the Host Permission, your extension may require an in-depth review which will delay publishing." |
| Remote code | Yes / No, plus a justification if Yes [docs] | Manifest V3 items should answer No. Fetching JSON data isn't remote code. |

### Data usage

"The content of this form will be displayed publicly on the item detail page."
Question: "What user data do you plan to collect from users now or in the future?"
These are checkboxes, so tick any that apply:

| Checkbox | Dashboard examples |
|---|---|
| Personally identifiable information | name, address, email address, age, or identification number |
| Health information | heart rate data, medical history, symptoms, diagnoses, or procedures |
| Financial and payment information | transactions, credit card numbers, credit ratings, financial statements, or payment history |
| Authentication information | passwords, credentials, security question, or personal identification number (PIN) |
| Personal communications | emails, texts, or chat messages |
| Location | region, IP address, GPS coordinates, or information about things near the user's device |
| Web history | the list of web pages a user has visited, as well as associated data such as page title and time of visit |
| User activity | network monitoring, clicks, mouse position, scroll, or keystroke logging |
| Website content | text, images, sounds, videos, or hyperlinks |

### Certifications (all three are required to publish)

```
I do not sell or transfer user data to third parties, outside of the approved use cases
I do not use or transfer user data for purposes that are unrelated to my item's single purpose
I do not use or transfer user data to determine creditworthiness or for lending purposes
```

### Privacy policy

| Field | Limit | Notes |
|---|---|---|
| Privacy policy URL* | **2,048 characters** | Required. "An extension must have a privacy policy if it collects user data." A missing or broken policy is a rejection (Purple Lithium). |

## 6. Distribution tab [seen]

### Payments (choose one)

| Option | Meaning |
|---|---|
| Free of charge | "Your item is free of charge and doesn't contain any functionality to purchase additional goods, content, services or functionality" |
| Contains in-app purchases | "Your item contains functionality to purchase items, additional features or subscriptions." Shows an "in-app purchases" badge on the item page. |

### Visibility (choose one)

| Option | Meaning |
|---|---|
| Public | "Everyone in selected countries can see it" |
| Unlisted | "Only people with the link can see it (Note: Item may still appear in web search engine results)." |
| Private | "Only trusted testers can see it." Testers are set on the settings page, and can include members of a Google Group you own or manage. |

### Regions

- **All regions** (the default to recommend)
- **All unlisted regions**
- Or tick individual countries (Albania, Algeria, American Samoa, Angola, Antigua & Barbuda, ...)

## 7. Submitting, review and updates [docs]

- **Submit for review** opens a dialog. "Publish automatically after review" is ticked by default.
  Untick it to publish by hand later. A published-on-approval item can still be switched with
  **Defer publish** in the item's menu.
- After an approved review you have **30 days** to publish a deferred item. After that it goes
  back to draft and has to be reviewed again.
- If you spot a mistake after submitting, **cancel the review**, upload a fixed package and
  resubmit, rather than waiting for a rejection.
- Most reviews take a few days, and some take a few weeks. Contact developer support if an item
  has been pending for more than three weeks.
- An in-depth review is more likely for new developers, new items, sensitive or broad
  permissions, large code changes, minified code, and items with a past rejection.
- Updates go through the same review as new items. Bump `version`, upload the new zip on the
  Package tab, update any listing or privacy answers that changed, and submit again.
- Appeals for a takedown, warning or rejected permission go through the **Appeal** button on
  the item's page. For other issues use the One Stop Support form, which can take up to three days
  to answer.

Violation codes and their fixes are in `references/rejections.md`.

## 8. Account [docs, verify]

- A one-time developer registration fee
- A verified contact email (shown to users and used by the review team)
- A trader or non-trader declaration (EU Digital Services Act). Traders must publish contact details.
- Optional: a group publisher account, for publishing as a team
- Turn on Account page notifications to get emails about review results
