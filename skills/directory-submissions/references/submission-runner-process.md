# Quick free batch run: the execution process

How to put a product that is already live onto a batch of free directories in one sitting, with browser agents filling the forms and the maker clicking submit. This worked for FreeLLM in December 2026 (15 directories attempted, 9 submitted or listed). The per-directory facts live in the "Field-tested free batch run" section of `directory-list.md`. Read that before choosing the batch.

This path skips the full readiness gate in SKILL.md (Rules 1 and 2, Step 1). It is for someone who wants listings and links for a live product today, not a flagship launch.

## 1. Check the prerequisites

Ask about anything you can't see:

- **A custom domain.** Uneed and SaaSHub reject vercel.app and similar free subdomains. Without a custom domain, move those two to "Blocked" and say why.
- **Logos.** A 1024, 512 and 256 px PNG, plus an SVG. Some forms want a square logo.
- **Screenshots.** Two or three real product screenshots, plus an OG or social image.
- **A source or demo URL.** Open source directories (LibHunt, OSS Gallery, Open Source Startups) need a public repo. Skip them for closed products.
- **The decisions only the user can make.** Ask these once, before any agent starts:
  - Which email to sign up with. Ask for it per product and never store it in the skill or the kit.
  - Free only, or are some paid options OK? Default to free only.
  - Are directory badges allowed on the product site?

## 2. Build the kit

Write one kit file in the product's own folder, using `kit-template.md`. Every agent pastes from it, so it has to be done before any browser opens. It holds:

- **Shared fields:** name, maker, website, source, docs, license, pricing, platforms, and logo and screenshot paths.
- **A tagline** under 60 characters, and **a short description** under 160 characters.
- **Tags**, and **3 to 4 alternatives to name.** AlternativeTo and SaaSHub ask for these.
- **One description per directory.** Each one opens with a different angle, because directories and AI engines down-rank copy that appears word for word in many places. Angles that worked:
  - an alternative to a named tool (AlternativeTo, SaaSHub)
  - technical depth (SourceForge, Stackshare, DevHunt)
  - the founder story (OSS Gallery, Launching Next, SideProjectors)
  - the outcome for the reader (Fazier, TinyLaunch, Startup Stash)
  - how to get started (OpenHunts)

Follow the user's copy rules:
- no em or en dashes
- no AI-sounding constructions
- round public stats down and add "+"
- end each description with the source or site link

**Scrub step.** When the kit or tracker is copied from an earlier product, remove the email, phone number and any other personal fields. The run asks for them when it needs them.

## 3. Start the tracker

Keep one CSV beside the kit with these columns:

```
#,Directory,Status,Submitted on,Listing URL,Link type,Notes
```

Use one of these statuses:
- Draft
- In progress
- Needs login
- Submitted
- Queued for review
- Scheduled (date)
- Live
- Skipped
- Blocked
- Not submitted (site error)

Put dates in YYYY-MM-DD. Record every upsell you declined in Notes, so nobody pays for it later by accident.

## 4. Run browser agents in parallel

- **One agent per directory.** Each one opens its own new tab or window in the user's browser, using browser-harness `new_tab(url)`, which never touches the user's current tab. The user keeps working in their own window.
- **The agent fills the form from the kit and stops before the final submit.** It reports what it filled, and the user clicks submit (or tells the agent to). A submission is public and can't be taken back.
- **Login walls.** At a login or signup wall, the agent stops and hands the user the direct login link. The user logs in, and the agent continues. Collect all the login links into one message, so the user logs in to everything in one pass.
- **Hard limits:**
  - never type a password
  - never read credentials from a screenshot
  - never solve a captcha
  - never enter payment details
  - never pick a paid tier unless the user approved it
