<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { PORTRAIT } from '~/data/site'

const root = ref<HTMLElement | null>(null)
const row1 = 'SURICATA + ZEEK ACROSS 8 SERVERS ·'
const row2 = 'CI/CD FOR PRODUCTION SAAS PLATFORMS · ON-PREM TO CLOUD MIGRATIONS · ARTECHOPS ·'

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    // Bone -> ink as the section arrives
    gsap.fromTo(el.querySelector('.ink-fill'), { opacity: 0 }, {
      opacity: 1,
      ease: 'none',
      scrollTrigger: { trigger: el, start: 'top 85%', end: 'top 15%', scrub: true },
    })

    // Rows drift in opposite directions while the section crosses the viewport
    const drift = { trigger: el, start: 'top bottom', end: 'bottom top', scrub: 0.8 }
    gsap.fromTo(el.querySelector('.row-1 .row-inner'), { xPercent: 0 }, { xPercent: -33.33, ease: 'none', scrollTrigger: drift })
    gsap.fromTo(el.querySelector('.row-2 .row-inner'), { xPercent: -33.33 }, { xPercent: 0, ease: 'none', scrollTrigger: drift })

    // Card settles from a slight zoom
    gsap.fromTo(el.querySelector('.card'), { scale: 1.12 }, {
      scale: 1,
      ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 80%', end: 'top 10%', scrub: 0.8 },
    })
  })
})
</script>

<template>
  <section id="message" ref="root" class="section message" data-theme="ink" aria-labelledby="message-title">
    <div class="ink-fill" aria-hidden="true" />
    <TopoLines :seed="11" />

    <div class="stage">
      <p class="label t-label">
        <span class="mono t-serif" aria-hidden="true">AR</span>
        <span id="message-title">Message from Rehman</span>
      </p>

      <div class="row row-1 t-serif" aria-hidden="true"><div class="row-inner"><span v-for="i in 3" :key="i">{{ row1 }}&nbsp;</span></div></div>

      <figure class="card">
        <img
          src="/assets/hero-clean.webp"
          alt="Abdur Rehman, grayscale portrait"
          class="card-img"
          :width="PORTRAIT.w"
          :height="PORTRAIT.h"
          loading="lazy"
        >
      </figure>

      <div class="row row-2 t-sans" aria-hidden="true"><div class="row-inner"><span v-for="i in 3" :key="i">{{ row2 }}&nbsp;</span></div></div>
      <p class="sr-only">Suricata and Zeek across 8 servers. CI/CD for production SaaS platforms. On-prem to cloud migrations. ARTechOps.</p>
    </div>
  </section>
</template>

<style scoped>
.message {
  background: var(--bone);
  color: var(--bone);
}

.ink-fill {
  position: absolute;
  inset: 0;
  background: var(--ink);
}

.stage {
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 3vh;
  padding: calc(var(--nav-h) + 16px) 0 6vh;
}

.label {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--bone);
  white-space: nowrap;
}

.mono {
  display: inline-grid;
  place-items: center;
  width: 34px;
  height: 34px;
  border: 1px solid var(--orange);
  border-radius: 50%;
  font-size: 0.8rem;
  color: var(--orange);
}

/* ---- rows: above and below the card, never behind it ---- */
.row {
  width: 100%;
  white-space: nowrap;
  overflow: hidden;
  pointer-events: none;
}

.row-inner { display: inline-flex; will-change: transform; }

.row-1 {
  font-size: clamp(2.4rem, 7vw, 7.5rem);
  color: var(--orange-muted);
  font-style: italic;
  font-weight: 400;
}

.row-2 {
  font-size: clamp(2.4rem, 7vw, 7.5rem);
  color: var(--bone);
}

/* ---- card: one image, nothing stacked on top ---- */
.card {
  position: relative;
  width: min(28vw, 340px);
  aspect-ratio: 3 / 4;
  overflow: hidden;
  border-radius: 18px;
  background: var(--ink-2);
  will-change: transform;
}

.card-img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 50% 12%;
  filter: grayscale(1) contrast(1.05);
}

@media (max-width: 900px) {
  .card { width: min(64vw, 300px); }
}
</style>
