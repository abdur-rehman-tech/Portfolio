<script setup lang="ts">
/**
 * Handwritten "Rehman" signature that draws itself (stroke-dashoffset),
 * then fills. Mode `scroll` scrubs with the trigger; `enter` plays once.
 * Parents can also drive it by targeting `.sig-path` in their own timeline
 * (mode `manual`).
 */
import { gsap } from 'gsap'
import { ref } from 'vue'
import { SIGNATURE } from '~/data/signature'

const props = withDefaults(defineProps<{
  mode?: 'scroll' | 'enter' | 'manual'
  stroke?: number
}>(), {
  mode: 'enter',
  stroke: 14,
})

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm) => {
  if (props.mode === 'manual') return
  mm.add(MQ.motion, () => {
    const path = root.value?.querySelector('.sig-path')
    if (!path) return
    gsap.set(path, { strokeDashoffset: 1, fillOpacity: 0 })
    const tl = gsap.timeline({
      scrollTrigger: props.mode === 'scroll'
        ? { trigger: root.value, start: 'top 85%', end: 'bottom 35%', scrub: 0.6 }
        : { trigger: root.value, start: 'top 85%', once: true },
    })
    tl.to(path, { strokeDashoffset: 0, duration: 1.8, ease: 'power2.inOut' })
      .to(path, { fillOpacity: 1, duration: 0.5, ease: 'none' }, '-=0.35')
  })
})
</script>

<template>
  <div ref="root" class="sig" aria-hidden="true">
    <svg :viewBox="SIGNATURE.viewBox">
      <path class="sig-path" :d="SIGNATURE.d" pathLength="1" :stroke-width="stroke" />
    </svg>
  </div>
</template>

<style scoped>
.sig {
  color: var(--orange);
  pointer-events: none;
}

svg {
  width: 100%;
  height: auto;
  overflow: visible;
}

.sig-path {
  fill: currentColor;
  stroke: currentColor;
  stroke-linejoin: round;
  stroke-linecap: round;
  stroke-dasharray: 1;
  stroke-dashoffset: 0;
}
</style>
