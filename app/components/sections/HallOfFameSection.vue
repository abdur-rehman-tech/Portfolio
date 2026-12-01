<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { ROLES } from '~/data/site'

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    gsap.from(el.querySelectorAll('.role'), {
      y: 80, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: 0.1,
      scrollTrigger: { trigger: el.querySelector('.masonry'), start: 'top 80%', once: true },
    })
  })
})
</script>

<template>
  <section id="experience" ref="root" class="section hof" data-theme="ink" aria-labelledby="hof-title">
    <TopoLines :seed="37" />

    <div class="wrap">
      <header class="head">
        <h2 id="hof-title" class="title" data-reveal>
          <span class="t-sans">Experience</span>
          <span class="t-serif accent">Hall of Fame</span>
        </h2>
        <p class="intro" data-reveal>
          From an internship wiring Jenkins into Kubernetes to securing production networks and pipelines.
          Every role below added a layer: automation, orchestration, then security.
        </p>
      </header>

      <ul class="masonry">
        <li v-for="(r, i) in ROLES" :key="r.company" class="role" :class="`r${i + 1}`">
          <article class="role-card" data-cursor>
            <div class="role-visual">
              <PlaceholderVisual :kind="r.visual" />
            </div>
            <div class="role-body">
              <p class="t-label period">{{ r.period }}</p>
              <h3 class="t-sans company">{{ r.company }}</h3>
              <p class="position">{{ r.role }}</p>
              <p v-if="r.note" class="note t-label">{{ r.note }}</p>
            </div>
            <span class="notch" aria-hidden="true">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M7 17 17 7M8 7h9v9" /></svg>
            </span>
          </article>
        </li>
      </ul>
    </div>
  </section>
</template>

<style scoped>
.hof { padding: 12vh 0 10vh; }

.head {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 5vw;
  align-items: end;
  margin-bottom: 6vh;
}

.title {
  display: flex;
  flex-direction: column;
  font-size: clamp(3.4rem, 8.4vw, 9.4rem);
}

.title .t-serif { font-style: italic; font-weight: 400; }

.intro {
  font-size: 1.125rem;
  color: var(--bone-soft);
  max-width: 30em;
}

/* masonry: staggered heights */
.masonry {
  list-style: none;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px 24px;
  align-items: start;
}

.r2 { margin-top: 64px; }
.r3 { margin-top: 32px; }
.r5 { margin-top: 64px; }

.role-card {
  --bd: var(--ink-3);
  position: relative;
  border: 1px solid var(--bd);
  border-radius: var(--radius-card);
  background: var(--ink-2);
  overflow: hidden;
  transition: border-color .3s ease;
}

.role-card:hover { --bd: var(--orange); }

.role-visual {
  aspect-ratio: 16 / 10;
  overflow: hidden;
}

.r1 .role-visual { aspect-ratio: 1; }
.r4 .role-visual { aspect-ratio: 1; }

.role-body {
  padding: 22px 22px 30px;
  padding-right: 84px;
  transition: transform .5s var(--ease-out);
}

.role-card:hover .role-body { transform: translateY(-6px); }

.period { color: var(--orange); margin-bottom: 10px; }
.company { font-size: clamp(1.8rem, 2.4vw, 2.4rem); margin-bottom: 6px; }
.position { color: var(--bone); font-size: 1.0625rem; }
.note { color: var(--bone-soft); margin-top: 10px; }

/* notched bottom-right corner with an arrow */
.notch {
  position: absolute;
  right: -1px;
  bottom: -1px;
  width: 64px;
  height: 64px;
  display: grid;
  place-items: center;
  background: var(--ink);
  border-top: 1px solid var(--bd);
  border-left: 1px solid var(--bd);
  border-top-left-radius: var(--radius-card);
  color: var(--orange);
  transition: border-color .3s ease;
}

.notch svg { transition: transform .5s var(--ease-out); }
.role-card:hover .notch svg { transform: rotate(45deg); }

@media (max-width: 1000px) {
  .masonry { grid-template-columns: 1fr 1fr; }
  .r3 { margin-top: 0; }
  .r4 { margin-top: 0; }
}

@media (max-width: 640px) {
  .head { grid-template-columns: 1fr; }
  .masonry { grid-template-columns: 1fr; }
  .masonry li { margin-top: 0 !important; }
}
</style>
