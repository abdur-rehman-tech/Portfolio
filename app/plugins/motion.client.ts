import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import Lenis from 'lenis'

/**
 * GSAP + ScrollTrigger + Lenis, driven by one ticker.
 * Lenis is skipped entirely under prefers-reduced-motion (native scroll).
 */
export default defineNuxtPlugin(() => {
  gsap.registerPlugin(ScrollTrigger)

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  let lenis: Lenis | null = null

  if (!reduced) {
    lenis = new Lenis({
      duration: 1.15,
      easing: (t: number) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smoothWheel: true,
    })
    const instance = lenis
    instance.on('scroll', ScrollTrigger.update)
    gsap.ticker.add((time) => instance.raf(time * 1000))
    gsap.ticker.lagSmoothing(0)
  }

  // In-page anchors go through Lenis so they ease like the rest of the scroll.
  document.addEventListener('click', (e) => {
    const link = (e.target as Element | null)?.closest<HTMLAnchorElement>('a[href^="#"]')
    if (!link) return
    const id = link.getAttribute('href') ?? ''
    const target = id.length > 1 ? document.getElementById(id.slice(1)) : document.body
    if (!target) return
    e.preventDefault()
    if (lenis) lenis.scrollTo(target, { offset: 0, duration: 1.4 })
    else target.scrollIntoView()
    history.replaceState(null, '', id)
  })

  return { provide: { lenis } }
})
