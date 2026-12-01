<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { LINKS } from '~/data/site'

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    gsap.fromTo(el.querySelector('.edge-l'), { yPercent: 12 }, {
      yPercent: -8, ease: 'none',
      scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true },
    })
    gsap.fromTo(el.querySelector('.edge-r'), { yPercent: -6 }, {
      yPercent: 10, ease: 'none',
      scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true },
    })
    gsap.fromTo(el.querySelector('.live'), { rotate: -22, scale: 0.6, opacity: 0 }, {
      rotate: -12, scale: 1, opacity: 1, duration: 1.1, ease: 'back.out(2)',
      scrollTrigger: { trigger: el.querySelector('.live'), start: 'top 80%', once: true },
    })
  })
})
</script>

<template>
  <section id="work" ref="root" class="section hours" data-theme="bone" aria-label="At work and after hours">
    <TopoLines :seed="31" />

    <img src="/assets/me-clean.webp" alt="" class="edge edge-l" loading="lazy" aria-hidden="true">
    <img src="/assets/me-clean.webp" alt="" class="edge edge-r" loading="lazy" aria-hidden="true">

    <div class="wrap grid">
      <div class="col" data-reveal>
        <h2 class="head">
          <span class="t-serif">At</span>
          <span class="t-sans">Work</span>
          <span class="live t-serif" aria-hidden="true">Live</span>
        </h2>
        <p class="desc">DevSecOps at AIIT Solutions: secure pipelines, hardened containers and monitored networks.</p>
        <a href="#experience" class="btn-square" aria-label="See my experience" data-cursor="View">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
        </a>
      </div>

      <div class="col" data-reveal>
        <h2 class="head">
          <span class="t-serif">After</span>
          <span class="t-sans">Hours</span>
        </h2>
        <p class="desc">ARTechOps clients, homelab builds and open repositories on GitHub.</p>
        <a :href="LINKS.github" target="_blank" rel="noopener noreferrer" class="btn-square" aria-label="Open my GitHub" data-cursor="Code">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
        </a>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hours {
  padding: 10vh 0;
}

.edge {
  position: absolute;
  top: 8%;
  height: 92%;
  width: auto;
  max-width: none;
  object-fit: contain;
  pointer-events: none;
  z-index: 0;
}

.edge-l { left: 0; transform: translateX(-52%); filter: grayscale(1) contrast(1.05); }
.edge-r { right: 0; transform: translateX(52%); }

.grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6vw;
  max-width: 1080px;
}

.col {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.head {
  position: relative;
  display: flex;
  flex-direction: column;
  font-size: clamp(3.6rem, 9vw, 10rem);
  margin-bottom: 24px;
}

.head .t-serif { font-style: italic; font-weight: 400; }

.live {
  position: absolute;
  right: -6%;
  top: 14%;
  color: var(--orange);
  font-style: italic;
  font-weight: 400;
  text-transform: none;
  font-size: 0.5em;
  transform: rotate(-12deg);
  pointer-events: none;
}

.desc {
  font-size: 1.125rem;
  max-width: 24em;
  margin-bottom: 28px;
  color: var(--ink-soft);
}

@media (max-width: 900px) {
  .grid { grid-template-columns: 1fr; gap: 72px; }
  .edge { height: 46%; top: auto; bottom: 0; opacity: 0.35; }
  .live { right: 4%; }
}
</style>
