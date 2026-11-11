# Making the store graphics

Read this when the user needs a store icon, screenshots or promo tiles. Sizes and alpha rules are
in `dashboard-fields.md` section 3. Check every finished file with `scripts/check_images.py`.

## Contents
1. What each slot is for
2. Content rules that cause rejections
3. Layout that holds up at store size
4. Rendering from HTML with headless Chrome
5. Fixing alpha and size

---

## 1. What each slot is for

| Slot | Job | What works |
|---|---|---|
| Store icon (128) | Recognition in search results and the install dialog | One simple mark, 96×96 artwork inside 16px transparent padding. Test it at 16px and on a dark background. |
| Screenshot 1 | The reason to install | The single most valuable view, with a short headline that names the outcome ("Revenue for any date range"). |
| Screenshots 2 to 5 | One feature each | The order matters: lead with what makes the item worth installing. |
| Small promo tile (440×280) | Category pages and promotions | Brand plus one short line. It should not be a screenshot. |
| Marquee (1400×560) | Featured placement only | The brand, a headline, and a framed product view. Optional, but without it the item can't be featured in the marquee. |

## 2. Content rules that cause rejections

- **No real user data.** Use a demo account or mock data, and check every visible name, email,
  avatar, revenue figure and ID in the screenshots. Real account data in a public listing is
  a privacy problem for the user, and reviewers notice.
- **Don't use another company's logo or trade dress as your brand.** For an extension built on
  another product, borrow its colours or general feel and make an original mark. Say "for
  <Product>" in the name and add a "not affiliated with" line to the description. Copying the
  logo risks an impersonation rejection (Red Nickel / Red Potassium / Red Silicon).
- **Google and Chrome branding** must follow Google's branding guidelines. Don't put the Chrome
  logo in the icon.
- **Show what the item really does.** A screenshot of a feature that doesn't exist, or a mockup
  that differs a lot from the real UI, conflicts with the "listing must match behaviour" rules.
- **Don't invent social proof**: no fake ratings, user counts, testimonials or press logos.

## 3. Layout that holds up at store size

The store currently shows screenshots at 640×400. Design at 1280×800, then look at the result at
half size before calling it done.

- **The UI should fill most of the frame.** Crop away app chrome that isn't the feature, such as
  sidebars, empty headers and footers, so the feature shows at roughly 100% scale. A full-page
  capture shrunk to fit is unreadable at 640px.
- **One left edge.** Brand, headline, subline and the product frame should share one x-position.
  Two or three edges that are almost the same look like a mistake.
- **One frame, not nested frames.** A single window (optionally with a slim browser bar showing
  the real address, which also tells people where the extension works) reads better than a card
  inside a panel.
- **Headline about 48 to 56px, subline about 18 to 20px at 1280 wide.** Both should still be
  readable at half size. Keep to one line each.
- **The same template for all five screenshots**, so the set looks designed rather than collected.
- **Square corners and full bleed** on the canvas itself. Rounded corners belong to elements inside
  it.
- **Promo tiles assume a light grey page around them.** A plain white tile disappears, so use a
  tinted or saturated background with defined edges.

## 4. Rendering from HTML with headless Chrome

Writing the graphics as one HTML file (a section per asset, selected by URL hash) keeps fonts,
colours and spacing consistent and makes text edits a re-render instead of a redesign.

```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"   # macOS
# Linux: CHROME=google-chrome   Windows: "C:\Program Files\Google\Chrome\Application\chrome.exe"

"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --user-data-dir="$(mktemp -d)" \
  --force-device-scale-factor=2 --window-size=1280,800 \
  --virtual-time-budget=6000 \
  --screenshot="shot1@2x.png" "file://$PWD/assets.html#shot1"
```

- Render at a device scale factor of 2, then downscale to the exact size. Text comes out sharper
  than a 1× render.
- `--virtual-time-budget` gives web fonts and images time to load before the capture.
- Give each run its own `--user-data-dir`, or render one at a time. Parallel runs that share a
  profile fail.
- Set an opaque background on `html, body` for every asset except the icon. A transparent page
  produces a PNG with alpha, which the dashboard rejects for screenshots and tiles.
- For the icon, add `--default-background-color=00000000` and keep the page background
  transparent.

## 5. Fixing alpha and size

Resize to the exact pixel size:

```bash
sips -z 800 1280 shot1@2x.png --out screenshot-1.png             # macOS (height first)
magick shot1@2x.png -resize 1280x800! screenshot-1.png            # ImageMagick
```

Remove alpha from a screenshot or tile. The bundled script needs only Python:

```bash
python3 scripts/check_images.py <folder> --fix <out-folder> --background "#faf5ea"
magick in.png -background white -alpha remove -alpha off out.png  # ImageMagick
sips -s format jpeg in.png --out out.jpg                           # macOS: JPEG has no alpha
```

Then run `python3 scripts/check_images.py <folder>`. Every screenshot and tile should report
`opaque` and a slot, and the icon should report `128x128` and `alpha`.
