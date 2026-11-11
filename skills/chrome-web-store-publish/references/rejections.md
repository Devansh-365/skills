# Chrome Web Store rejections: violation codes and fixes

A rejection email names one or more violation codes such as "Blue Argon". Find the code below,
then compare it with the actual code and listing before changing anything. A rejection usually
means the listing and the code disagree, not that the extension is bad.

Source: developer.chrome.com/docs/webstore/troubleshooting, checked November 2026 [docs].

## Codes that hit ordinary extensions most often

| Code | Trigger | Fix |
|---|---|---|
| **Purple Potassium** | A permission is declared but unused, or broader than needed | Remove it, or swap for a narrower one (`activeTab` instead of `tabs` plus `<all_urls>`, specific hosts instead of `*://*/*`). If it really is used, appeal and point to the code that uses it. |
| **Blue Argon** | Remote code: an external `<script>`, `eval()` or `new Function()` on fetched text, or a remote `import()` | Bundle all code in the package. Fetching JSON data is fine. |
| **Yellow Magnesium** | Something doesn't work for the reviewer: a missing file, a wrong path, a case-sensitive filename, or a feature that needs a login the reviewer doesn't have | Load the exact zip unpacked and test it. Check every manifest path. If a login is needed, add test steps or credentials in the dashboard's notes for the reviewer. |
| **Yellow Zinc** | Missing or meaningless title, icon, screenshots or description | Add real screenshots and a description that names the main features. |
| **Purple Lithium** | Missing, broken or irrelevant privacy policy for an item that handles user data | Link a public policy that covers what is collected, how it's used, and who it's shared with. Make sure the link opens without a login and has no placeholders. |
| **Purple Nickel** | User data collected without prominent disclosure and consent | Disclose it in the UI before collecting it, and get consent. |
| **Purple Copper** | User data sent over HTTP, or put in URLs or headers | Use HTTPS and send data in the request body. |
| **Red Nickel / Red Potassium / Red Silicon** | The listing doesn't match what the item does, or it imitates another product or brand | Make the description match the behaviour. Remove other companies' logos and names used as branding. Use "for X" plus a "not affiliated with X" line. |
| **Red Magnesium / Red Copper / Red Lithium / Red Argon** | Several unrelated purposes in one item | Narrow the single purpose. Split unrelated features into separate items. |
| **Red Titanium** | Obfuscated code, including Base64 or character-encoded code | Ship readable or plainly minified code. Minification is allowed. Obfuscation isn't. |
| **Yellow Argon** | Keyword stuffing: lists of sites, brands or repeated keywords | Rewrite the description in natural sentences. |
| **Yellow Potassium** | Little real functionality, or the work is done by an external service | Make the extension do the job it claims. |
| **Yellow Lithium** | The item only opens another site, app or extension | Not allowed. Unpublish. |
| **Grey Titanium** | Affiliate links, codes or cookies without disclosure and a user action | Disclose affiliate use in the listing and the UI, and only insert links after a related user action. |

## Content and behaviour codes (rare for developer tools)

| Code | Trigger |
|---|---|
| Grey Zinc | Illegal activity |
| Grey Copper | Gambling or facilitating gambling |
| Grey Lithium | Sexually explicit material |
| Grey Magnesium | Hate speech |
| Grey Nickel | Non-family-safe content without the Mature flag |
| Grey Potassium | Violence or bullying |
| Grey Silicon | Cryptocurrency mining |
| Blue Zinc / Blue Copper / Blue Lithium / Blue Magnesium | Bypassing paywalls or logins, YouTube downloading, copyright infringement |
| Blue Nickel / Blue Potassium | Changing the new tab page or omnibox search without the Overrides API |
| Yellow Nickel | Duplicate items, faked reviews or installs, disruptive notifications, messages sent without consent |
| Red Zinc | Deceptive marketing or installation flow |
| Blue Titanium | Trying to evade review or enforcement (can lead to account suspension) |

## Responding to a rejection

1. Quote the code and the reviewer's sentence back to the user, then point to the exact file,
   manifest entry or listing text that caused it.
2. Fix the cause in code or listing. Don't just reword the justification when the code still
   does the thing.
3. Bump the version, rebuild, run `scripts/inspect_extension.py` on the new zip, and resubmit.
4. Appeal only when the reviewer was wrong, for example when a permission really is used. Use
   the **Appeal** button on the item's page and name the file and function that need it.
5. If the email gives no detail, ask developer support through the One Stop Support form.