- **OAuth consent is the user's.** In auto mode the agent can't click "Authorize" on GitHub or Google for a new site, and it shouldn't try another route. Collect the sign-in links and let the user sign in once in the agent's browser profile. Their sessions then carry over to every agent window.
- **One window per form.** Moving a window to the next site clears the filled form. Give each directory its own window with `new_window()`, so filled forms stay open for the user to approve. Never use `new_tab()` or `switch_tab()` while the user is working in the browser.
- **Batch the approvals.** Agents fill the forms and stop. Bring the user one table of ready forms, then send the submits after a single yes.
- **Site-side failures.** Broken OAuth or a failing form service is not something to fight. Mark it "Not submitted (site error)" or "Skipped for now", write what failed, and move on. Example: Stackshare's category picker and OSS Gallery's GitHub sign-in both failed in Dec 2026.
- **Auto-listed products.** If the product is already listed (LibHunt pulls from GitHub), suggest an edit instead of a duplicate submission.

## 5. Badges

**The "Listed on" footer.** Many free directories (see "Badge-for-listing directories" in `directory-list.md`) want their badge or a link back before they approve you. Add one "Listed on" block to the site footer and grow it as listings land, so one component holds every badge. Some directories re-check the badge and unlist you or drop to nofollow if it goes, so leave them up. Directories that do this include Postmake, SaaSDB and TheDevToolsList. Ask the user once whether this block is fine before the run starts. After that, show the diff before each badge commit or push and wait for their yes, because the commit lands on their live site.

**What the badge checks look for (2026-12).** The checkers look for one of three things:
- a plain text link to their homepage
- their badge image
- a link to your listing page on their site, such as `/product/<slug>` or `/ai/<slug>`

The third kind trips people up. Save the draft first so you learn the slug, then point the footer link at that listing page and verify. Most failed checks in the FreeLLM run were this case. Work the run in this order:
1. **Agents fill each form up to the check and stop.** They report what each site needs.
2. **Ask the user for one yes to one footer commit** with every needed badge and link. Size the badges to one shared height and leave them out of JavaScript, because the checkers read the static HTML.
3. **Push, wait until it's live, then have the agents click verify.** A first verify click sometimes doesn't register, so click once more before calling it a failure. If a checker times out loading the site, that's their crawler. Retry once later.

**Browser quirks seen in this run.**
- In a window that isn't focused, `js()` evaluate can time out. Take screenshots with `Page.captureScreenshot` and a clip instead.
- `fill_input()` typed every character twice in Helium. Check field values before submitting.
- Some sites run an AI autofill that rewrites your description, ToolListed for one. Read the final text before you submit.

**Registries and awesome lists.** These take a pull request or a CLI publish instead of a form. For an MCP server, publish to the official MCP Registry first, because Glama, LobeHub and Skills-hub.ai copy it on their own. For awesome lists, read each CONTRIBUTING file and add one line in the list's exact format. Open the PRs from the user's account only after they approve the wording, since each PR is public under their name.


Add a badge only when it earns a dofollow link (TinyLaunch, top 3 plus the badge) or the directory requires it (OpenHunts verifies it during review). Suggest the site footer or a badges section, and leave the exact placement to the user. A badge goes into the product repo, so show the diff and get a yes before you commit or push. Badges a directory verifies have to stay up until the listing is approved.

## 6. Verify and close out

- Open each live listing, check that the name, links, pricing label and category are right, and fix any mistakes. Fazier showed "Paid" on a free product.
- Check the link type: open the listing, inspect the product link, and look for `rel="nofollow"`, `ugc` or `sponsored`. Write the result in the tracker.
- Put the dates for scheduled launches and long reviews (OpenHunts takes about 8 weeks) in the tracker notes, so a later check knows what to expect.
- Update the "Field-tested free batch run" section of `directory-list.md` with anything that changed: new auth, a removed free tier, a different link type, a new directory. Stamp it with the month. This keeps the next run accurate.

## What to report to the user

At the end, give the user a short table: directory, status, link type, and what (if anything) they still need to do. Logins, clicking submit and fixing labels go first. Then list the directories to retry later and the reason for each.
