<script setup lang="ts">
/**
 * Placeholder visuals for cards (server room / dashboard stand-ins).
 * Ink, bone and orange only. Swap any card for a real photo by replacing this
 * component with an <img> (see README).
 */
import type { VisualKind } from '~/data/site'

withDefaults(defineProps<{ kind: VisualKind; tone?: 'ink' | 'bone' }>(), { tone: 'ink' })

const bars = [42, 68, 51, 80, 62, 90, 73, 58, 84, 66, 77, 95]
</script>

<template>
  <div class="vis" :class="[`k-${kind}`, `t-${tone}`]" data-placeholder="visual" aria-hidden="true">
    <!-- dashboard -->
    <svg v-if="kind === 'dashboard'" viewBox="0 0 400 260" preserveAspectRatio="none">
      <g class="grid">
        <line v-for="i in 5" :key="i" x1="20" :x2="380" :y1="30 + i * 38" :y2="30 + i * 38" />
      </g>
      <rect v-for="(b, i) in bars" :key="i" :x="28 + i * 29" :y="220 - b * 1.8" width="16" :height="b * 1.8" :class="{ hot: i === 11 }" />
      <polyline class="line" points="28,150 70,120 110,135 150,90 190,104 230,70 270,82 310,46 350,60 380,30" />
      <text x="20" y="22" class="lbl">p95 latency · requests/s</text>
    </svg>

    <!-- server rack -->
    <svg v-else-if="kind === 'rack'" viewBox="0 0 240 320" preserveAspectRatio="xMidYMid meet">
      <rect x="40" y="16" width="160" height="290" rx="6" class="frame" />
      <g v-for="u in 9" :key="u">
        <rect x="52" :y="22 + u * 30" width="136" height="22" rx="2" class="unit" />
        <circle cx="64" :cy="33 + u * 30" r="3" :class="u % 3 === 0 ? 'led-hot' : 'led'" />
        <circle cx="76" :cy="33 + u * 30" r="3" class="led" />
        <line x1="96" :x2="176" :y1="33 + u * 30" :y2="33 + u * 30" class="vent" />
      </g>
    </svg>

    <!-- cloud / AWS -->
    <svg v-else-if="kind === 'cloud'" viewBox="0 0 400 260">
      <path class="cloud" d="M110 190h190a46 46 0 0 0 0-92 70 70 0 0 0-132-14 52 52 0 0 0-58 106z" />
      <g class="nodes">
        <rect x="120" y="212" width="40" height="26" rx="3" />
        <rect x="180" y="212" width="40" height="26" rx="3" class="hot" />
        <rect x="240" y="212" width="40" height="26" rx="3" />
      </g>
      <text x="200" y="150" text-anchor="middle" class="big">AWS</text>
    </svg>

    <!-- devsecops: shield + check, same frame as the hexagon (y 40..196) -->
    <svg v-else-if="kind === 'shield'" viewBox="0 0 400 260">
      <path class="shield" d="M200 40 L264 64 V118 C264 158 238 182 200 196 C162 182 136 158 136 118 V64 Z" />
      <polyline class="check" points="170,120 192,142 232,98" />
      <circle cx="200" cy="74" r="9" class="hot" />
      <text x="200" y="236" text-anchor="middle" class="lbl">TRIVY · COSIGN · SONARQUBE</text>
    </svg>

    <!-- kubernetes -->
    <svg v-else-if="kind === 'k8s'" viewBox="0 0 400 260">
      <polygon class="hex" points="200,40 268,79 268,157 200,196 132,157 132,79" />
      <g class="pods">
        <circle v-for="(p, i) in [[200,118],[160,96],[240,96],[160,140],[240,140],[200,74],[200,162]]" :key="i" :cx="p[0]" :cy="p[1]" r="13" :class="{ hot: i === 0 }" />
      </g>
      <text x="200" y="236" text-anchor="middle" class="lbl">HPA · VPA · HELM</text>
    </svg>

    <!-- pipeline -->
    <svg v-else-if="kind === 'pipeline'" viewBox="0 0 400 260">
      <line x1="40" y1="130" x2="360" y2="130" class="pipe" />
      <g v-for="(s, i) in ['BUILD', 'TEST', 'SCAN', 'DEPLOY']" :key="s">
        <circle :cx="60 + i * 93" cy="130" r="20" :class="{ hot: i === 3 }" class="stage" />
        <text :x="60 + i * 93" y="180" text-anchor="middle" class="lbl">{{ s }}</text>
      </g>
      <text x="40" y="60" class="lbl">JENKINS · DOCKER · K8S</text>
    </svg>

    <!-- campus -->
    <svg v-else viewBox="0 0 400 260">
      <path class="roof" d="M60 110 200 50l140 60z" />
      <g class="cols">
        <rect v-for="i in 6" :key="i" :x="84 + (i - 1) * 46" y="118" width="18" height="86" />
      </g>
      <rect x="56" y="204" width="288" height="14" class="base" />
      <text x="200" y="246" text-anchor="middle" class="lbl">BS INFORMATION TECHNOLOGY</text>
    </svg>
  </div>
</template>

<style scoped>
.vis {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  display: grid;
  place-items: center;
}

.t-ink { background: var(--ink-2); color: var(--bone); --stroke: var(--bone-soft); --fill: var(--ink-3); }
.t-bone { background: var(--bone-2); color: var(--ink); --stroke: var(--ink-soft); --fill: var(--bone-3); }

svg { width: 88%; height: 82%; }


/* shared svg styling */
.grid line { stroke: var(--fill); stroke-width: 1; }
rect, circle, polygon, path { fill: var(--fill); }
.hot, .led-hot { fill: var(--orange); }
.line { fill: none; stroke: var(--orange); stroke-width: 2.5; }
.lbl { fill: var(--stroke); font-family: var(--font-mono); font-size: 12px; letter-spacing: 0.08em; }
.big { fill: currentColor; font-family: var(--font-sans); font-weight: 900; font-stretch: 75%; font-size: 44px; }
.frame { fill: none; stroke: var(--stroke); stroke-width: 2; }
.unit { fill: var(--fill); }
.led { fill: var(--stroke); }
.vent { stroke: var(--stroke); stroke-width: 1; stroke-dasharray: 3 4; }
.cloud { fill: none; stroke: currentColor; stroke-width: 3; }
.nodes rect { fill: var(--fill); }
.hex { fill: none; stroke: currentColor; stroke-width: 2.5; }
.shield { fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linejoin: round; }
.check { fill: none; stroke: currentColor; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
.pipe { stroke: var(--stroke); stroke-width: 2; stroke-dasharray: 6 6; }
.stage { fill: var(--fill); stroke: currentColor; stroke-width: 2; }
.roof, .cols rect, .base { fill: var(--fill); stroke: currentColor; stroke-width: 2; }
</style>
