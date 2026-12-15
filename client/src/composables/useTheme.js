import { ref, watch } from 'vue'

// Shared theme state (singleton pattern, like useFilters).
// The index.html inline script sets the initial data-theme before first paint;
// this module takes over from there and must use the same resolution logic.
const STORAGE_KEY = 'app-theme'

const readStored = () => {
  try {
    const v = localStorage.getItem(STORAGE_KEY)
    return v === 'light' || v === 'dark' ? v : null
  } catch (e) {
    return null
  }
}

const mql = typeof window !== 'undefined' && window.matchMedia
  ? window.matchMedia('(prefers-color-scheme: dark)')
  : null
const systemTheme = () => (mql && mql.matches ? 'dark' : 'light')

// An explicit choice (saved in localStorage) always wins over the system.
let hasExplicitChoice = readStored() !== null
const theme = ref(readStored() || systemTheme())

// Reflect on <html>; sync flush so the attribute never lags the ref.
watch(theme, (value) => {
  document.documentElement.dataset.theme = value
}, { immediate: true, flush: 'sync' })

// Until the user picks a theme themselves, follow live OS preference changes.
// Once they toggle, hasExplicitChoice stops us from overriding their choice.
if (mql) {
  mql.addEventListener('change', () => {
    if (!hasExplicitChoice) theme.value = systemTheme()
  })
}

export function useTheme() {
  const toggleTheme = () => {
    theme.value = theme.value === 'dark' ? 'light' : 'dark'
    hasExplicitChoice = true
    try { localStorage.setItem(STORAGE_KEY, theme.value) } catch (e) { /* ignore */ }
  }

  return { theme, toggleTheme }
}
