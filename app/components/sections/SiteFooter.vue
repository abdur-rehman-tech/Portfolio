<script setup lang="ts">
import { onMounted } from 'vue'
import { LINKS, MAILTO, MAILTO_BUSINESS, NAV_LINKS } from '~/data/site'

// Rendered at prerender time, carried in the payload so hydration matches,
// then refreshed on the client so a stale static build never shows an old year.
const year = useState('footer-year', () => new Date().getFullYear())
onMounted(() => { year.value = new Date().getFullYear() })

const follow = [
  { label: 'GitHub', href: LINKS.github },
  { label: 'LinkedIn', href: LINKS.linkedin },
  { label: 'ARTechOps', href: LINKS.site },
]
</script>

<template>
  <footer id="contact" class="section foot" data-theme="orange" aria-labelledby="foot-title">
    <div class="panel" data-theme="ink">
      <TopoLines :seed="59" />
      <span class="notch t-label" aria-hidden="true">Contact</span>

      <div class="top">
        <h2 id="foot-title" class="title">
          <span class="t-sans">Always</span>
          <span class="t-serif accent">shipping</span>
          <span class="t-sans">securely.</span>
        </h2>
        <SignatureDraw class="foot-sig" mode="enter" :stroke="20" />
      </div>

      <div class="cols">
        <nav class="col" aria-label="Pages">
          <p class="t-label col-title">Pages</p>
          <ul>
            <li v-for="l in NAV_LINKS" :key="l.href"><a :href="l.href" class="link-line">{{ l.label }}</a></li>
          </ul>
        </nav>

        <div class="col col-right">
          <p class="t-label col-title">Follow on</p>
          <ul>
            <li v-for="f in follow" :key="f.label">
              <a :href="f.href" target="_blank" rel="noopener noreferrer" class="link-line">{{ f.label }}</a>
            </li>
            <li><a :href="MAILTO" class="link-line">{{ LINKS.email }}</a></li>
          </ul>
          <a :href="MAILTO_BUSINESS" class="btn-pill enquiries">Business enquiries</a>
        </div>
      </div>
    </div>

    <div class="legal">
      <p>© {{ year }} Abdur Rehman. All rights reserved.</p>
      <nav aria-label="Legal" class="legal-links">
        <NuxtLink to="/privacy" class="link-line">Privacy</NuxtLink>
        <NuxtLink to="/terms" class="link-line">Terms</NuxtLink>
      </nav>
    </div>
  </footer>
</template>

<style scoped>
.foot {
  background: var(--orange);
  color: var(--ink);
  padding: 5vh var(--pad) 0;
}

.panel {
  position: relative;
  overflow: hidden;
  background: var(--ink);
  color: var(--bone);
  border-radius: 40px;
  padding: 76px clamp(24px, 5vw, 72px) 56px;
  display: flex;
  flex-direction: column;
}

/* notch cut into the top edge */
.notch {
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  z-index: 2;
  padding: 14px 34px 16px;
  background: var(--orange);
  color: var(--ink);
  border-radius: 0 0 22px 22px;
}

.top {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

.title {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0 0.25em;
  font-size: clamp(3.2rem, 9vw, 10rem);
}

.title .t-serif { font-style: italic; font-weight: 400; }
.foot-sig { width: min(320px, 50vw); margin-top: -0.4em; }

.cols {
  position: relative;
  z-index: 3;
  display: flex;
  justify-content: space-between;
  gap: 32px;
  margin-top: 48px;
}

.col ul { list-style: none; }

.col a.link-line {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  font-size: 1.125rem;
}

.col-title { color: var(--orange-muted); margin-bottom: 6px; }
.col-right { text-align: right; display: flex; flex-direction: column; align-items: flex-end; }
.enquiries { margin-top: 22px; }

.legal {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px 24px;
  margin-top: 20px;
  padding: 14px 0 16px;
  border-top: 1px solid rgba(14, 17, 22, 0.25);
  font-weight: 600;
}

.legal-links { display: flex; gap: 24px; }
.legal a { display: inline-flex; align-items: center; min-height: 44px; }
.legal .link-line:hover { color: var(--bone); }

@media (max-width: 760px) {
  .panel { padding-top: 96px; border-radius: 28px; }
  .cols { flex-direction: column; }
  .col-right { text-align: left; align-items: flex-start; }
}
</style>
