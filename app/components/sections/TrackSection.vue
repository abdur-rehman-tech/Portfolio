<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import { CHAPTERS } from '~/data/site'

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  // Pinned horizontal track (desktop + motion only)
  mm.add(`${MQ.motion} and ${MQ.desktop}`, () => {
    const track = el.querySelector<HTMLElement>('.track')
    if (!track) return
    const distance = () => track.scrollWidth - window.innerWidth
    const tween = gsap.to(track, {
      x: () => -distance(),
      ease: 'none',
      scrollTrigger: {
        trigger: el.querySelector('.pin'),
        start: 'top top',
        end: () => `+=${distance() * 0.35}`,
        pin: true,
        scrub: 0.8,
        invalidateOnRefresh: true,
      },
    })
    // Cards lean in as they cross the viewport
    el.querySelectorAll<HTMLElement>('.chap').forEach((chap) => {
      gsap.fromTo(chap.querySelector('.chap-num'), { yPercent: 40, opacity: 0.2 }, {
        yPercent: 0,
        opacity: 1,
        ease: 'none',
        scrollTrigger: { trigger: chap, containerAnimation: tween, start: 'left 90%', end: 'left 40%', scrub: true },
      })
    })
  })
})
</script>

<template>
  <section id="journey" ref="root" class="section journey" data-theme="ink" aria-labelledby="journey-title">
    <TopoLines :seed="29" />
    <div class="pin">
      <div class="track">
        <header class="intro">
          <p class="t-label kicker">The story so far</p>
          <h2 id="journey-title" class="title">
            <span class="t-sans">How I</span>
            <span class="t-serif accent">got here</span>
          </h2>
          <p class="t-label hint" aria-hidden="true">Keep scrolling <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 12h14M13 6l6 6-6 6" /></svg></p>
        </header>

        <article v-for="c in CHAPTERS" :key="c.num" class="chap" data-cursor>
          <span class="chap-num t-serif" aria-hidden="true">{{ c.num }}</span>
          <p class="t-label chap-kicker">{{ c.kicker }}</p>
          <h3 class="chap-title t-sans">{{ c.title }}</h3>
          <p class="chap-body">{{ c.body }}</p>
        </article>

        <footer class="outro">
          <p class="t-serif outro-text">Now: Suricata and Zeek across 8 servers, CI/CD for production SaaS platforms, on-prem to cloud migrations, and ARTechOps.</p>
          <SignatureDraw class="outro-sig" mode="enter" :stroke="20" />
        </footer>
      </div>
    </div>
  </section>
</template>

<style scoped>
.pin {
  position: relative;
  z-index: 1;
  min-height: 100svh;
  display: flex;
  align-items: center;
  overflow: hidden;
}

.track {
  display: flex;
  align-items: stretch;
  gap: clamp(20px, 3vw, 48px);
  padding: calc(var(--nav-h) + 24px) var(--pad) 40px;
  width: max-content;
  will-change: transform;
}

.intro {
  width: min(42vw, 620px);
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.kicker { color: var(--orange); margin-bottom: 20px; }

.title {
  display: flex;
  flex-direction: column;
  font-size: clamp(3.4rem, 8vw, 9rem);
}

.title .t-serif { font-style: italic; font-weight: 400; }
.hint { display: inline-flex; align-items: center; gap: 8px; margin-top: 28px; color: var(--bone-soft); }

.chap {
  position: relative;
  width: clamp(300px, 30vw, 440px);
  min-height: 48vh;
  padding: 32px 30px;
  border: 1px solid var(--ink-3);
  border-radius: var(--radius-card);
  background: var(--ink-2);
  display: flex;
  flex-direction: column;
  transition: border-color .3s ease, transform .5s var(--ease-out);
}

.chap:hover { border-color: var(--orange); transform: translateY(-6px); }

.chap-num {
  font-size: clamp(5rem, 9vw, 9rem);
  color: var(--orange-muted);
  font-weight: 400;
  margin-bottom: auto;
  line-height: 0.8;
}

.chap-kicker { color: var(--orange); margin: 28px 0 10px; }

.chap-title {
  font-size: clamp(1.9rem, 2.8vw, 2.8rem);
  margin-bottom: 14px;
}

.chap-body { color: var(--bone-soft); font-size: 1.0625rem; }

.outro {
  width: min(46vw, 640px);
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding-right: 6vw;
}

.outro-text {
  font-size: clamp(1.8rem, 3.2vw, 3.4rem);
  text-transform: none;
  font-weight: 400;
  line-height: 1.08;
}

.outro-sig { width: 60%; margin-top: 18px; }

/* Vertical stack on small screens / reduced motion */
@media (max-width: 899px), (prefers-reduced-motion: reduce) {
  .track {
    width: auto;
    flex-direction: column;
    padding: 10vh var(--pad);
  }

  .intro, .chap, .outro { width: auto; }
  .chap { min-height: 0; }
  .chap-num { margin-bottom: 24px; }
}
</style>
