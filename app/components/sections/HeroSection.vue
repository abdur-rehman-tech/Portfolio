<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'

const root = ref<HTMLElement | null>(null)
const first = 'ABDUR'.split('')
const last = 'REHMAN'.split('')

useScrollFx(root, (mm, el) => {
  // Intro timeline (load)
  mm.add(MQ.motion, () => {
    const tl = gsap.timeline({ defaults: { ease: 'expo.out' }, delay: 0.15 })
    tl.from(el.querySelectorAll('.mast .ch'), { yPercent: 110, duration: 1.3, stagger: 0.04 })
      .from(el.querySelector('.hero-portrait'), { yPercent: 14, opacity: 0, duration: 1.5 }, 0.15)
      .from(el.querySelectorAll('.hero-meta > *'), { y: 24, opacity: 0, duration: 1, stagger: 0.08 }, 0.6)

    // Scroll-out: portrait sinks, masthead drifts apart
    gsap.timeline({
      scrollTrigger: { trigger: el, start: 'top top', end: 'bottom top', scrub: true },
    })
      .to(el.querySelector('.mast-first'), { xPercent: -14, ease: 'none' }, 0)
      .to(el.querySelector('.mast-last'), { xPercent: 14, ease: 'none' }, 0)
      .to(el.querySelector('.hero-portrait'), { yPercent: 12, scale: 0.96, ease: 'none' }, 0)
  })

  // Background blobs follow the cursor at different depths
  mm.add(`${MQ.motion} and ${MQ.fine}`, () => {
    const blobs = gsap.utils.toArray<HTMLElement>(el.querySelectorAll('.bg-blob'))
    const movers = blobs.map((b, i) => ({
      x: gsap.quickTo(b, 'x', { duration: 1.6 + i * 0.4, ease: 'power3' }),
      y: gsap.quickTo(b, 'y', { duration: 1.6 + i * 0.4, ease: 'power3' }),
      depth: [60, -90, 40][i] ?? 40,
    }))
    const onMove = (e: PointerEvent) => {
      const nx = e.clientX / window.innerWidth - 0.5
      const ny = e.clientY / window.innerHeight - 0.5
      movers.forEach(m => { m.x(nx * m.depth); m.y(ny * m.depth) })
    }
    el.addEventListener('pointermove', onMove, { passive: true })
    return () => el.removeEventListener('pointermove', onMove)
  })
})
</script>

<template>
  <section id="top" ref="root" class="section hero" data-theme="bone" aria-labelledby="hero-title">
    <TopoLines :seed="3" />

    <!-- Grey organic shapes that react to the cursor -->
    <div class="bg-blobs" aria-hidden="true">
      <svg class="bg-blob b1" viewBox="0 0 200 200"><path d="M43.5-62.6C55.8-52.3 64.1-38.2 69.5-22.5 74.9-6.9 77.3 10.2 71.2 23.8 65.1 37.4 50.5 47.5 35.3 56.5 20.1 65.5 4.3 73.5-11.6 72.4-27.5 71.2-43.5 60.9-56.3 47.6-69.1 34.3-78.7 18-79.4 1.3-80.1-15.4-71.9-32.5-59.6-43.3-47.3-54.1-30.9-58.6-15.9-66.6-.9-74.6 12.7-86.2 25.5-83.6 31.2-82.4 37.3-71.4 43.5-62.6Z" transform="translate(100 100)" /></svg>
      <svg class="bg-blob b2" viewBox="0 0 200 200"><path d="M38.7-55.6C50.2-44.4 59.5-33.2 65.6-19.8 71.7-6.4 74.6 9.2 69.6 22.1 64.6 35 51.7 45.2 37.9 54.6 24.1 64 9.4 72.6-6.5 75.8-22.4 79-39.5 76.8-51.1 67.1-62.7 57.4-68.8 40.2-72.1 23.4-75.4 6.6-75.9-9.8-69.7-23.1-63.5-36.4-50.6-46.6-37.4-57.4-24.2-68.2-12.1-79.6.6-80.4 13.3-81.2 27.2-66.8 38.7-55.6Z" transform="translate(100 100)" /></svg>
      <svg class="bg-blob b3" viewBox="0 0 200 200"><path d="M47.4-63.3C59.6-55.1 66.7-39.3 70.4-23.4 74.1-7.5 74.4 8.4 68.8 21.8 63.2 35.2 51.6 46 38.5 55.6 25.4 65.2 10.7 73.6-4.8 76.2-20.3 78.8-36.6 75.6-48.5 66.3-60.4 57-67.9 41.6-71.7 25.9-75.5 10.2-75.6-5.8-70.3-19.6-65-33.4-54.3-45-41.8-53.1-29.3-61.2-14.6-65.8 1.1-67.3 16.8-68.8 35.2-71.5 47.4-63.3Z" transform="translate(100 100)" /></svg>
    </div>

    <!-- Masthead: ABDUR sits in front of the portrait, REHMAN behind it -->
    <h1 id="hero-title" class="mast">
      <span class="mast-first t-serif" aria-hidden="true"><span v-for="(c, i) in first" :key="i" class="ch-wrap"><span class="ch">{{ c }}</span></span></span>
      <span class="mast-last t-sans" aria-hidden="true"><span v-for="(c, i) in last" :key="i" class="ch-wrap"><span class="ch">{{ c }}</span></span></span>
      <span class="sr-only">Abdur Rehman, DevOps and DevSecOps Engineer in Islamabad, founder of ARTechOps</span>
    </h1>

    <HeroPortrait class="hero-portrait" />

    <div class="hero-meta">
      <p class="ticket">
        <span class="ticket-k t-label">Now at</span>
        <span class="ticket-sep" aria-hidden="true">—</span>
        <span class="ticket-v t-sans">AIIT Solutions</span>
        <span class="ticket-sep" aria-hidden="true">—</span>
        <span class="ticket-k t-label">Islamabad</span>
      </p>
      <p class="tagline t-label">DevSecOps Engineer · Founder, ARTechOps</p>
    </div>
  </section>
