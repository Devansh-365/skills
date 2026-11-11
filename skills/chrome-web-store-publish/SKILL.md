---
name: chrome-web-store-publish
description: >
  Takes a Chrome extension from code to a live Chrome Web Store listing, and through updates and
  rejections. Builds and checks the upload zip, then writes paste-ready answers for every Developer
  Dashboard field, checked against the manifest and code: store listing (description, category,
  icon, screenshots, promo tiles, URLs), Privacy tab (single purpose, permission and host
  permission justifications, data usage, certifications, privacy policy, remote code) and
  Distribution tab. After approval, adds the store link and badge to the README. Use this whenever
  someone is uploading, submitting, publishing or updating a Chrome or Manifest V3 extension,
  pastes text or a screenshot from the Chrome Web Store dashboard, asks "what do I fill here",
  needs a store description, permission justification or store graphics, got a rejection such as
  "Purple Potassium" or "Blue Argon", or just published and wants the listing linked, even if they
  never say "skill".
---

# Publish a Chrome extension to the Chrome Web Store

The dashboard is a long form split across tabs. Reviewers compare every answer against the
uploaded code. A mismatch, such as an undeclared data type, an unjustified permission or a vague
single purpose, is the usual reason a submission is rejected or held for an in-depth review. So
every answer here comes from reading the extension, not from guessing what it probably does.

Files in this skill (paths are relative to this file's folder):

| File | Read it when |
|---|---|
| `references/dashboard-fields.md` | Before answering any dashboard field. It lists every field, option and limit. |
| `references/store-graphics.md` | When making the icon, screenshots or promo tiles. |
| `references/rejections.md` | When the user has a rejection email or violation code. |
| `references/example-insights-plus.md` | For a full set of answers submitted for a real extension. Use it as a model for tone and detail, never as text to copy. |
| `scripts/inspect_extension.py` | Step 1 and step 2: it prints manifest and code facts and checks the zip. |
| `scripts/check_images.py` | Step 4: it checks every image's size and alpha, and `--fix` flattens transparency. |
| `scripts/render_html.sh` | Step 4: it renders an HTML design to an exact-size PNG. |

In the commands below, `<skill>` means this skill's folder. The scripts need only Python 3.8+
(standard library) and bash. `render_html.sh` also needs Chrome,
plus `sips` (macOS) or ImageMagick.

## 0. Work out where the user is

Users arrive at different points. Start from theirs rather than from the top:

- **First submission:** steps 1 to 7 in order.
- **One field** (they pasted a section of the dashboard): read the extension (step 1), then answer
  only that section, in dashboard order.
- **An update:** step 1, a version bump, step 2, then only the answers that changed (new
  permissions, new hosts, new data use, new screenshots), then the checklist in step 7.
- **A rejection:** read `references/rejections.md`, find the cause in the code or listing, fix it,
  and resubmit (step 8).
- **Just published:** step 7.

## 1. Read the extension first

Run the inspector on the source folder. It prints the facts each answer depends on and flags
problems:

```bash
python3 <skill>/scripts/inspect_extension.py <extension-folder>
```

It reports:
- **Manifest:** `name` (the store title, 75 characters at most), `description` (the summary, 132
  at most), `version`, permissions, host patterns, every content script's `matches` and `world`,
  `web_accessible_resources` and `externally_connectable`.
- **Code:** the hosts the code contacts, `fetch`/XHR/WebSocket use, remote-code patterns, the
  `chrome.*` APIs it calls compared with the permissions it declares, and page patching such as
  wrapped `fetch` or XHR.
- **Privacy policy:** placeholders such as `[NEED: ...]` or `TODO` in `PRIVACY*` files.

The script only finds candidates, so read the flagged code yourself. In particular, check:

- What each network host receives, and how. Is it the user's data, a token, or only a request
  for public data? User data sent over plain HTTP, or put in a URL query string or a header, is
  a Purple Copper risk; recommend HTTPS with the data in the request body.
- What the code reads from pages. Wrapping `fetch` or XHR counts as network monitoring, and so
  does reading tokens or cookies. A key listener on the extension's own search box doesn't count;
  one that reads what the user types into the site does.
- What it stores (`chrome.storage`, IndexedDB, `localStorage`), for how long, and whether the user
  can clear it.
- Remote code. Downloaded JSON or other data isn't remote code, but `eval` or `import()` of
  fetched text is.

If something can't be verified from the code, say so in the answer instead of making a confident
claim. Reviewers read the code.

## 2. Build and check the upload zip

- Use the project's own build or release script if it has one (look in `package.json` scripts,
  a `Makefile` or `scripts/`). Run its tests and checks first.
