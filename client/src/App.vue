<template>
  <div class="app" :class="{ 'is-rail': isRail }">
    <aside class="sidebar" :class="{ collapsed: isRail }">
      <div class="sidebar-brand">
        <div class="brand-mark" aria-hidden="true">{{ brandInitial }}</div>
        <div class="brand-text">
          <h1>{{ t('nav.companyName') }}</h1>
          <span class="subtitle">{{ t('nav.subtitle') }}</span>
        </div>
      </div>
      <nav class="sidebar-nav">
        <router-link
          to="/"
          class="nav-item"
          :class="{ active: $route.path === '/' }"
          :title="isRail ? t('nav.overview') : null"
          :aria-label="t('nav.overview')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/></svg>
          <span class="nav-label">{{ t('nav.overview') }}</span>
        </router-link>
        <router-link
          to="/inventory"
          class="nav-item"
          :class="{ active: $route.path === '/inventory' }"
          :title="isRail ? t('nav.inventory') : null"
          :aria-label="t('nav.inventory')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/><path d="M12 13v8"/></svg>
          <span class="nav-label">{{ t('nav.inventory') }}</span>
        </router-link>
        <router-link
          to="/orders"
          class="nav-item"
          :class="{ active: $route.path === '/orders' }"
          :title="isRail ? t('nav.orders') : null"
          :aria-label="t('nav.orders')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"/><rect x="9" y="3" width="6" height="4" rx="1"/><path d="M9 12h6M9 16h4"/></svg>
          <span class="nav-label">{{ t('nav.orders') }}</span>
        </router-link>
        <router-link
          to="/spending"
          class="nav-item"
          :class="{ active: $route.path === '/spending' }"
          :title="isRail ? t('nav.finance') : null"
          :aria-label="t('nav.finance')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/></svg>
          <span class="nav-label">{{ t('nav.finance') }}</span>
        </router-link>
        <router-link
          to="/demand"
          class="nav-item"
          :class="{ active: $route.path === '/demand' }"
          :title="isRail ? t('nav.demandForecast') : null"
          :aria-label="t('nav.demandForecast')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/></svg>
          <span class="nav-label">{{ t('nav.demandForecast') }}</span>
        </router-link>
        <router-link
          to="/reports"
          class="nav-item"
          :class="{ active: $route.path === '/reports' }"
          :title="isRail ? t('nav.reports') : null"
          :aria-label="t('nav.reports')"
        >
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h6"/></svg>
          <span class="nav-label">{{ t('nav.reports') }}</span>
        </router-link>
      </nav>
      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
        <button
          type="button"
          class="sidebar-toggle theme-toggle"
          :aria-label="themeLabel"
          :title="themeLabel"
          @click="toggleTheme"
        >
          <svg v-if="theme === 'dark'" class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/>
          </svg>
          <svg v-else class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>
          </svg>
          <span class="nav-label">{{ themeLabel }}</span>
        </button>
        <button
          v-if="!isNarrow"
          type="button"
          class="sidebar-toggle"
          :aria-expanded="String(!collapsed)"
          :aria-label="collapsed ? t('nav.expand') : t('nav.collapse')"
          :title="collapsed ? t('nav.expand') : t('nav.collapse')"
          @click="toggleSidebar"
        >
          <svg class="nav-icon toggle-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/><path :d="collapsed ? 'M14 10l2 2-2 2' : 'M16 10l-2 2 2 2'"/>
          </svg>
          <span class="nav-label">{{ collapsed ? t('nav.expand') : t('nav.collapse') }}</span>
        </button>
      </div>
    </aside>

    <div class="content">
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import { useTheme } from './composables/useTheme'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const { theme, toggleTheme } = useTheme()
    // Label names the mode the button switches TO. Because the label is the
    // action, the button deliberately has no aria-pressed (that would announce
    // e.g. "Light mode, pressed", which reads as the opposite state).
    const themeLabel = computed(() => (theme.value === 'dark' ? t('nav.lightMode') : t('nav.darkMode')))
    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    const COLLAPSE_KEY = 'sidebar-collapsed'
    const readCollapsed = () => {
      try { return localStorage.getItem(COLLAPSE_KEY) === 'true' } catch (e) { return false }
    }
    const collapsed = ref(readCollapsed())
    const isNarrow = ref(false)
    const isRail = computed(() => collapsed.value || isNarrow.value)
    const brandInitial = computed(() => (t('nav.companyName') || '').charAt(0))
    const toggleSidebar = () => {
      collapsed.value = !collapsed.value
      try { localStorage.setItem(COLLAPSE_KEY, String(collapsed.value)) } catch (e) { /* ignore */ }
    }

    let mql = null
    const onMq = (e) => { isNarrow.value = e.matches }
    onMounted(() => {
      loadTasks()
      mql = window.matchMedia('(max-width: 899px)')
      isNarrow.value = mql.matches
      mql.addEventListener('change', onMq)
    })
    onUnmounted(() => { if (mql) mql.removeEventListener('change', onMq) })

    return {
      t,
      theme,
      toggleTheme,
      themeLabel,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask,
      collapsed,
      isNarrow,
      isRail,
      brandInitial,
      toggleSidebar
    }
  }
}
</script>

