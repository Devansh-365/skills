# Directory List — Full Reference

Canonical list of directories organized by tier. DR values are approximate and drift over time — verify via Ahrefs or Moz before building a plan around them.

**Column legend:**
- **DR** — Domain Rating (Ahrefs). Higher = more link equity passed.
- **Dofollow** — Whether the backlink passes SEO value. Nofollow listings still matter for referral traffic and brand signals.
- **Cost** — Free unless noted.

**Contents**
1. Field-tested free batch run: 15 directories we actually submitted to, with outcomes
2. Badge-for-listing directories: 40 free-with-badge directories and their paid upgrades
3. Developer, MCP and agent registries: free registries, plus pending, dead and unchecked ones
4. GitHub awesome lists: merged, pending and strict lists
5. Tiers 1 to 7: the broad catalog (older estimates; the sections above win when they disagree)
6. Verification: how to check a link is dofollow
7. Liveness check (2026-12-17): renamed, moved, down and unchecked entries
8. Field-tested run 3 (2026-12-17): 12 open source and badge directories, with outcomes

---

## Field-tested free batch run (verified 2026-12)

What actually happened when one open source developer tool (FreeLLM) went through 15 free directories in December 2026, with browser agents filling forms and the maker clicking submit. 15 attempted: 9 submitted or listed, 6 blocked or skipped. Free tiers, auth and link types change, so treat every row as "last seen" and recheck it on the next run. When a row here disagrees with the tier tables below, this section wins, and the tier row should be corrected.

### Submitted or listed (9)

| Directory | Submit URL | Auth | Free tier | Link type | Review time | Gotchas | Last outcome | Verified |
|---|---|---|---|---|---|---|---|---|
| DevHunt | devhunt.org (Submit your tool) | GitHub | Free listing | Nofollow | Long free queue (about 9,500 ahead) | $19 launch week upsell | Listed in free queue | 2026-12 |
| LibHunt | libhunt.com | GitHub | Auto-listed | n/a | n/a | Lists repos from GitHub on its own; submit an edit to fix description and tags | Live, edit pending | 2026-12 |
| Fazier | fazier.com (Launch) | Account | Free Basic | Not checked | Launch date about a month out | Pricing label showed Paid by mistake; fix in My Products > Edit | Launch scheduled | 2026-12 |
| TinyLaunch | tinylaunch.com/submit | Account | Free Standard | Dofollow only with badge + top 3 | Launch date weeks out, then review | Badge goes on the product site | Launch scheduled | 2026-12 |
| SideProjectors | sideprojectors.com/project/new | Account | Free | Nofollow | 2 to 3 business days | Pick "showcase", not "for sale" | Queued | 2026-12 |
| AlternativeTo | alternativeto.net/manage-item/ | Account | Free queue | Nofollow | Queue | Name may be taken: add a descriptor. Name 3 to 4 alternatives. Decline $25 priority | Queued | 2026-12 |
| OpenHunts | openhunts.com/submit | Account | Free queue | Not checked | About 8 weeks | Requires their badge on your site and verifies it; keep it up | Queued | 2026-12 |
| Launching Next | launchingnext.com/submit/ | Form | Free | Not checked | Editorial | The story matters; decline $99 upgrade | Submitted | 2026-12 |
| Open Source Startups | site form | None | Free | Not checked | Review | Open source products only | Queued | 2026-12 |

### Blocked or skipped (6)

| Directory | Why | What would unblock it | Verified |
|---|---|---|---|
| Stackshare | Form filled, but their category service failed 8 times | Retry Submit manually later; the form itself works | 2026-12 |
| SourceForge | Needs a SourceForge username and password (no GitHub login) | The maker logs in, then use the GitHub import | 2026-12 |
| SaaSHub | Wants a human to submit; rejects vercel.app subdomains | A custom domain, submitted by the maker | 2026-12 |
| Uneed | Rejects vercel.app URLs; needs Google login | A custom domain | 2026-12 |
| CodeHype | Accepts the form and badge check, then rejects subdomains in review ("Subdomains are not eligible") | A custom domain | 2026-12 |
| Tiny Startups (tinystartups.com) | Free submit returns HTTP 422: "Sites on free hosting subdomains (netlify.app, vercel.app, and similar) can't be listed" | A custom domain | 2026-12 |
| OSS Gallery | GitHub sign-in broken on their side | Retry later | 2026-12 |
| Startup Stash | Free option removed; cheapest is a $19 editor review | Only if the user approves paying | 2026-12 |

Product Hunt and Peerlist were launched separately before this run; use the Product Hunt section of SKILL.md for those.

---

## Badge-for-listing directories (checked 2026-12)

Found by studying a competitor's "Listed on" footer (a social data API for developers and agents, Dec 2026). Nearly every one gives a free listing if your site shows their badge or a link back, so one "Listed on" block in your footer unlocks all of them at once. The competitor had 17 of these 40 live within about three weeks, all on free tiers; the rest were still in free queues. Terms come from each site's own submit or pricing page on 2026-12-17. "Unverified" means the terms sit behind a login or the site blocked automated reading, so check them when the page opens.

Things to know before using this list:
- **Keep the badges up.** Several directories re-check and unlist you or drop to nofollow when the badge goes (Postmake, SaaSDB, TheDevToolsList, IndieLaunch, AI Launch Space).
- **Some need a minimum domain rating or age:** Turbo0 wants DR above 10, DiscoverNewTools DR 1+, SeeWhatNewAI DR above 0, Allinai a domain at least 6 months old. A brand new domain will bounce off these.
- **Networks share one template and one login:** AcidTools, GoodAITools and AI Tech Viral; LaunchClash and MyLaunchStash; EarlyHunt and Uno Directory. Submitting to one makes the sisters quick.
- **Paid tiers mostly buy speed:** skipping the queue costs about $5 to $50. Prices marked "rising" go up as spots sell.

