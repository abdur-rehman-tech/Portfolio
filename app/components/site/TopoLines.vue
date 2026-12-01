<script setup lang="ts">
/**
 * Faint topographic contour lines. Paths are generated deterministically from
 * `seed` (same output on server and client) and drift slightly on scroll.
 */
import { gsap } from 'gsap'
import { ref } from 'vue'

const props = withDefaults(defineProps<{
  seed?: number
  /** Drift distance in % of the layer height (scrubbed across the section). */
  drift?: number
}>(), {
  seed: 1,
  drift: 6,
})

const VB_W = 1440
const VB_H = 900
const RINGS = 9
const SAMPLES = 64

function rand(seed: number): () => number {
  let s = seed * 9301 + 49297
  return () => {
    s = (s * 9301 + 49297) % 233280
    return s / 233280
  }
}

function ring(cx: number, cy: number, r: number, phase: number, k: number): string {
  const pts: Array<[number, number]> = []
  for (let i = 0; i < SAMPLES; i++) {
    const a = (i / SAMPLES) * Math.PI * 2
    const n = Math.sin(a * 3 + phase) * 0.12
      + Math.sin(a * 5 - phase * 1.7 + k * 0.6) * 0.06
      + Math.sin(a * 2 + k * 0.35) * 0.08
    const rr = r * (1 + n)
    pts.push([cx + Math.cos(a) * rr * 1.35, cy + Math.sin(a) * rr])
  }
  // Catmull-Rom -> cubic Bézier, closed
  let d = `M${pts[0]![0].toFixed(1)},${pts[0]![1].toFixed(1)}`
  for (let i = 0; i < SAMPLES; i++) {
    const p0 = pts[(i - 1 + SAMPLES) % SAMPLES]!
    const p1 = pts[i]!
    const p2 = pts[(i + 1) % SAMPLES]!
    const p3 = pts[(i + 2) % SAMPLES]!
    const c1x = p1[0] + (p2[0] - p0[0]) / 6
    const c1y = p1[1] + (p2[1] - p0[1]) / 6
    const c2x = p2[0] - (p3[0] - p1[0]) / 6
    const c2y = p2[1] - (p3[1] - p1[1]) / 6
    d += `C${c1x.toFixed(1)},${c1y.toFixed(1)} ${c2x.toFixed(1)},${c2y.toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`
  }
  return d + 'Z'
}

const r = rand(props.seed)
const paths: string[] = []
for (let c = 0; c < 2; c++) {
  const cx = VB_W * (0.15 + r() * 0.7)
  const cy = VB_H * (0.2 + r() * 0.6)
  const base = 40 + r() * 30
  const phase = r() * 6.28
  for (let k = 1; k <= RINGS; k++) paths.push(ring(cx, cy, base * k, phase + k * 0.18, k))
}

const root = ref<SVGSVGElement | null>(null)
const host = ref<HTMLElement | null>(null)

useScrollFx(host, (mm) => {
  mm.add(MQ.motion, () => {
    const svg = root.value
    const section = host.value?.parentElement
    if (!svg || !section) return
    gsap.fromTo(svg, { yPercent: -props.drift }, {
      yPercent: props.drift,
      ease: 'none',
      scrollTrigger: { trigger: section, start: 'top bottom', end: 'bottom top', scrub: true },
    })
  })
})
</script>

<template>
  <div ref="host" class="topo" aria-hidden="true">
    <svg ref="root" :viewBox="`0 0 ${VB_W} ${VB_H}`" preserveAspectRatio="xMidYMid slice">
      <path v-for="(d, i) in paths" :key="i" :d="d" />
    </svg>
  </div>
</template>

<style scoped>
.topo {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
  z-index: 0;
}

svg {
  position: absolute;
  inset: -10% 0;
  width: 100%;
  height: 120%;
  max-width: none;
  fill: none;
  stroke: currentColor;
  stroke-width: 1;
  vector-effect: non-scaling-stroke;
  opacity: 0.09;
}

svg path { vector-effect: non-scaling-stroke; }
</style>
