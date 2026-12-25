<script setup lang="ts">
import { gsap } from 'gsap'
import { ref } from 'vue'
import type { VisualKind } from '~/data/site'

interface Card {
  pos: string              // layout slot class (desktop position + size)
  caption: string
  speed: number            // parallax factor: higher = moves more
  kind: 'photo' | 'visual' | 'quote' | 'todo'
  src?: string             // .webp
  fallback?: string        // .jpg for browsers without WebP
  w?: number
  h?: number
  alt?: string             // '' = decorative
  crop?: string            // object-position
  visual?: VisualKind
  look?: 'gray' | 'tint'
  dev?: boolean            // render only in `npm run dev`
}

const all: Card[] = [
  { pos: 'p1', caption: 'Islamabad, 2026', speed: 0.6, kind: 'photo', src: '/assets/me-clean.webp', alt: '', crop: '50% 18%', look: 'gray' },
  { pos: 'p2', caption: '', speed: 1.1, kind: 'photo', src: '/images/photo-street-black-bomber.webp', fallback: '/images/photo-street-black-bomber.jpg', w: 768, h: 1376, alt: 'Abdur Rehman leaning on a concrete wall in a black bomber jacket, grey trousers and white sneakers' },
  { pos: 'p3', caption: 'Moiz Tech Hub, 2025', speed: 0.9, kind: 'visual', visual: 'dashboard' },
  { pos: 'p4', caption: '', speed: 0.4, kind: 'quote' },
  { pos: 'p5', caption: 'ARTechOps, 2026', speed: 1.3, kind: 'photo', src: '/assets/me-clean-tint.webp', alt: '', crop: '50% 16%', look: 'tint' },
  { pos: 'p6', caption: '', speed: 0.8, kind: 'photo', src: '/images/photo-beach-sunset-black-tee.webp', fallback: '/images/photo-beach-sunset-black-tee.jpg', w: 800, h: 1067, alt: 'Abdur Rehman on a beach at sunset in a black t-shirt' },
  { pos: 'p7', caption: 'SPS Inc, 2025', speed: 0.8, kind: 'visual', visual: 'rack' },
  { pos: 'p8', caption: '', speed: 1.2, kind: 'photo', src: '/images/photo-night-street-puffer-jacket.webp', fallback: '/images/photo-night-street-puffer-jacket.jpg', w: 800, h: 1000, alt: 'Abdur Rehman at night on a city street in a black puffer jacket, holding a paper cup' },
  { pos: 'p9', caption: 'Air University, 2026', speed: 1.0, kind: 'photo', src: '/assets/me-clean-tint.webp', alt: '', crop: '50% 62%', look: 'tint' },
  // TODO(asset): replace with a real Grafana/Loki screenshot (sensitive data blurred), a real
  // terminal screenshot, or an architecture diagram of the Suricata + Zeek setup. Shown in dev only.
  { pos: 'p10', caption: 'TODO: real screenshot', speed: 0.7, kind: 'todo', dev: true },
]

const cards = all.filter(c => !c.dev || import.meta.dev)

const root = ref<HTMLElement | null>(null)

useScrollFx(root, (mm, el) => {
  mm.add(MQ.motion, () => {
    el.querySelectorAll<HTMLElement>('.card').forEach((card) => {
      const speed = Number(card.dataset.speed ?? 1)
      gsap.fromTo(card, { y: 120 * speed }, {
        y: -120 * speed,
        ease: 'none',
        scrollTrigger: { trigger: card, start: 'top bottom', end: 'bottom top', scrub: true },
      })
    })
  })
})
</script>

