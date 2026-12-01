<script setup lang="ts">
/**
 * Hero portrait with a cursor reveal: the clean photo is the base, the robot helmet
 * (same 1086 x 1328 canvas, so it lines up pixel for pixel) sits on top and is only
 * visible inside a soft circle that follows the pointer with easing.
 *
 * Outside the head the two images are identical (same shirt, transparent background),
 * so the helmet only ever shows where the circle passes over the face.
 *
 * Fine pointer: circle follows the mouse, grows in on enter, shrinks out on leave.
 * Touch / no hover: circle drifts slowly left and right across the face.
 * prefers-reduced-motion: clean photo only.
 *
 * The helmet images are optional and not committed (unlicensed source). They live in
 * app/assets/hero/ and are picked up with import.meta.glob, so a checkout without them
 * still builds: the helmet layer is simply not rendered and no listeners are attached.
 */
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { PORTRAIT } from '~/data/site'

// Optional helmet layer: {} when the files are absent, so nothing is imported or requested.
const helmetFiles = import.meta.glob<string>('~/assets/hero/hero-helmet.*', { eager: true, query: '?url', import: 'default' })
const pick = (ext: string) => Object.entries(helmetFiles).find(([path]) => path.endsWith(`.${ext}`))?.[1]
const helmet = { webp: pick('webp'), fallback: pick('png') ?? pick('jpg') ?? pick('webp') }
const hasHelmet = !!helmet.fallback

const RADIUS = 230      // CSS px, visible circle radius at rest
const FOLLOW = 0.12     // lerp factor per 60fps frame
const FACE = { x: 550 / PORTRAIT.w, y: 400 / PORTRAIT.h }  // face centre on the canvas

const wrap = ref<HTMLElement | null>(null)
const agent = ref<HTMLElement | null>(null)

let host: HTMLElement | null = null
let raf = 0
let last = 0
let x = 0, y = 0, tx = 0, ty = 0   // current / target, px inside the portrait box
let r = 0, tr = 0                  // current / target radius
let auto = false
let clock = 0
let inView = true
let io: IntersectionObserver | null = null

function box() { return wrap.value!.getBoundingClientRect() }

function frame(t: number) {
  raf = 0
  const dt = last ? Math.min(50, t - last) : 16.7
  last = t
  const k = 1 - Math.pow(1 - FOLLOW, dt / 16.7)

  if (auto) {
    clock += dt / 1000
    const b = box()
    const s = b.width / PORTRAIT.w
    tx = b.width * FACE.x + Math.sin(clock * 0.5) * 230 * s
    ty = b.height * FACE.y + Math.sin(clock * 0.9) * 40 * s
    tr = RADIUS * Math.max(0.6, s * 1.4)
  }

  x += (tx - x) * k
  y += (ty - y) * k
  r += (tr - r) * k

  const el = agent.value
  if (el) {
    el.style.setProperty('--mx', `${x.toFixed(1)}px`)
    el.style.setProperty('--my', `${y.toFixed(1)}px`)
    el.style.setProperty('--r', `${Math.max(0, r).toFixed(1)}px`)
  }

  // keep running while moving, visible, or in auto mode
  if (auto || Math.abs(tx - x) > 0.3 || Math.abs(ty - y) > 0.3 || Math.abs(tr - r) > 0.3) schedule()
}

function schedule() {
  if (!raf && inView) raf = requestAnimationFrame(frame)
}

function onMove(e: PointerEvent) {
  if (e.pointerType !== 'mouse' && e.pointerType !== 'pen') return
  auto = false   // a real mouse is present (also on touch laptops): follow it
  const b = box()
  tx = e.clientX - b.left
  ty = e.clientY - b.top
  if (r < 1) { x = tx; y = ty }   // start where the pointer is, then grow
  tr = RADIUS
  schedule()
}

function onLeave(e: PointerEvent) {
  if (e.pointerType !== 'mouse' && e.pointerType !== 'pen') return
  tr = 0
  schedule()
}

onMounted(() => {
  if (!hasHelmet || !wrap.value || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  agent.value?.classList.add('on')
  auto = !window.matchMedia('(hover: hover) and (pointer: fine)').matches

  io = new IntersectionObserver(([e]) => {
    inView = !!e?.isIntersecting
    if (inView && auto) schedule()
  })
  io.observe(wrap.value)

  if (auto) schedule()
  host = wrap.value.closest('section')
  host?.addEventListener('pointermove', onMove, { passive: true })
  host?.addEventListener('pointerleave', onLeave, { passive: true })
})

onBeforeUnmount(() => {
  if (raf) cancelAnimationFrame(raf)
  io?.disconnect()
  host?.removeEventListener('pointermove', onMove)
  host?.removeEventListener('pointerleave', onLeave)
})
</script>

<template>
  <div ref="wrap" class="portrait" :style="`--ar: ${PORTRAIT.w} / ${PORTRAIT.h}`">
    <picture>
      <source srcset="/assets/hero-clean.webp" type="image/webp">
      <img
        src="/assets/hero-clean.png"
        alt="Abdur Rehman, head-and-shoulders portrait in a navy t-shirt"
        :width="PORTRAIT.w"
        :height="PORTRAIT.h"
        class="img"
        fetchpriority="high"
      >
    </picture>

    <!-- Robot helmet: same canvas, hidden except inside the cursor circle -->
    <picture v-if="hasHelmet" ref="agent" class="agent" aria-hidden="true">
      <source v-if="helmet.webp" :srcset="helmet.webp" type="image/webp">
      <img
        :src="helmet.fallback"
        alt=""
        aria-hidden="true"
        :width="PORTRAIT.w"
        :height="PORTRAIT.h"
        class="img"
        decoding="async"
      >
    </picture>
  </div>
</template>

<style scoped>
.portrait {
  position: relative;
  aspect-ratio: var(--ar);
  user-select: none;
}

.img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  pointer-events: none;
  -webkit-user-drag: none;
}

/* Hidden until JS turns it on (no-JS and reduced motion: clean photo only). */
.agent {
  position: absolute;
  inset: 0;
  display: none;
  pointer-events: none;
  --mx: 50%;
  --my: 30%;
  --r: 0px;
  -webkit-mask-image: radial-gradient(circle var(--r) at var(--mx) var(--my), #000 55%, transparent 100%);
  mask-image: radial-gradient(circle var(--r) at var(--mx) var(--my), #000 55%, transparent 100%);
}

.agent.on { display: block; }
</style>