- Otherwise zip the folder's **contents**, so that `manifest.json` sits at the zip root. Include
  only what the extension loads: the manifest, scripts, CSS, HTML, icons, `_locales` and LICENSE.
- Check the result:

  ```bash
  python3 <skill>/scripts/inspect_extension.py <the.zip> --last-version <live version, if any>
  ```

  Fix every error. Then go through the warnings. Unused permissions, files the manifest points to
  that are missing, and test, demo or config files in the zip all cause rejections or leaks.
- Each upload needs a version higher than the one live on the store.
- If the zip was built from a working tree with uncommitted changes, tell the user, so that what
  ships matches what's committed.

Report the zip's absolute path, version, file count and size.

## 3. Store listing: text

Give each answer in a fenced code block so it can be pasted, and give its character count against
the limit when it's anywhere near it. Keep explanations outside the code block.

- **Detailed description (16,000 characters, plain text).** Markdown isn't rendered, so use line
  breaks, ALL-CAPS section labels and `•` bullets.
  - Put the reason to install in the first two lines, because that's what shows before "Read
    more".
  - Then list the features, each with what it does for the user.
  - Then describe privacy as what actually happens.
  - End with requirements, a source or support link, and a "not affiliated with" line if the
    extension is built on another company's product.
  - Load a copywriting skill for this field if one is available.
  - Don't invent users, ratings or testimonials. Don't repeat keywords or list brand names to
    rank, because that's a Yellow Argon rejection.
- **Category.** Choose one value from the list in `dashboard-fields.md`. Pick by who uses it and
  what for: a tool for developers on a platform is "Developer Tools". Give a one-line reason and
  a fallback.

## 4. Store listing: graphics

Read `references/store-graphics.md` before making anything. The essentials:

- The **store icon** (128×128 PNG, 96×96 artwork with transparent padding) and **at least one
  screenshot** (1280×800 or 640×400) are required. The small promo tile (440×280) and marquee
  (1400×560) are optional, but they affect placement.
- Screenshots and tiles must not have an alpha channel.
- Use demo or mock data, never the user's real account. Don't use another company's logo as the
  icon, even for an extension built on that company's product. Make an original mark that
  borrows its colours instead.
- Before handing graphics over, check them:

  ```bash
  python3 <skill>/scripts/check_images.py <graphics-folder>
  ```

  To fix transparency, add `--fix <out-folder>`, plus `--background "#rrggbb"` to match the
  design (the default is white). It flattens alpha with no other tools needed and copies the
  files that already pass, so the out-folder is a complete set. A wrong size is never stretched:
  re-export it at the right size. Then look at each screenshot at half size, which is how the
  store shows it.

## 5. Store listing: additional fields

- **Official URL:** leave it empty unless the user has a site verified in Google Search Console.
  The pull-down lists only verified sites.
- **Homepage URL and Support URL** (2,048 characters each): the repo or product site, and an
  issues page or support address.
- **Mature content:** off unless the item really is adult-oriented.
- **Promo video:** a YouTube URL, or leave it empty.

## 6. Privacy tab

- **Single purpose (1,000 characters).** State one narrow purpose in one or two sentences, then
  say how each surface serves it. If features seem unrelated, find the common job they do (for
  example, "reading and displaying X's analytics on X's pages"). Listing unrelated features as
  separate purposes invites a Red Magnesium rejection.
- **One justification per permission (1,000 characters each).** For each permission, say what the
  extension stores or does with it, where, for how long, and what the user can clear. Remove any
  permission the code doesn't need, because an unneeded permission is a Purple Potassium
  rejection.