<style>
/*
 * Theming: the active theme is the data-theme attribute on <html>.
 * It is set before first paint by the inline script in index.html (avoids a
 * flash of the light theme) and afterwards kept in sync by
 * src/composables/useTheme.js. Light values live on :root; the dark block
 * below overrides every colour token. Views and modals should only use these
 * tokens, never raw hex values.
 */
:root {
  color-scheme: light;

  /* surfaces */
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-muted: #f1f5f9;
  --row-hover: #f8fafc;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;

  /* text */
  --text: #0f172a;
  --text-secondary: #475569;
  --text-muted: #64748b;

  /* accent: --accent is a fill, --accent-text is for text/links/icons */
  --accent: #4f46e5;
  --accent-hover: #4338ca;
  --accent-soft: #eef2ff;
  --accent-text: #4f46e5;
  --on-accent: #ffffff;
  --focus-color: #4f46e5;
  --focus-ring: 0 0 0 2px var(--surface), 0 0 0 4px var(--focus-color);

  /* status: bare = text/icons/chart fills, -soft = badge/tinted backgrounds,
     -strong = text on a -soft background (darker/lighter for contrast) */
  --success: #059669;
  --success-soft: #d1fae5;
  --success-strong: #065f46;
  --warning: #ea580c;
  --warning-soft: #fed7aa;
  --warning-strong: #92400e;
  --danger: #dc2626;
  --danger-soft: #fecaca;
  --danger-strong: #991b1b;
  --danger-surface: #fef2f2; /* faint danger tint: error banners, destructive hover */
  --danger-border: #fecaca;
  --info: #2563eb;
  --info-soft: #dbeafe;
  --info-strong: #1e40af;
  --neutral-soft: #e0e7ff; /* "stable" badges */
  --neutral-strong: #3730a3;

  /* overlay / loading */
  --overlay: rgba(15, 23, 42, 0.5);
  --skeleton: #e2e8f0;
  --skeleton-highlight: #f1f5f9;

  /* charts */
  --chart-1: #4f46e5;
  --chart-2: #059669;
  --chart-3: #d97706;
  --chart-4: #2563eb;
  --chart-5: #db2777;
  /* Neutral series (e.g. revenue bars). Kept separate from --text so dark mode
     can use a softer grey instead of glaring near-white blocks. */
  --chart-neutral: #0f172a;

  /* spacing (4px scale) */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;

  /* shape */
  --radius-sm: 6px;
  --radius-md: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
  --shadow-md: 0 4px 12px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 12px 32px rgba(15, 23, 42, 0.16);

  /* type */
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 0.938rem;
  --text-lg: 1.125rem;
  --text-2xl: 1.5rem;

  /* layout */
  --sidebar-width: 248px;
  --sidebar-width-collapsed: 72px;
  --page-padding: var(--space-8);
  --content-max: 1440px;
}

