# Design tokens and shell skeleton

Fixed SaaS look: neutral slate surfaces, one indigo accent, restrained shadows, generous but regular spacing. Status colours (green/blue/yellow/red) keep their meaning and stay as they are; the accent is only for navigation, primary actions and focus.

## Tokens (put on `:root` in App.vue)

```css
:root {
  /* surfaces */
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-muted: #f1f5f9;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;

  /* text */
  --text: #0f172a;
  --text-secondary: #475569;
  --text-muted: #64748b;

  /* accent (navigation, primary buttons, focus rings) */
  --accent: #4f46e5;
  --accent-hover: #4338ca;
  --accent-soft: #eef2ff;

  /* spacing: 4px base. Use only these. */
  --space-1: 0.25rem;  /* 4  */
  --space-2: 0.5rem;   /* 8  */
  --space-3: 0.75rem;  /* 12 */
  --space-4: 1rem;     /* 16 */
  --space-6: 1.5rem;   /* 24 */
  --space-8: 2rem;     /* 32 */

  /* shape */
  --radius-sm: 6px;    /* inputs, badges, nav items */
  --radius-md: 10px;   /* cards, modals */
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
  --shadow-md: 0 4px 12px rgba(15, 23, 42, 0.08);

  /* type */
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 0.938rem;
  --text-lg: 1.125rem;
  --text-2xl: 1.5rem;  /* page titles */

  /* layout */
  --sidebar-width: 248px;
  --sidebar-width-collapsed: 72px;
  --page-padding: var(--space-8);
  --content-max: 1440px;
}
```

Rules of use: gaps between cards are `--space-6`; padding inside cards is `--space-6` (compact tables `--space-4`); page padding is `--page-padding`; table cell padding `--space-3 --space-4`; one font family (the existing Inter stack); weights 400/500/600 only (drop 700 on small headings); table headers are `--text-xs`, weight 600, `--text-muted`, no forced uppercase tracking beyond what is there today. Hover transitions 150ms; nothing animates on load.

## Shell skeleton

```html
<div class="app">
  <aside class="sidebar">
    <div class="sidebar-brand"> <!-- company name + subtitle (existing i18n keys) --> </div>
    <nav class="sidebar-nav">
      <router-link to="/" class="nav-item" :class="{ active: $route.path === '/' }">
        <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">...</svg>
        <span class="nav-label">{{ t('nav.overview') }}</span>
      </router-link>
      <!-- inventory, orders, finance, demand forecast, reports -->
    </nav>
    <div class="sidebar-footer">
      <LanguageSwitcher />
      <ProfileMenu @show-profile-details="..." @show-tasks="..." />
    </div>
  </aside>
  <div class="content">
    <FilterBar />
    <main class="main-content"><router-view /></main>
  </div>
  <!-- modals unchanged -->
</div>
```

```css
.app { display: flex; min-height: 100vh; background: var(--bg); }
.sidebar { position: fixed; inset: 0 auto 0 0; width: var(--sidebar-width); display: flex; flex-direction: column;
  background: var(--surface); border-right: 1px solid var(--border); padding: var(--space-4); z-index: 100; }
.content { flex: 1; min-width: 0; margin-left: var(--sidebar-width); }
.nav-item { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-sm); color: var(--text-secondary); font-weight: 500; text-decoration: none; }
.nav-item:hover { background: var(--surface-muted); color: var(--text); }
.nav-item.active { background: var(--accent-soft); color: var(--accent); }
.sidebar-footer { margin-top: auto; }
```

Notes: `min-width: 0` on `.content` stops wide tables from stretching the layout. Modals are `position: fixed` with their own z-index; keep their z-index above the sidebar's 100. The old `.nav-container > .nav-tabs` and `.logo` rules go away with the header; delete rather than leave dead CSS. Dropdowns in `ProfileMenu` and `LanguageSwitcher` were designed to open downward from the top bar; once they sit at the bottom of the sidebar they must open upward or sideways (check their positioning).