**Field-tested 2026-12 (FreeLLM, 22 of 33 submitted in one run):**
- **A plain text link in the footer passed:** TheDevToolsList, SeeWhatNewAI, ListYourIdea, DoForAI, ShowMeBest, AITop10, ToolPilot, AIMonstr (link must use www.aimonstr.com), Allinai (anchor "All in AI Tools").
- **Their badge image was required:** SaaSDB, Postmake, IndieLaunch, AI Launch Space, Lift-Off, Startup Fame, DiscoverNewTools, LaunchBuck, CodeHype. Put badges in the static HTML at one shared height; checkers can't see badges added by JavaScript.
- **The link must point at your listing page on their site, not their homepage:** Trustiner, GoodAITools, LaunchClash and MyLaunchStash (`/product/<slug>` or `/ai/<slug>`), and likely AcidTools and AI Tech Viral, which run the same software. Save the draft first to learn the slug, update the footer link, then verify.
- **Dead ends:** Twelve Tools allows 3 free listings per domain, and vercel.app is used up. EarlyHunt's free queue was full for 72+ weeks. ToolsApp wants a link to an unrelated site. SaaSDB's checker timed out loading the site twice.
- **Subdomains rejected:** CodeHype rejected FreeLLM in review because it lives on a vercel.app subdomain, even after taking the badge and booking a launch week. Skip CodeHype, Tiny Startups, Uneed and SaaSHub for any product without its own root domain. Also blocked on a subdomain (research, 2026-12): OpenAlternative ("use the product's own website on a custom domain"), SaaSCity (custom domain in its terms), and DR minimums at DevHub, Toolfio and SaaSFame.
- **Slow lanes:** CodeHype's free week was booked 6 months out (moot on a subdomain, see above), and ListYourIdea's 2 months out. LaunchBuck and DiscoverNewTools go live about a month after the badge check.
- **Form quirks:** AITop10 rejects punctuation in the title. IndieLaunch needs 100+ words and 3+ features. Startup Fame caps the tagline at 50 characters and shows the contact email publicly if you add links. ToolListed's AI autofill rewrites your description.