</template>

<style scoped>
.hero {
  min-height: 100svh;
  display: flex;
  justify-content: center;
  align-items: flex-end;
  color: var(--ink);
}

/* ---- background blobs ---- */
.bg-blobs {
  position: absolute;
  inset: 0;
  pointer-events: none;
}

.bg-blob {
  position: absolute;
  fill: var(--bone-2);
}

.b1 { width: 46vw; left: -12vw; top: 8vh; }
.b2 { width: 34vw; right: -8vw; top: 4vh; fill: var(--bone-3); opacity: 0.45; }
.b3 { width: 28vw; right: 18vw; bottom: -10vh; }

/* ---- masthead ---- */
.mast {
  position: absolute;
  left: 0;
  right: 0;
  top: calc(var(--nav-h) + 6vh);
  display: flex;
  flex-direction: column;
  padding: 0 var(--pad);
  font-size: clamp(4.5rem, 13.5vw, 16rem);
  line-height: 0.84;
  white-space: nowrap;
  pointer-events: none;
}

.mast-first { position: relative; z-index: 3; align-self: flex-start; font-weight: 400; letter-spacing: -0.03em; }
.mast-last { position: relative; z-index: 1; align-self: flex-end; letter-spacing: -0.01em; }

/* Desktop: neither word touches the head. The portrait is centred and H = min(92svh, 1100px)
   tall (width 0.818H); the head spans 0.205 x width either side of centre (~0.17H).
   "ABDUR" (Bodoni) is ~3.31em wide, "REHMAN" (Mona Sans 75%) ~2.92em. 24px gap + 8px scrollbar slack. */
@media (min-width: 901px) {
  .mast-first {
    font-size: min(1em, calc((50vw - 0.17 * min(92svh, 1100px) - var(--pad) - 32px) / 3.31));
  }
  .mast-last {
    font-size: min(1em, calc((50vw - 0.17 * min(92svh, 1100px) - var(--pad) - 32px) / 2.92));
  }
}

.ch-wrap {
  display: inline-block;
  overflow: hidden;
  padding-bottom: 0.04em;
  vertical-align: bottom;
}

.ch { display: inline-block; }

/* ---- portrait ---- */
.hero-portrait {
  position: relative;
  z-index: 2;
  height: min(92svh, 1100px);
  flex-shrink: 0;
}

/* ---- meta ---- */
.hero-meta {
  position: absolute;
  left: var(--pad);
  right: var(--pad);
  bottom: 28px;
  z-index: 3;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  pointer-events: none;
}

.ticket {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 12px 18px;
  background: var(--ink);
  color: var(--bone);
  border-radius: 10px;
  position: relative;
  /* ticket perforation */
  -webkit-mask: radial-gradient(circle 7px at 0 50%, transparent 98%, #000) left / 51% 100% no-repeat,
                radial-gradient(circle 7px at 100% 50%, transparent 98%, #000) right / 51% 100% no-repeat;
          mask: radial-gradient(circle 7px at 0 50%, transparent 98%, #000) left / 51% 100% no-repeat,
                radial-gradient(circle 7px at 100% 50%, transparent 98%, #000) right / 51% 100% no-repeat;
}

.ticket-v { font-size: 1.25rem; color: var(--orange); }
.ticket-sep { color: var(--bone-soft); }

.tagline {
  text-align: right;
  max-width: 18em;
}

@media (max-width: 900px) {
  .mast {
    top: calc(var(--nav-h) + 3vh);
    font-size: clamp(4rem, 22vw, 9rem);
  }

  .hero-portrait { height: min(66svh, 150vw); }

  .hero-meta {
    flex-direction: column;
    align-items: flex-start;
    bottom: 18px;
  }

  .tagline {
    text-align: left;
    background: var(--bone);
    padding: 6px 10px;
    border-radius: 6px;
  }

  .ticket { padding: 10px 16px; }
  .ticket-v { font-size: 1.05rem; }
}
</style>
