<script setup lang="ts">
/**
 * Orange follower for fine pointers. Grows into a ring over interactive
 * elements and shows a short label for [data-cursor="label"] targets.
 * The native cursor stays visible (accessibility).
 */
import { gsap } from 'gsap'
import { onBeforeUnmount, onMounted, ref } from 'vue'

const el = ref<HTMLElement | null>(null)
const label = ref('')
const active = ref(false)
const hovering = ref(false)

let cleanup: (() => void) | null = null

onMounted(() => {
  const node = el.value
  if (!node) return
  if (!window.matchMedia(`${MQ.fine} and ${MQ.motion}`).matches) return
  active.value = true

  const xTo = gsap.quickTo(node, 'x', { duration: 0.45, ease: 'power3' })
  const yTo = gsap.quickTo(node, 'y', { duration: 0.45, ease: 'power3' })

  const move = (e: PointerEvent) => {
    if (e.pointerType !== 'mouse') return
    xTo(e.clientX)
    yTo(e.clientY)
  }
  const over = (e: PointerEvent) => {
    const t = (e.target as Element | null)?.closest<HTMLElement>('a, button, [data-cursor]')
    hovering.value = !!t
    label.value = t?.dataset.cursor ?? ''
  }
  const leave = () => { hovering.value = false; label.value = '' }

  window.addEventListener('pointermove', move, { passive: true })
  document.addEventListener('pointerover', over, { passive: true })
  document.documentElement.addEventListener('pointerleave', leave)
  cleanup = () => {
    window.removeEventListener('pointermove', move)
    document.removeEventListener('pointerover', over)
    document.documentElement.removeEventListener('pointerleave', leave)
    gsap.killTweensOf(node)
  }
})

onBeforeUnmount(() => cleanup?.())
</script>

<template>
  <div
    ref="el"
    class="cursor"
    :class="{ on: active, hover: hovering, labelled: !!label }"
    aria-hidden="true"
  >
    <span class="dot">{{ label }}</span>
  </div>
</template>

<style scoped>
.cursor {
  position: fixed;
  left: 0;
  top: 0;
  z-index: 10000;
  pointer-events: none;
  display: none;
}

.cursor.on { display: block; }

.dot {
  position: absolute;
  left: 0;
  top: 0;
  width: 12px;
  height: 12px;
  margin: -6px 0 0 -6px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  background: var(--orange);
  color: var(--ink);
  font-family: var(--font-sans);
  font-weight: 800;
  font-size: 0;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  transition: transform .4s var(--ease-out), background-color .25s ease, border-color .25s ease, font-size .2s ease;
}

.hover .dot {
  transform: scale(3.2);
  background: transparent;
  border: 1px solid var(--orange);
}

.labelled .dot {
  width: 76px;
  height: 76px;
  margin: -38px 0 0 -38px;
  transform: none;
  background: var(--orange);
  border: 0;
  font-size: 0.6875rem;
}
</style>
