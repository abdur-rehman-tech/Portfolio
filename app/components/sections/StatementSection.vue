<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'

interface Word { t: string; serif?: boolean }
const words: Word[] = [
  { t: 'INTRUSION' }, { t: 'DETECTION', serif: true }, { t: 'ON' }, { t: '8' }, { t: 'SERVERS,', serif: true },
  { t: 'CI/CD' }, { t: 'FOR' }, { t: 'PRODUCTION' }, { t: 'SAAS', serif: true }, { t: 'PLATFORMS,', serif: true },
  { t: 'ON-PREM' }, { t: 'TO' }, { t: 'CLOUD', serif: true }, { t: 'MIGRATIONS.', serif: true },
]

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    gsap.fromTo(el.querySelectorAll('.w'), { opacity: 0.12, yPercent: 18 }, {
      opacity: 1,
      yPercent: 0,
      stagger: 0.08,
      ease: 'power2.out',
      scrollTrigger: { trigger: el.querySelector('.statement'), start: 'top 78%', end: 'bottom 55%', scrub: 0.6 },
    })
  })
})
</script>

<template>
  <section ref="root" class="section stmt" data-theme="ink" aria-label="Statement">
    <TopoLines :seed="17" />
    <div class="wrap">
      <p class="statement">
        <span v-for="(w, i) in words" :key="i" class="w" :class="w.serif ? 't-serif accent serif' : 't-sans'">{{ w.t }}</span>
      </p>
    </div>
  </section>
</template>

<style scoped>
.stmt {
  padding: 9vh 0;
}

.statement {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0 0.22em;
  max-width: 15em;
  margin: 0 auto;
  text-align: center;
  font-size: clamp(2.6rem, 7.4vw, 8.4rem);
  line-height: 0.92;
}

.w { display: inline-block; }
.serif { font-style: italic; font-weight: 400; }
</style>
