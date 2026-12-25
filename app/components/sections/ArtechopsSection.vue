<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { LINKS, SERVICES } from '~/data/site'

const root = ref<HTMLElement | null>(null)
const tilts = [-9, 7, -5, 11]

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    // Bone panel rises out of the ink with its curved edge
    gsap.fromTo(el.querySelector('.panel'), { yPercent: 8, borderTopLeftRadius: '50% 22vh', borderTopRightRadius: '50% 22vh' }, {
      yPercent: 0, borderTopLeftRadius: '50% 8vh', borderTopRightRadius: '50% 8vh', ease: 'none',
      scrollTrigger: { trigger: el, start: 'top bottom', end: 'top 20%', scrub: true },
    })
    // Floating service cards drift at their own speeds
    el.querySelectorAll<HTMLElement>('.svc').forEach((card, i) => {
      gsap.fromTo(card, { y: 140 + i * 40 }, {
        y: -120 - i * 30, ease: 'none',
        scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true },
      })
    })
  })
})
</script>

<template>
  <section id="artechops" ref="root" class="section ato" data-theme="bone" aria-labelledby="ato-title">
    <div class="panel">
      <TopoLines :seed="47" />

      <ul class="services" aria-label="ARTechOps services">
        <li
          v-for="(s, i) in SERVICES"
          :key="s"
          class="svc"
          :class="`s${i + 1}`"
          :style="`--tilt: ${tilts[i]}deg`"
          data-cursor
        >
          <span class="svc-inner">
            <AsteriskIcon class="svc-ico" />
            <span class="t-sans">{{ s }}</span>
          </span>
        </li>
      </ul>

      <div class="wrap content">
        <p class="t-label kicker" data-reveal>ARTechOps · artechops.com</p>
        <h2 id="ato-title" class="title" data-reveal>
          <span class="t-serif">Founder of</span>
          <span class="t-sans">ARTechOps</span>
        </h2>
        <p class="pitch" data-reveal>My DevOps and IT infrastructure consultancy. We work remotely.</p>
        <a :href="LINKS.site" target="_blank" rel="noopener noreferrer" class="btn-pill cta" data-reveal>
          Visit artechops.com
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" /></svg>
        </a>
      </div>
    </div>
  </section>
</template>

<style scoped>
.ato {
  background: var(--ink-deep);
  color: var(--ink);
}

.panel {
  position: relative;
  overflow: hidden;
  background: var(--bone);
  border-top-left-radius: 50% 8vh;
  border-top-right-radius: 50% 8vh;
  padding: 10vh 0 9vh;
  will-change: transform;
}

.content {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

.kicker { color: var(--ink-soft); margin-bottom: 18px; }

.title {
  display: flex;
  flex-direction: column;
  align-items: center;
  font-size: clamp(3.6rem, 11vw, 12.5rem);
  margin-bottom: 26px;
}

.title .t-serif { font-style: italic; font-weight: 400; font-size: 0.55em; color: var(--orange); }

.pitch {
  font-size: clamp(1.125rem, 1.6vw, 1.4rem);
  max-width: 26em;
  margin-bottom: 34px;
}

.cta { min-height: 54px; padding: 0 30px; }

/* floating service cards */
.services {
  list-style: none;
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
}

.svc {
  position: absolute;
  pointer-events: auto;
}

.svc-inner {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 18px 26px;
  border-radius: 14px;
  background: var(--ink);
  color: var(--bone);
  font-size: clamp(1.4rem, 2.2vw, 2.2rem);
  transform: rotate(var(--tilt));
  transition: transform .5s var(--ease-out), background-color .3s ease, color .3s ease;
}

.svc:hover .svc-inner { transform: rotate(0deg) scale(1.05); background: var(--orange); color: var(--ink); }
.svc-ico { color: var(--orange); font-size: 0.7em; }
.svc:hover .svc-ico { color: var(--ink); }

.s1 { left: 6%; top: 18%; }
.s2 { right: 7%; top: 24%; }
.s3 { left: 9%; bottom: 20%; }
.s4 { right: 10%; bottom: 14%; }

@media (max-width: 900px) {
  .panel { padding: 10vh 0 9vh; }
  .services {
    position: relative;
    inset: auto;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 14px;
    padding: 0 var(--pad);
    margin-bottom: 9vh;
  }
  .svc { position: relative; inset: auto; }
  .svc-inner { padding: 12px 18px; font-size: 1.4rem; }
}
</style>
