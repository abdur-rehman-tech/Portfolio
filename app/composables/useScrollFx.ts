import { gsap } from 'gsap'
import { onBeforeUnmount, onMounted, type Ref } from 'vue'

export const MQ = {
  motion: '(prefers-reduced-motion: no-preference)',
  reduce: '(prefers-reduced-motion: reduce)',
  desktop: '(min-width: 900px)',
  fine: '(pointer: fine)',
} as const

/**
 * Runs `setup` inside a gsap.matchMedia() scoped to `scope` on mount and
 * reverts every tween / ScrollTrigger it created on unmount.
 * Initial "hidden" states are therefore applied on the client only, so the
 * prerendered HTML is always fully visible.
 */
export function useScrollFx(
  scope: Ref<HTMLElement | null>,
  setup: (mm: gsap.MatchMedia, el: HTMLElement) => void,
): void {
  let mm: gsap.MatchMedia | null = null
  onMounted(() => {
    const el = scope.value
    if (!el) return
    mm = gsap.matchMedia(el)
    setup(mm, el)
  })
  onBeforeUnmount(() => {
    mm?.revert()
    mm = null
  })
}