| Directory | Type | Free terms | Cheapest paid | Notes | Checked |
|---|---|---|---|---|---|
| Twelve Tools (twelve.tools) | SaaS directory | Free with backlink on homepage or footer; 1 dofollow link; review in 72h | $36 one-time (3 dofollow links, no backlink) | Free cap is 3 listings per domain; vercel.app was already at 27, so free needs a custom domain (tested 2026-12) | 2026-12 |
| Dang.ai | AI directory | Free with crawlable backlink; review up to 4 weeks | $49 one-time (no backlink, about 4 days) | | 2026-12 |
| ToolPilot (toolpilot.ai) | AI directory and reviews | Free with badge or backlink; up to 90 days | $99 one-time priority (price from a 2024 image, recheck) | Jotform; wants a 500x500 JPG logo with background. Submitted free, confirmed (tested 2026-12) | 2026-12 |
| AgentHunter (agenthunter.io) | Agent directory | Free with backlink; nofollow; about 14 days | $79 one-time (permanent dofollow, 72h) | | 2026-12 |
| AITop10 (aitop10.tools) | AI directory | Free with backlink, checked before review; 48h to 2 weeks | $6.90 one-time (about 12 dofollow links across languages) | Title must be letters, numbers, spaces and hyphens only. Form clears with no confirmation (tested 2026-12) | 2026-12 |
| Allinai (allinai.tools) | AI directory | Free with homepage link; domain 6+ months old; up to 90 days | $49 per site | Free submit needs a sign-in. Wants anchor "All in AI Tools" with title "All The Best AI Tools". Submitted, confirmed (tested 2026-12) | 2026-12 |
| LaunchBuck (launchbuck.com) | Launch platform | Free once badge is verified; live 30 days after; dofollow while badge stays | $19 for 7 days highlight | Text link fails; needs its badge, then dashboard "Verify badge" flips nofollow to dofollow. Live 30 days later (tested 2026-12) | 2026-12 |
| IndieLaunch (indielaunch.dev) | Launch platform | Free with badge; dofollow while badge stays (checked weekly); about 1 week | $4.99 one-time (rising as spots sell) | Needs its badge image; form needs 100+ word description and 3+ features (tested 2026-12) | 2026-12 |
| CodeHype (codehype.ai) | Launch platform | Free launch, 14-day queue, badge for dofollow | $15 one-time (pick date, permanent dofollow) | Root domains only: rejects subdomains such as vercel.app in review, after the badge check, so skip it without a custom domain. Needs its badge for the free launch; free week was booked 6 months out. Signup also subscribes you to their newsletter (tested 2026-12) | 2026-12 |
| ShowMeBest.ai | AI directory | Free with partner footer link; 72h to 4 weeks; dofollow | $9.99 one-time | Only 10 free slots a day; footer text link passed (tested 2026-12) | 2026-12 |
| AI Launch Space (ailaunch.space) | AI launch platform | Free Standard with badge (re-checked); about 2 weeks; dofollow while badge stays | $4.99 per launch | Needs its badge image as plain HTML on the homepage, never nofollow; declined $4.99 go-live-now (tested 2026-12) | 2026-12 |
| AIMonstr (aimonstr.com) | AI directory | Free with homepage link; auto-onboards in 72h | Unverified | Link must use https://www.aimonstr.com (www). Text link passed (tested 2026-12) | 2026-12 |
| DoForAI (doforai.tools) | AI directory | Free with badge or link; within 7 days | $19 one-time (24h, dofollow, no backlink) | Pro $19 is preselected; switch to Free. Text link passed (tested 2026-12) | 2026-12 |
| Right AI (right-ai.com) | AI directory | Free only, link back required; manual review, may not publish | No paid tier | | 2026-12 |
| AI Hustle (aihustle.tools) | AI directory and newsletter | Free only, homepage or footer backlink required | No paid tier | Looked dormant since Aug 2026 | 2026-12 |
| Agent Skills Hub (agentskillshub.dev) | Agent skills and MCP directory | Free queue 45+ days; needs a public GitHub repo plus backlink or README badge | $29 for 30 days on homepage (paid links are nofollow) | Skip for closed source | 2026-12 |
| ToolsApp (toolsapp.cc) | AI directory | Free with homepage link; 72h | Unverified | Skip: its link-back must point to an unrelated sister site (describepicture.cc) (tested 2026-12) | 2026-12 |
| Trustiner (trustiner.com) | SaaS directory | Unverified (login wall) | Unverified (ad slots) | Same software as GoodAITools, LaunchClash, MyLaunchStash: link must point to trustiner.com/product/<slug>, not the homepage (tested 2026-12) | 2026-12 |
| ListYourIdea (listyouridea.com) | Weekly launch platform | Free with badge; 18 free slots per Monday batch | $9 one-time (skip queue, 3 dofollow links) | Text link passed the badge check; booked about 2 months out (tested 2026-12) | 2026-12 |
| ToolListed (toollisted.com) | AI directory | Free queue with backlink; "no backlink means 6+ months" | $9.90 one-time | Link verify triggers their AI autofill, which rewrites your description with em dashes; recheck before submit. GitHub login broken, Google works (tested 2026-12) | 2026-12 |
| Thank John (thankjohn.com) | AI directory | Free only, backlink required; about 2 days | No paid tier shown | Text link passed after the link verify step (tested 2026-12) | 2026-12 |
| FindYourAgent (findyouragent.ai) | Agent directory | Free; paid submissions reviewed first | $19 one-time fast track | Paid links are rel=sponsored | 2026-12 |
| EarlyHunt (earlyhunt.com) | Weekly launch platform | Free with badge; nofollow unless top 3 of the week | $29 one-time (dofollow, no badge) | Free queue full 72+ weeks out (2026-12); only $29 gets a date. Description needs 200+ words | 2026-12 |
| SeeWhatNewAI (seewhatnewai.com) | AI directory | Free queue or free with verified link back (1 to 5 days); needs DR above 0 | $10 one-time (dofollow, 6 months featured) | Pick the free Backlink plan; plain text link (even nofollow) passes (tested 2026-12) | 2026-12 |
| AcidTools (acidtools.com) | AI directory | Unverified (Google login); third parties say free and dofollow | Unverified | Same network as GoodAITools and AI Tech Viral | 2026-12 |
| GoodAITools (goodaitools.com) | AI directory | Unverified (login); third parties say conditional free | Unverified | Link must point to goodaitools.com/ai/<slug>, not the homepage (tested 2026-12) | 2026-12 |
| AI Tech Viral (aitechviral.com) | AI directory | Unverified (login) | Unverified | Same network as AcidTools | 2026-12 |
| ToolDirs (tooldirs.com) | SaaS directory | Free with dofollow footer link plus badge; about 2 days | $9.99 one-time lifetime | Submit needs a sign-in at the last step (tested 2026-12) | 2026-12 |
| Uno Directory (uno.directory) | SaaS and AI directory | Free; live after badge is verified | $29 one-time (no badge) | Wants link text "Listed on uno directory"; needs sign-in (tested 2026-12) | 2026-12 |
| TheDevToolsList (thedevtoolslist.com) | Dev tools directory | Free with dofollow badge; removed if no badge within 21 days | $19 one-time (3 dofollow links, no badge) | Text link passed and listing went live instantly (tested 2026-12) | 2026-12 |
| Postmake (postmake.io) | Business and dev tools directory | Free "Badge" tier; listing removed if badge goes | $49 one-time | Needs its badge image; 2-field badge form (tested 2026-12) | 2026-12 |
| SaaSDB (saasdb.net) | SaaS directory | Free with badge (checked twice a month); live within 14 days | $6 one-time express | Needs its badge image; its checker timed out loading a slow site twice (tested 2026-12) | 2026-12 |
| DiscoverNewTools (discovernewtools.com) | Launch platform | Free with badge plus backlink; DR 1+; up to 30 days | $9.90 per launch | Premium $9.9 preselected; free launch needs its badge, then dated about a month out (tested 2026-12) | 2026-12 |
| LaunchClash (launchclash.com) | Launch directory | Unverified (Google login) | Unverified | Link must point to launchclash.com/product/<slug> (tested 2026-12) | 2026-12 |
| MyLaunchStash (mylaunchstash.com) | Launch directory | Unverified (Google login) | Unverified | Link must point to mylaunchstash.com/product/<slug>; separate login from LaunchClash (tested 2026-12) | 2026-12 |
| WhatsTheBigData (whatsthebigdata.com) | AI tools directory | Submit form shows no fee; manual review 2 to 3 business days | None found | No login, no link-back, 2 to 3 business days (tested 2026-12) | 2026-12 |
| Lift-Off (lift-off.sh) | Daily launch platform | Free with badge; dofollow only for the top 5 of the day | 9 EUR one-time | Needs its badge image; verify then a dated launch (tested 2026-12) | 2026-12 |
| Turbo0 (turbo0.com) | SaaS directory | Free with backlink; needs DR above 10; up to 2 weeks | $29.90 one-time | | 2026-12 |
| AI Agents Directory (aiagentsdirectory.com) | Agent directory | Free forever with badge; nofollow | $19 fast track (still nofollow); dofollow from $49 | | 2026-12 |
| Startup Fame (startupfa.me) | Startup directory and launch | Free with homepage badge, bot-checked within 7 days (third-party data) | $19 per month | Needs its badge; tagline max 50 chars; adding links shows the contact email publicly (tested 2026-12) | 2026-12 |

