MZUNGUWAY V11 — CURATED DIGITAL ASSETS & BUNDLES

Static HTML, CSS and progressive-enhancement JavaScript. No runtime framework,
package installation, tracking script or external data request is required.

MAINTENANCE
The authoritative inventory, editorial positioning and package memberships are
in scripts/generate_domain_pages.py (DOMAINS, POSITIONING and BUNDLES). Update
these when adding or removing a verified holding. Delete a retired holding's
generated page too; the tests detect leftover pages. Do not edit generated
pages directly.

Homepage structure: templates/home.html
Shared design: styles.css (existing Manrope/Sora, navy/gold/cream palette)
Behavior: app.js (navigation and filters only)

Build: python3 scripts/generate_domain_pages.py
Check: python3 scripts/test_site.py
Check JS: node --check app.js
Preview: python3 -m http.server 8765

The generator writes index.html, all eleven domain pages and sitemap.xml.
Commit generated files with their source so GitHub Pages needs no build step.
Existing active domain URLs and marketplace links are preserved. The three new
holdings (perfum.world, agentpaymentid.com, agentpaymentrisk.com) use private
enquiries until a verified marketplace URL is supplied.

BUNDLES
Four curated pairs: Agent Payments, AI Agent Security, Arabic Voice, and
Synthetic Media & Voice Trust. Each member links to its individual page.
Request Bundle Offer opens a prefilled email naming every included domain.
No message is sent automatically. Confirm all names, combined pricing and
transaction/transfer arrangements before agreeing a package. The existing
individual marketplace links do not imply a marketplace bundle checkout.
No package price, discount or payment plan is invented. Individual enquiries
remain possible; unpaired domains are not forced into unrelated bundles.

ACQUISITION RULES
No prices or payment plans are asserted here. Afternic links point to the existing
listings; availability and current terms must be confirmed there. Private offers
open a prefilled email. No form data is sent automatically. No partnership,
certification, performance, revenue or product-functionality claims are made.
All concepts are illustrative. Only the domain name is offered.

LOGO
assets/mzunguway-original.jpg is the supplied 1448x1086 original, unchanged.
The hero preserves its full aspect ratio. The header uses a CSS layout window
around the wordmark without resampling or rewriting the image. This is not a
vector conversion: true unlimited-scale output needs the original vector asset.
Existing SVG/favicon/social assets remain available for backward compatibility.

SEARCH CONSOLE
All eleven detail pages are static, linked from the homepage and in sitemap.xml.
Titles, descriptions, canonicals, OG metadata and breadcrumbs are generated.
robots.txt permits crawling. No Search Console verification token is invented.
Owner action: verify the property and submit https://mzunguway.com/sitemap.xml.
Technical readiness does not guarantee indexing or search rankings.

V13 — MULTILINGUAL BUYING JOURNEY
Build: python3 scripts/build_multilingual.py
Validate: python3 scripts/test_site.py && python3 scripts/test_multilingual.py
The multilingual build calls the English generator, then generates all locales.
Do not run only generate_domain_pages.py for publication: that omits locale links.
Reviewed localized copy: scripts/locales.py. Layouts: scripts/build_multilingual.py.
English editorial detail remains in domain_editorial.py and generate_domain_pages.py.
Production locales: English, French, Kiswahili and Japanese, with reciprocal hreflang on the 84 canonical SEO routes.
Three highlighted names in one eleven-name catalogue; existing holdings unchanged.
Contact forms compose an email locally; the visitor must send it from their mail
application. No backend, delivery claim, analytics or third-party form service is
introduced. The copy fallback remains available when no email app is configured.


V15 — CONTACT AND ACQUISITION CORRECTIONS, 2026-10-03
Production EN/FR/SW/JA pages are maintained as committed static HTML; the old
generators and test_site.py target an obsolete inventory and must not regenerate
the production pages. Run scripts/test_multilingual.py and node --check app.js.
All contact routes now use ayoub@mzunguway.com. Contact submission opens the
prepared email immediately, with a copy fallback; the visitor still sends it from
their email app. The sender email field is optional. No delivery backend is
claimed. All fourteen holdings appear in every contact domain selector.
Private asking prices remain unchanged; no Afternic checkout is asserted for
privately offered names. Product schema uses the visible USD asking prices and
the existing social image. Current prices and acquisition terms need confirmation
before agreement. No returns, shipping or customer-review policy is invented.


V16 — PRICE GRID, PRIORAUTHAPI.COM AND NAVIGATION REPAIR, 2026-10-08
New holding: PriorAuthAPI.com (Health Tech), static pages in EN/FR/SW/JA, home
cards, contact lists and sitemap entries. Buy Now $1,495, offers from $495.
Afternic Buy Now prices and "offers from" amounts follow the owner-approved grid
of 8 October 2026 on every domain page, home card and Product schema.
Bundle prices are unchanged and must be reviewed by the owner: several bundles
now contain more names than the pairs they were priced for.
Added /naming/ (English version of /fr/naming/) so the Japanese navigation, the
French hreflang and the language switcher no longer point to a missing page.
Every page now has the mobile menu toggle, the language switcher and the site
script; bundle pages, Kiswahili pages and Japanese collections lacked them, so
their menu could not open on phones. Validate with scripts/test_multilingual.py
(22 routes per locale) and node --check app.js.

V16.1 — BUNDLE PRICES, 2026-10-09
Owner decision: every bundle is priced at the sum of its current individual
Buy Now prices minus 19 %. Bundle pages: The Agentic Rails $5,249, The Trust
Shield $4,358, The Arabic Voice Hub $2,948, The Responsible Stack $3,309.
Home-page pairs (FR/SW/JA show prices) use the same rule: Agent Payments
$1,855, AI Agent Security $2,422, Arabic Voice $1,899, Synthetic Media & Voice
$1,936, with the individual prices updated in the savings line.

V16.2 — ONE BUNDLE SERIES, 2026-10-09
The home pages (EN/FR/SW/JA) now show the four official bundles (The Agentic
Rails, The Trust Shield, The Responsible Stack, The Arabic Voice Hub) with
their members, individual prices, bundle price and saving, and link to the
bundle pages; the old home-page pairs are gone. FAQ answers, the English
collection pages and the French domain-page bundle links follow the same
series; related cards and bundle e-mail subjects use the official names, and
the French bundle pages say "lot" like the rest of the French site. The
Portfolio now lists all fifteen names, PriorAuthAPI.com included.
Phones: the closed menu and the French filter strip no longer widen the page
by 7 px (styles.css, max-width 620px).
templates/home.html and scripts/generate_domain_pages.py are obsolete: running
the generator would overwrite the current English home page.

V17 — FASTER BUYING PATH, 2026-12-04
Home cards (EN/FR/SW/JA) no longer show the "offers from" floor next to the
Buy Now price. Afternic buttons now read "Buy on Afternic" (FR "Acheter sur
Afternic", SW "Nunua kwenye Afternic", JA "Afternicで購入"). agentpaymentid.com,
agentpaymentrisk.com and perfum.world are live on Afternic (verified 2026-12-04):
their buttons, status chips, transaction facts and notes now point to Afternic,
with "Make an offer" kept as the secondary action. Lease-to-own was set to up to
12 months in Afternic; the site does not state monthly amounts.
