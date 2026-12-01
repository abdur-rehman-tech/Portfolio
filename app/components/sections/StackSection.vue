<script setup lang="ts">
import { ref } from 'vue'
import { STACK } from '~/data/site'

const root = ref<HTMLElement | null>(null)
const half = Math.ceil(STACK.length / 2)
const rowA = STACK.slice(0, half)
const rowB = STACK.slice(half)
</script>

<template>
  <section id="stack" ref="root" class="section stack" data-theme="bone" aria-labelledby="stack-title">
    <TopoLines :seed="53" />
    <div class="wrap head">
      <h2 id="stack-title" class="title t-sans" data-reveal>Stack <span class="t-serif amp">&amp;</span> Tools</h2>
    </div>

    <div class="rows">
      <MarqueeTrack :items="[...rowA, ...rowB]" :speed="38" class="m m1" />
      <MarqueeTrack :items="[...rowB, ...rowA]" :speed="46" reverse variant="serif" class="m m2" />
    </div>
  </section>
</template>

<style scoped>
.stack { padding: 9vh 0 8vh; }

.head {
  position: relative;
  display: grid;
  place-items: center;
  margin-bottom: 4vh;
}

.title {
  position: relative;
  z-index: 1;
  font-size: clamp(3.4rem, 10vw, 11rem);
  text-align: center;
}

.amp { font-style: italic; font-weight: 400; }

.rows {
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.m {
  font-size: clamp(2.6rem, 6vw, 6.5rem);
  line-height: 1.05;
  padding: 10px 0;
  border-top: 1px solid var(--bone-3);
}

.m2 { border-bottom: 1px solid var(--bone-3); color: var(--ink-soft); }
</style>