<template>
  <section id="moments" ref="root" class="section scatter" data-theme="bone" aria-labelledby="moments-title">
    <TopoLines :seed="23" />
    <div class="wrap">
      <h2 id="moments-title" class="head" data-reveal>
        <span class="t-serif">Field</span>
        <span class="t-sans">Notes</span>
      </h2>

      <div class="field">
        <figure
          v-for="c in cards"
          :key="c.pos"
          class="card"
          :class="[c.pos, `k-${c.kind}`, c.look ? `l-${c.look}` : '']"
          :data-speed="c.speed"
          data-cursor
        >
          <div class="media" :style="c.w && c.h ? `aspect-ratio: ${c.w} / ${c.h}` : undefined">
            <picture v-if="c.kind === 'photo'">
              <source v-if="c.fallback" :srcset="c.src" type="image/webp">
              <img
                :src="c.fallback ?? c.src"
                :alt="c.alt"
                :aria-hidden="c.alt ? undefined : 'true'"
                :width="c.w"
                :height="c.h"
                loading="lazy"
                decoding="async"
                :style="c.crop ? `object-position: ${c.crop}` : undefined"
              >
            </picture>
            <PlaceholderVisual v-else-if="c.kind === 'visual' && c.visual" :kind="c.visual" />
            <blockquote v-else-if="c.kind === 'quote'" class="quote">
              <p class="t-serif">“Nobody was watching that VPC. Now Suricata and Zeek run on 8 servers and I can read the traffic.”</p>
              <SignatureDraw class="quote-sig" mode="enter" :stroke="20" />
            </blockquote>
            <div v-else class="todo t-label">
              TODO: add a real Grafana/Loki or terminal screenshot (blur sensitive data) or an architecture diagram. Visible in dev only.
            </div>
          </div>
          <figcaption v-if="c.caption" class="t-label">{{ c.caption }}</figcaption>
        </figure>
      </div>
    </div>
  </section>
</template>

<style scoped>
.scatter { padding: 10vh 0 10vh; }

.head {
  display: flex;
  flex-wrap: wrap;
  gap: 0 0.25em;
  font-size: clamp(3rem, 8vw, 8rem);
  margin-bottom: 6vh;
}

.head .t-serif { font-style: italic; font-weight: 400; }

/* Desktop: absolute, asymmetric field */
.field {
  position: relative;
  height: min(1440px, 100vw);
}

.card {
  position: absolute;
  display: flex;
  flex-direction: column;
  gap: 10px;
  will-change: transform;
}

.media {
  position: relative;
  overflow: hidden;
  border-radius: 14px;
  background: var(--bone-2);
  transition: transform .6s var(--ease-out);
}

.card:hover .media { transform: scale(0.98) rotate(-0.6deg); }

.media picture { display: block; width: 100%; height: 100%; }

.media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 1s var(--ease-out), filter .5s ease;
}

.card:hover .media img { transform: scale(1.06); }
.l-gray img { filter: grayscale(1) contrast(1.05); }
.l-gray:hover img { filter: grayscale(0); }

figcaption { color: var(--ink-soft); }

.p1 { left: 2%; top: 0; width: 22%; }
.p1 .media { aspect-ratio: 3 / 4; }
.p2 { left: 30%; top: 4%; width: 17%; }
.p3 { left: 56%; top: 0; width: 34%; }
.p3 .media { aspect-ratio: 4 / 3; }
.p4 { left: 54%; top: 33%; width: 36%; }
.p5 { left: 4%; top: 38%; width: 20%; }
.p5 .media { aspect-ratio: 3 / 4; }
.p6 { left: 28%; top: 42%; width: 22%; }
.p7 { left: 60%; top: 62%; width: 17%; }
.p7 .media { aspect-ratio: 3 / 4; }
.p8 { left: 8%; top: 72%; width: 22%; }
.p9 { left: 36%; top: 76%; width: 18%; }
.p9 .media { aspect-ratio: 4 / 5; }
.p10 { left: 80%; top: 64%; width: 18%; }
.p10 .media { aspect-ratio: 4 / 3; }

.k-todo .media {
  display: grid;
  place-items: center;
  padding: 16px;
  background: transparent;
  border: 2px dashed var(--orange);
  color: var(--ink);
  text-align: center;
}

.k-quote .media {
  background: var(--ink);
  color: var(--bone);
}

.quote { padding: 36px 32px 28px; }

.quote p {
  font-size: clamp(1.4rem, 2.3vw, 2.3rem);
  font-weight: 400;
  line-height: 1.08;
  text-transform: none;
}

.quote-sig { width: 58%; margin: 18px 0 0 auto; }

/* Mobile: two-column flow, still layered */
@media (max-width: 900px) {
  .field {
    height: auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px 14px;
  }

  .card { position: relative; left: auto !important; top: auto !important; width: auto !important; }
  .card:nth-child(even) { margin-top: 56px; }
  .k-quote { grid-column: 1 / -1; margin-top: 0 !important; }
  .quote { padding: 26px 22px 20px; }
}
</style>
