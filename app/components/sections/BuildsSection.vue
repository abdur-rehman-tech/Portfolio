<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { BUILDS } from '~/data/site'

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    gsap.from(el.querySelectorAll('.build'), {
      y: 90, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: 0.12,
      scrollTrigger: { trigger: el.querySelector('.grid'), start: 'top 80%', once: true },
    })
  })
})
</script>

<template>
  <section id="builds" ref="root" class="section builds" data-theme="ink" aria-labelledby="builds-title">
    <TopoLines :seed="41" />
    <div class="wrap">
      <h2 id="builds-title" class="title" data-reveal>
        <span class="t-serif accent">Selected</span>
        <span class="t-sans">Builds</span>
      </h2>

      <ol class="grid">
        <li v-for="(b, i) in BUILDS" :key="b.title" class="build" data-cursor>
          <span class="num t-serif" aria-hidden="true">{{ String(i + 1).padStart(2, '0') }}</span>
          <h3 class="t-sans name">{{ b.title }}</h3>
          <p class="desc">{{ b.description }}</p>
          <ul class="tags" :aria-label="`Tools used in ${b.title}`">
            <li v-for="t in b.tags" :key="t" class="t-label">{{ t }}</li>
          </ul>
        </li>
      </ol>
    </div>
  </section>
</template>

<style scoped>
.builds {
  background: var(--ink-deep);
  padding: 10vh 0;
}

.title {
  display: flex;
  flex-wrap: wrap;
  gap: 0 0.25em;
  font-size: clamp(3.4rem, 8.4vw, 9.4rem);
  margin-bottom: 5vh;
}

.title .t-serif { font-style: italic; font-weight: 400; }

.grid {
  list-style: none;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.build {
  position: relative;
  display: flex;
  flex-direction: column;
  min-height: 280px;
  padding: 32px;
  border: 1px solid var(--ink-3);
  border-radius: var(--radius-card);
  background: var(--ink);
  color: var(--bone);
  transition: background-color .45s var(--ease-out), color .3s ease, border-color .3s ease, transform .5s var(--ease-out);
}

.build:hover {
  background: var(--orange);
  border-color: var(--orange);
  color: var(--ink);
  transform: translateY(-6px);
}

.num {
  font-size: clamp(5rem, 8vw, 8.5rem);
  font-weight: 400;
  line-height: 0.8;
  color: var(--orange-muted);
  margin-bottom: auto;
  transition: color .3s ease;
}

.build:hover .num { color: var(--ink); }

.name { font-size: clamp(1.9rem, 2.6vw, 2.7rem); margin: 34px 0 12px; }
.desc { font-size: 1.0625rem; max-width: 30em; opacity: 0.86; margin-bottom: 22px; }

.tags {
  list-style: none;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tags li {
  padding: 6px 12px;
  border: 1px solid currentColor;
  border-radius: 999px;
  opacity: 0.8;
}

@media (max-width: 800px) {
  .grid { grid-template-columns: 1fr; }
  .build { min-height: 340px; padding: 26px; }
}
</style>
