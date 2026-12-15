---
name: saas-sidebar-redesign
description: Redesign this inventory app's Vue 3 client (client/src) into a modern SaaS-style interface, replacing the sticky top nav bar with a vertical left sidebar and applying consistent spacing, type and card/table/badge styling. Use this whenever the user asks to redesign, modernize, restyle, polish or "make more professional" the UI, move navigation to the side or into a sidebar, add a left nav, make the layout look like a SaaS dashboard, or fix inconsistent spacing across views, even if they never say "sidebar" or "skill".
---

# SaaS sidebar redesign

Turn the client's top-nav layout into a left-sidebar SaaS layout with one shared set of design tokens. The goal is a restyle: the app must behave exactly as before (same routes, same data, same filters, same languages), it just looks and navigates like a polished product.

## Why the work is shaped this way

The look of this app comes from three places that must change together, or the result looks half-converted:

1. **`client/src/App.vue`** holds the shell (`<header class="top-nav">`, `<FilterBar />`, `<main class="main-content">`) and an unscoped `<style>` with the shared primitives (`.card`, `.stat-card`, `table`, `.badge`, `.page-header`...). Every view inherits these.
2. **`client/src/components/FilterBar.vue`** is `position: sticky; top: 70px`, a number that exists only because the old top nav was 70px tall. Move the nav and that offset silently breaks (the bar floats 70px below the top, or hides under content).
3. **Scoped styles in each view and modal** hard-code their own px/rem values, so spacing drifts from view to view. Fixing only App.vue leaves them inconsistent.

## Workflow

Work in this order; each step depends on the one before.

1. **Read first.** Read `App.vue`, `FilterBar.vue`, `main.js` (routes), `locales/en.js` + `ja.js` (nav keys), and skim one or two views' `<style scoped>` blocks. Confirm the structure still matches what is described above; the repo changes.
2. **Define tokens.** Put CSS custom properties on `:root` at the top of App.vue's `<style>`, using the values in `references/design-tokens.md`. Everything after this uses `var(--...)` so the look is changed in one place.
3. **Build the shell.** In App.vue replace the header with a fixed-width `<aside class="sidebar">`: brand block (company name + subtitle from the existing i18n keys), vertical `router-link` list with an inline SVG icon per item, and at the bottom the `LanguageSwitcher` and `ProfileMenu` (they currently live in the top bar and must keep their events: `show-profile-details`, `show-tasks`). Content area becomes a column to the right: filter toolbar, then `<main>`. Keep all six routes (`/`, `/inventory`, `/orders`, `/spending`, `/demand`, `/reports`) and the active-link logic. See `references/design-tokens.md` for the layout skeleton.
4. **Re-home FilterBar.** Remove `top: 70px` (use `top: 0` so it pins to the top of the content column), align its container padding with the page padding token, and let the four filters wrap on narrow widths. Do not change its logic or `v-model`s.
5. **Restyle shared primitives** in App.vue (page header, stat cards, cards, tables, badges, loading/error) with the tokens. Keep every existing class name: the views depend on them.
6. **Normalise views and modals.** For each file in `views/` and `components/`, replace ad-hoc spacing, radii and font sizes in the scoped styles with tokens/scale values. Do edits per file; do not rewrite templates or script blocks unless a layout change needs it.
7. **Responsive.** Below ~900px collapse the sidebar into a narrow icon rail or an off-canvas drawer; below that the content must not overflow horizontally.
8. **Verify** (see below) before saying it's done.

## Rules that come from this repo

- **No emojis in the UI** (project rule). Icons are inline SVG (stroke 1.75, 20px, `currentColor`); do not add an icon library, the project has no dependency for it and `client/package-lock.json` and `.npmrc` must stay untouched.
- **Both locales.** If you add any nav/label text, add the key to `locales/en.js` and `locales/ja.js`. The existing "Reports" nav label is hard-coded English; moving it to i18n is welcome but must include both locales.
- **Don't touch** `api.js`, composables, `server/`, or the data flow. This is a visual change.
- **Sidebar labels use existing i18n keys** (`nav.overview`, `nav.inventory`, `nav.orders`, `nav.finance`, `nav.demandForecast`) so Japanese keeps working. Japanese labels are longer; give the sidebar room and let text truncate with an ellipsis rather than wrap awkwardly.
- **In the real repo, CLAUDE.md requires delegating significant `.vue` edits to the `vue-expert` subagent.** If you are the main agent, hand steps 3-7 to `vue-expert` along with this file's path. If you are already a subagent without that option, make the edits yourself.
- `ProfileMenu` and `LanguageSwitcher` were built as compact top-bar controls (`ProfileMenu`'s avatar uses a blue gradient). In the sidebar footer give them full-width, flat styling in the new tokens (solid `--accent` avatar, no gradient) and make sure their dropdowns open upward, otherwise they render off the bottom of the screen.
- Charts are custom SVG and some views have their own sticky table headers (Spending); check these still line up after the shell change.

## Verification

A redesign that compiles can still look broken, so look at it.

1. `cd client && npm run build` must pass.
2. Use the Playwright MCP tools against `http://localhost:3000` (start the servers with `/start` if they aren't running). Take a screenshot of each of the six routes at ~1440px wide, one at ~800px, and one route with the language switched to Japanese.
3. Check, from the screenshots: the sidebar is full height and does not scroll away; the active item is clearly highlighted; filters sit under the top of the content column with no gap or overlap; modals (open Tasks and Profile details, and one detail modal) overlay the whole viewport including the sidebar; no horizontal scrollbar at 800px.
4. Fix what you find, then say plainly what you verified and what you did not.

## Out of scope unless asked

Dark mode, new pages, the unrouted `Backlog.vue` view, changing data or API, and a redesign of the charts' internals.