/*
 * Dark theme. Applied when <html data-theme="dark"> (see the theming note
 * above). Calm neutral slate, same indigo identity. Note --accent is slightly
 * deeper than the 500-level indigo so white text on it stays AA (4.5:1+).
 */
:root[data-theme="dark"] {
  color-scheme: dark;

  --bg: #0f172a;
  --surface: #1e293b;
  --surface-muted: #273449;
  --row-hover: rgba(148, 163, 184, 0.08);
  --border: #334155;
  --border-strong: #475569;

  --text: #f1f5f9;
  --text-secondary: #cbd5e1;
  --text-muted: #94a3b8;

  --accent: #5b5ef0;
  --accent-hover: #4f46e5;
  --accent-soft: rgba(99, 102, 241, 0.18);
  --accent-text: #a5b4fc;
  --on-accent: #ffffff;
  --focus-color: #818cf8;

  --success: #34d399;
  --success-soft: rgba(52, 211, 153, 0.16);
  --success-strong: #6ee7b7;
  --warning: #fbbf24;
  --warning-soft: rgba(251, 191, 36, 0.16);
  --warning-strong: #fcd34d;
  --danger: #f87171;
  --danger-soft: rgba(248, 113, 113, 0.16);
  --danger-strong: #fca5a5;
  --danger-surface: rgba(248, 113, 113, 0.1);
  --danger-border: rgba(248, 113, 113, 0.35);
  --info: #60a5fa;
  --info-soft: rgba(96, 165, 250, 0.16);
  --info-strong: #93c5fd;
  --neutral-soft: rgba(129, 140, 248, 0.18);
  --neutral-strong: #c7d2fe;

  --overlay: rgba(2, 6, 23, 0.6);
  --skeleton: #334155;
  --skeleton-highlight: #475569;

  --chart-1: #818cf8;
  --chart-2: #34d399;
  --chart-3: #fbbf24;
  --chart-4: #60a5fa;
  --chart-5: #f472b6;
  --chart-neutral: #94a3b8;

  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3);
  --shadow-md: 0 4px 12px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 12px 32px rgba(0, 0, 0, 0.5);
}

/* Native select popups: color-scheme covers most browsers; this covers the
   rest (e.g. Windows/Linux Chromium and Firefox render options themselves). */
select option {
  background: var(--surface);
  color: var(--text);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  background: var(--bg);
  color: var(--text);
  font-size: var(--text-base);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Shell */
.app {
  display: flex;
  min-height: 100vh;
  background: var(--bg);
}

.sidebar {
  position: fixed;
  inset: 0 auto 0 0;
  width: var(--sidebar-width);
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  background: var(--surface);
  border-right: 1px solid var(--border);
  padding: var(--space-4);
  z-index: 100;
  transition: width 150ms ease;
}

.sidebar.collapsed {
  width: var(--sidebar-width-collapsed);
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) var(--space-2) 0;
  min-height: 40px;
}

.brand-mark {
  width: 32px;
  height: 32px;
  flex-shrink: 0;
  border-radius: var(--radius-sm);
  background: var(--accent);
  color: var(--on-accent);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: var(--text-sm);
}