## Developer, MCP and agent registries (checked 2026-12)

Free listings where developers and AI agents look for tools. The same competitor got most of its reach here. Many index you on their own once you exist on GitHub or in the official MCP Registry, so publish there first and claim the copies after. Only relevant if the product has an API, an MCP server, agent skills or a docs site.

| Registry | Type | How to get listed | Cost | Notes | Checked |
|---|---|---|---|---|---|
| Official MCP Registry (registry.modelcontextprotocol.io) | MCP registry | Publish a server.json with the mcp-publisher CLI under your GitHub namespace | Free | Glama, LobeHub, Skills-hub.ai and others mirror it | 2026-12 |
| Glama (glama.ai/mcp) | MCP directory | Auto-indexed from GitHub and the registry; claim the listing | Free | Security grades show on the listing | 2026-12 |
| LobeHub MCP Marketplace (lobehub.com/mcp) | MCP marketplace | Auto-indexed | Free | Shows "Unvalidated" until checked | 2026-12 |
| Skills-hub.ai | MCP and skills directory | Mirrors the official registry | Free | | 2026-12 |
| Skillstore.io | Agent skills directory | Auto-indexed from GitHub | Free | Runs a security audit on each skill | 2026-12 |
| Context7 (context7.com) | Docs index for coding agents | Add your docs site | Free | Coding agents pull docs from here | 2026-12 |
| Dify Marketplace | Plugin marketplace | PR to langgenius/dify-plugins | Free | | 2026-12 |
| ToolSDK MCP Registry | MCP registry | PR to toolsdk-ai/toolsdk-mcp-registry | Free | | 2026-12 |
| Executor apps catalog | Agent app catalog | PR to UsefulSoftwareCo/executor-apps | Free | | 2026-12 |
| Build with Claude (buildwithclaude.com) | Claude plugins hub | PR to davepoon/buildwithclaude | Free | | 2026-12 |
| public-apis | API list (one of GitHub's biggest) | PR to public-apis/public-apis | Free | Strict format rules | 2026-12 |
| Public APIs (publicapis.dev) | API directory | PR to marcelscruz/public-apis | Free | | 2026-12 |
| APItracker (apitracker.io) | API directory | Submit form | Free (unverified) | Has a separate advertise page | 2026-12 |
| EveryDev.ai | AI and dev tools directory | Submit page | Unverified | Rate-limits bots | 2026-12 |
| Product Hunt | Launch platform | See the Product Hunt section in SKILL.md | Free | | 2026-12 |
| DevHunt | Dev tools launch platform | GitHub login, Submit your tool | Free queue; a paid launch to pick your week | The free queue date showed Nov 2031 for a Dec 2026 submit | 2026-12 |
| Uneed | Launch platform | Submit a tool (custom domain, Google login) | Free waiting line; $19.99 fast track, $39.99 skip | | 2026-12 |
| Prori (prori.ai) | Launch directory | Mirrors Product Hunt launches | Unverified | | 2026-12 |
| Anthropic plugin directory (claude.ai/directory/manage) | Claude plugins, agent skills and MCP connectors | Submit in the developer portal; the plugin must live in a public GitHub repo before the listing goes live. MCP connectors need only a server URL | Free, but only from a paid Claude plan (Pro, Max or Ultra, or a Team or Enterprise Owner) | One listing reaches claude.ai, Cowork and Claude Code. Every version is reviewed, with rules beyond `claude plugin validate --strict`. The old Console form is retired, and the official `claude-plugins-official` marketplace is separate | 2026-12 |
| Grok Build Directory, formerly cursor.directory (grok-build.directory/plugins/new) | Cursor community plugins: rules, MCP servers, skills, agents | Sign in with X, GitHub or Google, then paste a public repo URL; listing data is not a PR | Free | Components are auto-detected from the Open Plugins layout (rules/*.mdc, .mcp.json, skills/*/SKILL.md, agents/*.md, commands/*.md, hooks/hooks.json, plus .cursor-plugin/ or .claude-plugin/plugin.json). A repo with none is rejected as no_components. The repo still points at cursor.directory, so check the live submit URL first. Grok auto-review and a security scan run on each | 2026-12 |
| Changelog News (changelog.com/news/submit) | Developer news and newsletter | Sign in, give a URL, title and optional Markdown note | Free | Open source dev tools only; commercial products are sent to sponsorship. You hear back only if it's published | 2026-12 |

**Free to submit, outcome unknown when checked (worth trying):** Cline MCP Marketplace (issue on cline/mcp-marketplace), mcp.so (issue on chatmcp/mcpso), mcpm.sh, Kilo Marketplace, the xAI plugin marketplace, Pipedream integrations, Langflow bundles, the Google ADK docs, the APIs.guru OpenAPI directory, Jentic public APIs, llms-txt-hub, agno, and awesomedata/apd-core (for public datasets).

**Gone or paused (2026-12, as reported):** Smithery shut down at the end of Oct 2026. PulseMCP (pulsemcp.com/submit) stopped taking new servers, clients and listing edits on Sept 3, 2026, with no reopening date; it says it will pull from the Official MCP Registry when it reopens, so publishing there is the only route.

**Paid only, skip (2026-12):** EUACC (euacc.ai) charges a one-time €39 by Stripe before review and has no free or badge tier.

**Could not be checked (block automated reading):** Peerlist, There's An AI For That, Toolify, MCP Market, mcpservers.org. Check these by hand.

## GitHub awesome lists (free, by pull request)

Each merged PR is a free, permanent link from a page developers star and AI engines read. Read each list's CONTRIBUTING file first: most want one line in an exact format, alphabetical order, and no marketing words. Lists that closed the competitor's PR are noted, because they are strict.

**Merged for the competitor (2026-12):**
- **MCP servers:** tolkonepiu/best-of-mcp-servers, abordage/awesome-mcp, AIAnytime/Awesome-MCP-Servers, mcpHQ/awesome-mcp-servers, Sagargupta16/awesome-mcp-servers, TensorBlock/awesome-mcp-servers, soxoj/awesome-osint-mcp-servers
- **Agent skills and plugins:** noahfraiture/awesome-codex-plugins, hashgraph-online/awesome-codex-plugins, frankxai/awesome-hermes-agent-skills, Sagargupta16/awesome-skills, sickn33/agentic-awesome-skills, Chat2AnyLLM/awesome-repo-configs, Piebald-AI/awesome-gemini-cli, Piebald-AI/awesome-gemini-cli-extensions, Awakehsh/awesome-agent-tools
- **APIs and data:** public-apis/public-apis, marcelscruz/public-apis, llf007/public-apis-cn, SecretiveShell/Awesome-llms-txt
- **OSINT and social media:** The-Osint-Toolbox/Social-Media-OSINT, frangelbarrera/OSINT-BIBLE, cipher387/API-s-for-OSINT, MobileFirstLLC/social-media-hacker-list, hridaydutta123/awesome-twitter-tools
- **Other:** mehmetkahya0/AI-Catalog, 255kb/stack-on-a-budget (needs a free tier), adops-tool/awesome-lead-generation
- **Own list:** the competitor also started its own awesome list for its category. It's cheap to make and it ranks.

**Pending when checked (worth a PR):** punkpeye/awesome-remote-mcp-servers, sylviangth/awesome-remote-mcp-servers, DhanushNehru/awesome-mcp-servers, collabnix/awesome-mcp-lists, wundercorp/awesome-mcp, Albertchamberlain/Awesome-MCP, steel-dev/awesome-web-agents, abotapi/awesome-scraping-apis, gmh5225/awesome-skills, BehiSecc/awesome-claude-skills, jqueryscript/awesome-claude-code, composio-community/awesome-claude-plugins, hanishrao/collective-ai-tools, ghimiresunil/Top-AI-Tools, aliammari1/awesome-ai-tools, oxnr/awesome-analytics, cheeaun/awesome-hacker-news, Jieyab89/OSINT-Cheat-sheet, Astrosp/Awesome-OSINT-List, ilyaspiridonov/awesome-sales-tools, bekatom/awesome-growth-hacking.

**Closed without merging (strict, read the rules first):** VoltAgent/official-mcp-servers (official servers only), jaw9c/awesome-remote-mcp-servers, MobinX/awesome-mcp-list, github/awesome-copilot, deepset-ai/haystack-integrations, composio-community/awesome-codex-skills, coreyhaines31/marketingskills, tractiongroup/awesome-marketing-tools.

---

## Tier 1 — Flagship Launch Platforms

Submit only during launch week. These are time-sensitive with limited re-submission windows.

| Directory | DR | Dofollow | Cost | Notes |
|---|---|---|---|---|
| **Product Hunt** | 91 | Yes | Free | The anchor event. Requires 3-week warm-up. 2026 algorithm weights comment quality over upvotes. Launch Tue/Wed/Thu at 12:01 AM PT. |
| **Hacker News (Show HN)** | 91 | Nofollow | Free | Only if you have a genuine technical angle. Post title format: "Show HN: [Product] — [hook]". Moderator death penalty for hype. |
| **BetaList** | 64 | Yes | Free (paid expedite ~$99) | Best for pre-launch waitlist building. Submission → 2–4 week queue unless expedited. |
| **Launching Next** | ~30 | Yes | Free | Editorial review, so the story matters. Declined the $99 upgrade (field-tested 2026-12). |
| **Fazier** | ~30 | Yes | Free Basic | Daily ranking with lower competition than PH. Free launches are scheduled about a month out. After submitting, recheck the pricing label; it showed Paid by mistake once (field-tested 2026-12). |
| **Uneed** | ~40 | Yes | Free queue | Rejects vercel.app and other free subdomains; needs a custom domain and Google login. Fast track $19.99, skip the line $39.99 (field-tested 2026-12). |
| **Microlaunch** | ~30 | Yes | Free | Month-long visibility vs one-day spike. |
| **CazaProducto** (cazaproducto.com) | Unverified | Claimed, check | Free, no card; $100/month sponsor slot | Latin America's Product Hunt, in Spanish, open to makers anywhere. Daily, weekly, monthly and yearly rankings; advertises a permanent backlink (added 2026-12). |
| **OpenHunts** | ~25 | Unverified | Free | Free queue reviews in about 8 weeks. Requires their badge on your site and checks it, so the badge must stay up (field-tested 2026-12). |
| **DevHunt** | ~35 | Nofollow (free) | Free | Dev tools fit. GitHub login. The free queue is years long (a Dec 2026 submit showed a 2031 date); a paid launch picks your week, seen at $19 and $49 in Dec 2026 (field-tested 2026-12). |
| **PeerPush** (peerpush.com) | ~25 | Yes | Free | Similar to Fazier. Low competition. Moved from peerpush.net (2026-12). |
| **LaunchVault** | ~20 | Yes | Free | Anti-VC positioning. Good for bootstrapped narrative. |
| **What Launched Today** | ~20 | Yes | Free | Guaranteed visibility on launch day regardless of votes. |
| **Firsto** | ~25 | Yes | Free tier | Sustained discovery, not one-day spike. |
| **GetByte** | ~20 | Yes | Free | Lightweight listing + promotional support. |
| **Best of Web** | ~30 | Yes | Free | Easy fast submission, free dofollow. |
| **TinyLaunch** | ~20 | Only with badge + top 3 | Free Standard | Free weekly launch, scheduled weeks out. Dofollow only if you finish top 3 and show their badge (field-tested 2026-12). |
| **PitchWall** | ~25 | Yes | Free | Indie-hacker friendly. |

---

## Tier 2 — Startup / SaaS / Software Directories

Submit during launch week and continue rolling submissions thereafter.

| Directory | DR | Dofollow | Cost | Notes |
|---|---|---|---|---|
| **AlternativeTo** | 79 | Nofollow | Free | Big SEO value despite nofollow. List as an alternative to your top 4 competitors. If the name is taken, add a descriptor (for example "FreeLLM Gateway"). Free queue; decline the $25 priority review (field-tested 2026-12). |
| **SaaSHub** | 77 | Dofollow after verify | Free | Ranks for "[tool] alternatives" queries. Wants a human to submit and rejects vercel.app subdomains, so have a custom domain first (field-tested 2026-12). |
| **G2** | 92 | Yes | Free listing | 10 reviews required for Grid appearance. Paid badges start at $2,999/yr. |
| **Capterra** | 93 | Yes | Free listing | Owned by G2 (acquired Feb 2026). Reviews drive everything. |
| **GetApp** | 78 | Yes | Free | Auto-syncs from Capterra in some cases. Owned by G2. |
| **SourceForge** | 92 | Yes | Free | Legacy but high DR. Needs a SourceForge account (no GitHub login); the GitHub import option fills most fields (field-tested 2026-12). |
| **Slashdot** | ~88 | Yes | Free | Legacy but high DR. Company profile submission. |
| **Startup Stash** | ~50 | Yes | Paid from $19 | Curated by startup need. The free option was removed; cheapest is a $19 editor review (field-tested 2026-12). |
| **SideProjectors** | ~35 | Nofollow | Free | Discovery plus marketplace. List as a showcase, not for sale. Approval in 2 to 3 business days (field-tested 2026-12). |
| **F6S** | 65 | Yes | Free | Startup platform used by accelerators. |
| **Stackshare** | ~60 | Yes | Free | Dev-centric; list your stack. Its category service failed 8 times in a row in Dec 2026, so expect to retry Submit later (field-tested 2026-12). |
| **Resource.fyi** | ~40 | Yes | Free | Curated for designers/devs/marketers. |
| **Shipybara** | ~30 | Yes | Free | Shows which companies use your tool. |
| **TrustRadius** | 72 | Yes | Free | Smaller but respected B2B review platform. |
| **Crozdesk** | ~55 | Yes | Free | Feeds into Gartner ecosystem. |
| **LibHunt** | n/a | Unverified | Free | Lists open source projects from GitHub on its own. Sign in with GitHub and suggest an edit to fix the description and tags (field-tested 2026-12). |
| **Open Source Startups** | n/a | Unverified | Free | Simple form, no login. For open source products with a public repo (field-tested 2026-12). |
| **OSS Gallery** | n/a | Unverified | Free | GitHub sign-in; paste the repo URL and it fills fields. Sign-in was broken on their side in Dec 2026, so retry later (field-tested 2026-12). |

---

## Tier 3 — AI Tool Directories

Relevant only for AI-native products. Submit during weeks 1–3.

### Tier 3A — Flagship AI directories

| Directory | DR | Monthly Traffic | Notes |
|---|---|---|---|
| **There's An AI For That (TAAFT)** | 76 | 2M+ | Largest AI directory. Task-based search. Worth the effort to list well. |
| **Futurepedia** | 70 | 1M+ | 5,000+ tools, 54 categories. Matt Wolfe YouTube (2M+ subs) drives traffic. |
| **Toolify.ai** | 71 | 500K+ | 26K+ tools, 450+ categories. Tracks traffic trends. |
| **Future Tools (futuretools.io)** | 69 | 400K+ | Curated by Matt Wolfe. Smaller but influential. |
| **AI Tools Neilpatel** | 91 | n/a | Highest DR free AI directory. |
| **Good AI Tools** (goodaitools.com) | 66 | n/a | Terms behind a Google login; third parties call it conditional free. Same network as AcidTools and AI Tech Viral. See the badge-for-listing section (checked 2026-12). |
| **NewTools.site** | 51 | n/a | Dofollow backlink for every approved submission. |

### Tier 3B — Mid-tier AI directories

| Directory | Est. DR | Notes |
|---|---|---|
| **aitools.inc** | ~66 | "10x your output" positioning. |
| **AIStage** | ~66 | Includes open source + news. |
| **AItrendytools** | ~69 | Comprehensive listing. |
| **Grabon AI Directory** | ~70 | High DR, broad audience. |
| **TopAI.tools** | ~60 | Task-based search similar to TAAFT. |
| **Supertools** | ~61 | Now redirects to The Rundown's tools page (therundown.ai/tools), checked 2026-12. |
| **AI Tools Directory** (aitoolsdirectory.com) | ~55 | Curated; featured placement available. |
| **AI Tools Love** | ~25 | Comparison-focused. |
| **AIChief** | ~35 | Business-focused. |
| **LogicBalls** | ~40 | The homepage now sells its own AI product (2026-12); check the tools directory still takes submissions. |
| **SaasAITools** | ~30 | SaaS + AI crossover. |
| **PoweredByAI** | ~35 | Growing directory with newsletter reach. |
| **TheAISurf** | ~30 | Newer, actively promoting submissions. |
| **Aixyz** | ~30 | 1,500+ tools, smart filters. |
| **AI Pedia Hub** | ~40 | "Largest directory, updated daily." |
| **Dofollow.Tools** | ~30 | Explicitly free dofollow backlinks. |
| **AIBacklinkList** | ~25 | Aggregated list of 2500+ AI backlink opportunities. |
| **AI Scout** | ~25 | Emerging, less competition. |
| **AiMatchPro** | ~20 | Use-case search. |

---

## Tier 4 — AI Agent & MCP Server Registries

Relevant only if the product exposes agent capabilities or MCP servers. These are a real moat for AI-native tools — traditional SaaS products cannot list here.

| Directory | Category | Notes |
|---|---|---|
| **AI Agents List (aiagentslist.com)** | Agents | Hosts the 593+ MCP server directory. |
| **Glama.ai MCP servers** | MCP | Auto-indexes from GitHub and the official registry; claim your listing. A/B/C/F security grades matter, so aim for a good one. Free (checked 2026-12). |
| **APITracker MCP directory** | MCP | 110+ servers, 90 official integrations. |
| **Official MCP Registry** (registry.modelcontextprotocol.io) | MCP | Publish a server.json with the mcp-publisher CLI. Free. Glama, LobeHub, Skills-hub.ai and others mirror it, so list here first (checked 2026-12). |
| **AI Agent Store** | Agents | Compare agents, platforms, frameworks. |
| **AI Agents Base** | Agents | All-in-one directory. |
| **AI Agents Directory** (aiagentsdirectory.com) | Agents | Free forever with their badge (nofollow); dofollow from $49. See the badge-for-listing section (checked 2026-12). |
| **AI Agents Verse** | Agents | Curated directory. |
| **AgentHunter** | Agents | Free with a backlink (nofollow, about 14 days); $79 for dofollow. See the badge-for-listing section (checked 2026-12). |
| **Add AI Directory** | Agents | Catalogs agents + tools. |
| **AI Agents Live** | Agents | Discovery + sharing. |
| **AI Agents Marketplace** | Agents | Organized by 300+ human role equivalents. |

---

## Tier 5 — No-Code Directories

Relevant for no-code platforms and builder tools.

| Directory | Est. DR | Notes |
|---|---|---|
| **NoCodeFinder** | ~45 | Accepts submissions. |
| **No Code MBA Tools Directory** | ~55 | Categorized by project type. |
| **We Are No Code Tools Repository** | ~40 | Curated. The homepage now leads with an AI build service (2026-12); check the tools repository by hand. |
| **NoCodeList** | ~30 | — |
| **NoCodeDevs** | ~25 | Renamed MakerThrive (makerthrive.com), checked 2026-12. |
| **NoCode.Tech** | ~35 | — |

---

## Tier 6 — "Best of" Listicles (Editorial Outreach)

Not directories per se — these are blog posts on high-DR domains that you get included in via cold outreach. Often more valuable than directories because they combine a dofollow backlink with editorial trust + in-market buyer traffic + AI citation weight.

**Search patterns to find opportunities:**
- `"best [category] tools" 2026`
- `"best [competitor] alternative"`
- `"top AI [category]"`
- `"[category] tools review"`

**Outreach template (short):**
> Hey [name], saw your post on [best X tools]. We launched [product] recently — thought it might be worth a mention. Happy to give you a free account + credits for readers. Here's a 60s demo: [link]. No worries if not a fit.

**Target:** 10 inclusions in 30 days. Each = dofollow backlink from DR 40–70 + referral traffic + AI citation fuel.

---

## Tier 7 — Integration Marketplaces

Only relevant once the product has integrations. These are the highest-DR backlinks available — worth engineering effort just to land them.

| Directory | DR | Notes |
|---|---|---|
| **Zapier App Directory** | 91 | Requires working Zapier integration. |
| **HubSpot App Marketplace** | 93 | Requires HubSpot app. |
| **Slack App Directory** | 89 | Requires Slack integration. |
| **Airtable Marketplace** | 82 | Requires Airtable integration. |
| **Notion Integrations Gallery** | 88 | Requires Notion integration. |
| **Make (Integromat)** | ~70 | Requires Make module. |
| **Pipedream** | ~70 | Requires Pipedream action. |

---

## Verification

After any submission goes live, verify the backlink exists and is dofollow. You can:

1. **Manual:** Open the listing, right-click your product link, "Inspect" → check for `rel="nofollow"` or `rel="ugc"`. If absent, the link is dofollow.
2. **curl:** `curl -sIL https://directory.com/your-listing | grep -i link`
3. **SEO tools:** Ahrefs Site Explorer → Backlinks → filter by this directory's domain.

**Re-verify quarterly.** Directories sometimes change all outbound links to nofollow without warning — if DR stops moving, check whether your biggest inbound links have silently flipped.

---

## Liveness check (2026-12-17)

`scripts/check_directories.py catalog references/directory-urls.csv` fetched 137 entries without a browser. Rerun it before each batch, because these sites change quickly.

- **Reachable:** 102 entries loaded normally.
- **Renamed or moved:** NoCodeDevs is now MakerThrive (makerthrive.com), PeerPush moved to peerpush.com, Supertools redirects to therundown.ai/tools, and Notion's gallery is now notion.com/connections.
- **Changed what they do:** LogicBalls and We Are No Code now lead with their own AI products. Check by hand that each still lists tools.
- **Down when checked:** ToolSDK MCP Registry (HTTP 503; its GitHub PR route may still work). AI Scout (HTTP 520 at aiscout.net, a guessed address).
- **Blocked automated reading (check in a browser):** AIChief, AIStage, EveryDev.ai, F6S, G2, GetApp, LibHunt, NoCode.Tech, Product Hunt, Skills-hub.ai, SourceForge, Stackshare, Startup Fame, Toolify.
- **No confirmed address yet:** Add AI Directory, AI Agents Base, AI Agents Live, AI Agents Marketplace, AI Tools Love, AI Tools Neilpatel, AIBacklinkList, AiMatchPro, Aixyz, Best of Web, GetByte, Grabon AI Directory and Open Source Startups. Find each one's address before submitting, or drop it.

None of the 102 reachable sites showed a parked domain or a shutdown notice on the homepage. A live homepage doesn't prove the free tier still exists, so the submit form is still the real test.

---

## Field-tested run 3 (2026-12-17)

A second batch for the same open source developer tool on a vercel.app subdomain, picked from new research (open source catalogs, badge directories, launch sites). Browser agents filled the forms; auto mode blocked their final clicks, so the maker clicked submit and verify. Result the same day: 4 live with dofollow links, 3 in review, 1 rejected, 4 left for later.

| Directory | Outcome | How it went | Badge | Link |
|---|---|---|---|---|
| neeed.directory | Live the same day | Free plan; the listing appears at once | Their badge, then "Verify Badge" on the product page | Nofollow until the badge is verified, then dofollow |
| Toolhunter.ai | Live the same day | "Submit tool" approves at once; the page stays hidden (HTTP 410) until the badge is verified | Code appears in My Submissions after submitting; "Verify & publish" | Dofollow once verified |
| Findly.tools | Live the same day | Saves a draft first; "Verify badge now", then "Save changes" publishes. Unsaved edits (like a new logo) are lost without the save | Badge required, listing unpublished if removed | Dofollow |
| Infrabase.ai | Submitted | Plain form; the link-back option is optional | None | Not live yet |
| IndieTools | In manual review | Google sign-in; the form preselects the $20 Standard plan, switch to Free. "Submit for review" only saves a private draft; the badge code shows after it | Badge code after saving; "Check badge", then "Send for review" | Nofollow by default; dofollow once verified |
| AlterBase | In review (7 days) | Google sign-in; "Save and continue" saves a draft and shows the badge code on step 2 | Badge links to /tool/<slug>; "Check my badge & submit for free" | Followed while the badge stays (weekly check) |
| LaunchIgniter | Badge verified, launch week booked by the maker | Google sign-in. The schedule page preselects the $15 Pro launch, pick Free. Free weeks were booked about 7 months out | Badge code shown after "Submit Product"; badge required for free launches | Dofollow only for the week's top 3 |
| Dofollow.Tools | Retry later | Login required to submit; only 5 free slots a day across all users, already full by evening IST | Badge code available before submitting | Dofollow while the badge stays |
| Tiny Startups | Rejected | Step 4's "Continue" is the real submit (it POSTs); it returned HTTP 422: "Sites on free hosting subdomains (netlify.app, vercel.app, and similar) can't be listed" | n/a | n/a |
| Open Source Alternatives (opensourcealternatives.to) | Not submitted yet | Short form tied to a public GitHub repo. The form was lost when the agent's window moved on | None | Unknown |
| FossFeed | Not submitted yet | Has an "I'm not a robot" captcha, so the maker submits | None | Unknown |
| Next Big Product | Needs login | Email/password or Google signup before any field beyond name and URL | None stated | Unknown |

Lessons from this run:
- **Badge codes often appear only after a save or submit** (IndieTools, AlterBase, LaunchIgniter, Toolhunter). Run it in this order: the user saves or submits, read the code from the open page (or have the user paste it), push all badges in one footer commit, then the user clicks verify.
- **Look for preselected paid plans** before the last click. IndieTools and LaunchIgniter both defaulted to a paid tier.
- **Treat any "Continue" near the end of a multistep form as a possible submit.** Tiny Startups sends on step 4, and the paid-upgrade screen only comes after.
- **Don't guess social handles.** If the kit has no X handle, leave the field empty.

