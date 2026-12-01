<script setup lang="ts">
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { ref } from 'vue'

const page = ref<HTMLElement | null>(null)
const theme = useState<'bone' | 'ink' | 'orange'>('nav-theme', () => 'bone')

useScrollFx(page, (mm, el) => {
  // Nav colour follows the surface actually under the bar (handles nested
  // surfaces like the ink footer panel inside the orange footer).
  let queued = false
  const sample = () => {
    queued = false
    // Sample where the nav's own controls sit (logo, then menu button)
    const points = ['.nav .logo', '.nav .menu-btn']
      .map(sel => document.querySelector(sel)?.getBoundingClientRect())
      .filter((r): r is DOMRect => !!r)
      .map(r => [r.left + r.width / 2, r.top + r.height / 2] as const)
    for (const [x, y] of points) {
      const hit = document.elementsFromPoint(x, y)
        .find(n => !n.closest('.nav, .menu, .tab, .cursor'))
      const surface = hit?.closest<HTMLElement>('[data-theme]')
      if (surface) {
        theme.value = (surface.dataset.theme as 'bone' | 'ink' | 'orange') ?? 'bone'
        return
      }
    }
  }
  const onScroll = () => {
    if (queued) return
    queued = true
    requestAnimationFrame(sample)
  }
  window.addEventListener('scroll', onScroll, { passive: true })
  window.addEventListener('resize', onScroll, { passive: true })
  sample()
  mm.add('all', () => () => {
    window.removeEventListener('scroll', onScroll)
    window.removeEventListener('resize', onScroll)
  })

  // Generic scroll reveal: eased translateY + opacity
  mm.add(MQ.motion, () => {
    const targets = gsap.utils.toArray<HTMLElement>(el.querySelectorAll('[data-reveal]'))
    gsap.set(targets, { y: 56, opacity: 0 })
    ScrollTrigger.batch(targets, {
      start: 'top 88%',
      once: true,
      onEnter: (batch) => gsap.to(batch, { y: 0, opacity: 1, duration: 1.2, ease: 'expo.out', stagger: 0.08, overwrite: true }),
    })
  })

  // Recalculate pins once fonts and images have settled
  const refresh = () => ScrollTrigger.refresh()
  document.fonts?.ready.then(refresh)
  window.addEventListener('load', refresh, { once: true })
})
</script>

<template>
  <div ref="page">
    <SiteNav />
    <AsteriskTab />
    <CustomCursor />

    <main id="main">
      <HeroSection />
      <MessageSection />
      <StatementSection />
      <ScatterSection />
      <TrackSection />
      <WorkHoursSection />
      <HallOfFameSection />
      <BuildsSection />
      <ArtechopsSection />
      <StackSection />
    </main>

    <SiteFooter />
  </div>
</template>