.brand-text {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.brand-text h1 {
  font-size: var(--text-base);
  font-weight: 600;
  color: var(--text);
  line-height: 1.3;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.subtitle {
  font-size: var(--text-xs);
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  overflow-y: auto;
  min-height: 0;
}

.nav-item,
.sidebar-toggle {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  width: 100%;
  min-height: 40px;
  padding: var(--space-2) var(--space-3);
  border: none;
  border-radius: var(--radius-sm);
  background: transparent;
  color: var(--text-secondary);
  font-family: inherit;
  font-size: var(--text-sm);
  font-weight: 500;
  text-decoration: none;
  text-align: left;
  cursor: pointer;
  transition: background-color 150ms ease, color 150ms ease;
}

.nav-item:hover,
.sidebar-toggle:hover {
  background: var(--surface-muted);
  color: var(--text);
}

.nav-item.active {
  background: var(--accent-soft);
  color: var(--accent-text);
  font-weight: 600;
}

.nav-item:focus-visible,
.sidebar-toggle:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

.nav-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

.nav-label {
  min-width: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar-footer {
  margin-top: auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding-top: var(--space-4);
  border-top: 1px solid var(--border);
}

.sidebar.collapsed .brand-text,
.sidebar.collapsed .nav-label {
  display: none;
}

.sidebar.collapsed .sidebar-brand {
  justify-content: center;
  padding-left: 0;
  padding-right: 0;
}

.sidebar.collapsed .nav-item,
.sidebar.collapsed .sidebar-toggle {
  justify-content: center;
  padding-left: 0;
  padding-right: 0;
}

.content {
  flex: 1;
  min-width: 0;
  margin-left: var(--sidebar-width);
  transition: margin-left 150ms ease;
}

.app.is-rail .content {
  margin-left: var(--sidebar-width-collapsed);
}

.main-content {
  max-width: var(--content-max);
  width: 100%;
  margin: 0 auto;
  padding: var(--space-6) var(--page-padding);
}

@media (max-width: 899px) {
  :root {
    --page-padding: var(--space-4);
  }
}

@media (prefers-reduced-motion: reduce) {
  .sidebar,
  .content {
    transition: none;
  }
}

/* Shared primitives */
.page-header {
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-size: var(--text-2xl);
  font-weight: 600;
  color: var(--text);
  margin-bottom: var(--space-1);
  letter-spacing: -0.01em;
}

.page-header p {
  color: var(--text-muted);
  font-size: var(--text-base);
}

.stats-grid,
.stat-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-6);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--surface);
  padding: var(--space-6);
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
}

.stat-label {
  color: var(--text-muted);
  font-size: var(--text-sm);
  font-weight: 500;
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: var(--text-2xl);
  font-weight: 600;
  color: var(--text);
  font-variant-numeric: tabular-nums;
}

.stat-card.warning .stat-value {
  color: var(--warning);
}

.stat-card.success .stat-value {
  color: var(--success);
}

.stat-card.danger .stat-value {
  color: var(--danger);
}

.stat-card.info .stat-value {
  color: var(--info);
}

.card {
  background: var(--surface);
  border-radius: var(--radius-md);
  padding: var(--space-6);
  border: 1px solid var(--border);
  margin-bottom: var(--space-6);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--border);
}

.card-title {
  font-size: var(--text-lg);
  font-weight: 600;
  color: var(--text);
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: var(--surface-muted);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
}

th {
  text-align: left;
  padding: var(--space-3) var(--space-4);
  font-weight: 600;
  color: var(--text-muted);
  font-size: var(--text-xs);
}

td {
  padding: var(--space-3) var(--space-4);
  border-top: 1px solid var(--surface-muted);
  color: var(--text-secondary);
  font-size: var(--text-sm);
  font-variant-numeric: tabular-nums;
}

tbody tr {
  transition: background-color 150ms ease;
}

tbody tr:hover {
  background: var(--row-hover);
}

.badge {
  display: inline-block;
  padding: var(--space-1) var(--space-2);
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  font-weight: 500;
}

.badge.success,
.badge.increasing { background: var(--success-soft); color: var(--success-strong); }
.badge.warning,
.badge.medium { background: var(--warning-soft); color: var(--warning-strong); }
.badge.danger,
.badge.decreasing,
.badge.high { background: var(--danger-soft); color: var(--danger-strong); }
.badge.info,
.badge.low { background: var(--info-soft); color: var(--info-strong); }
.badge.stable { background: var(--neutral-soft); color: var(--neutral-strong); }

.loading {
  text-align: center;
  padding: var(--space-8);
  color: var(--text-muted);
  font-size: var(--text-base);
}

.error {
  background: var(--danger-surface);
  border: 1px solid var(--danger-border);
  color: var(--danger-strong);
  padding: var(--space-4);
  border-radius: var(--radius-sm);
  margin: var(--space-4) 0;
  font-size: var(--text-base);
}
</style>