- **Host permission justification (1,000 characters).** This covers `host_permissions` and every
  `content_scripts` match.
  - Name each pattern and say why it's needed.
  - List the hosts that receive network requests and what is sent to each.
  - If a script runs in the page's MAIN world, say what it does there.
  - `<all_urls>` and `*://*/*` trigger an in-depth review. Recommend narrower matches before
    submitting if they would work.
- **Data usage checkboxes.** These are shown publicly on the listing.
  - Tick a type if the code reads, uses or sends that kind of data, even if the data stays on the
    device or goes only to the site's own servers. Under-declaring risks rejection, while
    over-declaring only changes the public label.
  - Present the boxes as a table with Yes or No and a one-line reason each.
  - Ask the user to decide only the borderline ones, with your recommendation. Wrapping `fetch`
    is an example: it counts as "User activity" (network monitoring).
- **Certifications.** All three must be ticked to publish. Check that the privacy policy actually
  supports them before saying "tick all three".
- **Privacy policy URL (2,048 characters).** Required if any data box is ticked. It must be a
  public page that opens without a login; a GitHub `blob/main/PRIVACY.md` link works. Make sure
  it's pushed and has no placeholders.
- **Remote code.** "No" unless the code runs code it downloads. If the answer is "Yes", Manifest
  V3 review will very likely reject it (Blue Argon), so flag that.

## 7. Distribution tab, submit, and after publishing

**Distribution.**
- **Payments:** "Free of charge" unless the extension sells something. "Contains in-app purchases"
  adds a badge to the listing.
- **Visibility:**
  - Public for a launch.
  - Unlisted for a soft launch: only people with the link can install it, and it can go Public
    later without another review.
  - Private only for internal testing, since it needs trusted testers or a Google Group.
- **Regions:** all regions, unless there's a legal or product reason not to.

**Account items** (one-time, outside the item form). Mention these if the user seems new to the
dashboard: the registration fee, a verified contact email, and the EU trader or non-trader
declaration. These come from the docs, not from the live dashboard, so tell the user to confirm
them there.

**Before the user clicks Submit for review,** run this checklist and report anything that fails:
1. `inspect_extension.py` on the final zip shows no errors, and its version is higher than the
   live one.
2. Every permission has a justification, and none is unused.
3. The data usage boxes match what step 1 found.
4. The privacy policy URL opens publicly and has no placeholders.
5. The description claims nothing the code doesn't do.
6. `check_images.py` passes, and no screenshot shows real personal or account data.
7. If a feature needs a login, the reviewer has test instructions in the dashboard's notes.

In the submit dialog, "Publish automatically after review" is ticked by default. Untick it if the
user wants to choose the launch moment. An approved item then waits up to 30 days. Most reviews
take a few days, and some take a few weeks.

**After it's live.** The listing URL looks like
`https://chromewebstore.google.com/detail/<slug>/<32-letter item ID>`. Offer to:
- Replace install placeholders in the README and docs with the link. Turn "load unpacked"
  install steps into a secondary "from source" option.
- Add a badge that shows the live version:
  `[![Chrome Web Store](https://img.shields.io/chrome-web-store/v/<item-id>)](<listing URL>)`.
  Check that it loads before committing.
- Put the item ID and the live version in the release notes or CHANGELOG, so the next update
  knows which version it has to beat.

## 8. Rejections and updates

- **A rejection:** look the code up in `references/rejections.md`. Point to the exact file,
  manifest entry or listing line that caused it, and fix the cause rather than rewording the
  justification. Then bump the version, rebuild, re-run step 2, and resubmit. Appeal only when
  the reviewer was wrong, and name the code that uses the permission.
- **An update:** bump the version, rebuild, then answer again only the fields that changed. A new
  permission or host needs a new justification and may bring an in-depth review, so say so
  before the user submits.

## How to answer

The user is filling in a form. Answer field by field, in dashboard order, with paste-ready blocks.
Give a recommendation, not a survey of options. When a choice really belongs to the user (a
borderline data box, Public or Unlisted, which contact email to use), ask once at the end with
your recommendation. Never fill in a value you don't have, such as a contact email or a verified
site. Mark it `[NEED: ...]` and list it at the end.
