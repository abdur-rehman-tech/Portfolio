<script setup lang="ts">
/** Infinite CSS marquee. The list is read once by screen readers. */
withDefaults(defineProps<{
  items: readonly string[]
  /** Seconds for one full loop. */
  speed?: number
  reverse?: boolean
  variant?: 'sans' | 'serif'
}>(), {
  speed: 40,
  reverse: false,
  variant: 'sans',
})
</script>

<template>
  <div class="marquee" :class="[`v-${variant}`, { reverse }]" :style="`--speed: ${speed}s`">
    <ul class="sr-only">
      <li v-for="item in items" :key="item">{{ item }}</li>
    </ul>
    <div class="track" aria-hidden="true">
      <div v-for="copy in 2" :key="copy" class="group">
        <span v-for="item in items" :key="`${copy}-${item}`" class="item">
          {{ item }}
          <AsteriskIcon class="sep" />
        </span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.marquee {
  overflow: hidden;
  white-space: nowrap;
  user-select: none;
}

.track {
  display: flex;
  width: max-content;
  animation: marquee var(--speed) linear infinite;
}

.reverse .track { animation-direction: reverse; }

.group { display: flex; }

.item {
  display: inline-flex;
  align-items: center;
  gap: 0.45em;
  padding-right: 0.45em;
}

.v-sans .item {
  font-family: var(--font-sans);
  font-weight: 900;
  font-stretch: 75%;
  text-transform: uppercase;
}

.v-serif .item {
  font-family: var(--font-serif);
  font-weight: 500;
  text-transform: uppercase;
}

.sep {
  color: var(--orange);
  font-size: 0.6em;
}

@keyframes marquee {
  from { transform: translate3d(0, 0, 0); }
  to { transform: translate3d(-50%, 0, 0); }
}

@media (prefers-reduced-motion: reduce) {
  .track { animation: none; }
}
</style>
