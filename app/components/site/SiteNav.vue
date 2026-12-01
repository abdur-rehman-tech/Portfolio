<script setup lang="ts">
import { nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { LINKS, NAV_LINKS } from '~/data/site'

/** Theme of the section currently under the bar (set from pages/index.vue). */
const theme = useState<'bone' | 'ink' | 'orange'>('nav-theme', () => 'bone')
const open = ref(false)
const menuBtn = ref<HTMLButtonElement | null>(null)
const firstLink = ref<HTMLAnchorElement | null>(null)
const { $lenis } = useNuxtApp()

function toggle() { open.value = !open.value }
function close() { open.value = false }

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape' && open.value) {
    close()
    menuBtn.value?.focus()
  }
}

watch(open, async (v) => {
  if (v) $lenis?.stop()
  else $lenis?.start()
  document.documentElement.classList.toggle('menu-open', v)
  if (v) {
    await nextTick()
    setTimeout(() => firstLink.value?.focus({ preventScroll: true }), 350)
  }
})

onMounted(() => document.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  document.removeEventListener('keydown', onKey)
  document.documentElement.classList.remove('menu-open')
})

function setFirst(el: Element | null, i: number) {
  if (i === 0 && el instanceof HTMLAnchorElement) firstLink.value = el
}
</script>

<template>
  <header class="nav" :class="[`on-${open ? 'ink' : theme}`, { open }]">
    <a href="#top" class="logo" aria-label="Abdur Rehman, back to top" @click="close">
      <span class="logo-serif">ABDUR</span>
      <span class="logo-sans">REHMAN</span>
    </a>

    <div class="right">
      <a href="#contact" class="btn-pill hire" @click="close">Hire me</a>
      <button
        ref="menuBtn"
        type="button"
        class="menu-btn"
        :aria-expanded="open"
        aria-controls="site-menu"
        :aria-label="open ? 'Close menu' : 'Open menu'"
        @click="toggle"
      >
        <span class="bar b1" />
        <span class="bar b2" />
      </button>
    </div>
  </header>

  <nav
    id="site-menu"
    class="menu"
    :class="{ open }"
    aria-label="Site"
    :aria-hidden="!open"
    :inert="!open"
  >
    <TopoLines :seed="42" :drift="0" class="menu-topo" />
    <ol class="menu-links">
      <li v-for="(l, i) in NAV_LINKS" :key="l.href" :style="`--i: ${i}`">
        <a :ref="(el) => setFirst(el as Element | null, i)" :href="l.href" class="menu-link" @click="close">
          <span class="menu-num t-mono">{{ String(i + 1).padStart(2, '0') }}</span>
          <span class="t-sans">{{ l.label }}</span>
        </a>
      </li>
    </ol>
    <div class="menu-foot">
      <a :href="LINKS.github" target="_blank" rel="noopener noreferrer" class="link-line t-label">GitHub</a>
      <a :href="LINKS.linkedin" target="_blank" rel="noopener noreferrer" class="link-line t-label">LinkedIn</a>
      <a :href="LINKS.site" target="_blank" rel="noopener noreferrer" class="link-line t-label">artechops.com</a>
      <a :href="`mailto:${LINKS.email}`" class="link-line t-label">{{ LINKS.email }}</a>
    </div>
  </nav>
</template>

<style scoped>
.nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  height: var(--nav-h);
  padding: 0 var(--pad);
  display: flex;
  align-items: center;
  justify-content: space-between;
  color: var(--ink);
  transition: color .35s ease;
  pointer-events: none;
}

.nav > * { pointer-events: auto; }
.nav.on-ink { color: var(--bone); }
.nav.on-orange { color: var(--ink); }

/* ---- logo ---- */
.logo {
  display: inline-flex;
  flex-direction: column;
  min-height: 44px;
  justify-content: center;
  text-decoration: none;
  line-height: 0.86;
}

.logo-serif {
  font-family: var(--font-serif);
  font-weight: 500;
  font-size: 1.05rem;
  letter-spacing: 0.04em;
}

.logo-sans {
  font-family: var(--font-sans);
  font-weight: 900;
  font-stretch: 75%;
  font-size: 1.45rem;
  letter-spacing: -0.005em;
}

/* ---- right ---- */
.right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.on-orange .hire { background: var(--ink); color: var(--bone); }

.menu-btn {
  position: relative;
  width: 46px;
  height: 46px;
  border: 1.5px solid currentColor;
  border-radius: 8px;
  background: transparent;
  cursor: pointer;
  transition: border-color .3s ease;
}

.menu-btn:hover { border-color: var(--orange); }

.bar {
  position: absolute;
  left: 12px;
  right: 12px;
  height: 2px;
  background: currentColor;
  transition: transform .5s var(--ease-menu);
}

.b1 { top: 17px; }
.b2 { top: 25px; }
.open .b1 { transform: translateY(4px) rotate(45deg); }
.open .b2 { transform: translateY(-4px) rotate(-45deg); }

/* ---- overlay ---- */
.menu {
  position: fixed;
  inset: 0;
  z-index: 990;
  background: var(--ink);
  color: var(--bone);
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: calc(var(--nav-h) + 24px) var(--pad) 32px;
  clip-path: inset(0 0 100% 0);
  transition: clip-path .75s var(--ease-menu);
  overflow-y: auto;
}

.menu.open { clip-path: inset(0 0 0 0); }

.menu-links {
  position: relative;
  z-index: 1;
  list-style: none;
}

.menu-link {
  display: flex;
  align-items: baseline;
  gap: 18px;
  min-height: 44px;
  text-decoration: none;
  font-size: clamp(2.6rem, 8.6vh, 6.2rem);
  transform: translateY(60%);
  opacity: 0;
  transition: transform .8s var(--ease-menu), opacity .5s ease, color .25s ease;
  transition-delay: calc(var(--i) * 45ms + 120ms);
}

.open .menu-link { transform: none; opacity: 1; }
.menu-link:hover { color: var(--orange); }
.menu-num { color: var(--orange-muted); }

.menu-foot {
  position: relative;
  z-index: 1;
  display: flex;
  flex-wrap: wrap;
  gap: 4px 28px;
  margin-top: 36px;
  color: var(--bone-soft);
}

.menu-foot a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
}

.menu-topo { color: var(--bone); }

@media (max-width: 600px) {
  .hire { padding: 0 16px; min-height: 44px; }
}
</style>
