# Abdur Rehman: DevOps & DevSecOps Engineer

Single-page portfolio for Abdur Rehman (Islamabad), founder of [ARTechOps](https://artechops.com).
Nuxt 4 + TypeScript, GSAP + ScrollTrigger, Lenis smooth scroll, a cursor reveal in the hero.
Static output, deployed on Cloudflare Workers static assets.

Palette: Ink `#0e1116`, Bone `#ebe8e0`, Signal Orange `#ff5a1f` (loud colour only for buttons,
highlights and hover states). Type: Mona Sans (condensed, 900) and Bodoni Moda (accent serif).
Small labels use the system monospace font.

## Run

```bash
npm install
npm run dev        # http://localhost:3000
npm run generate   # static site in .output/public
```

### Cloudflare Workers (static assets)

Deployed as a Worker that serves the prerendered site. `wrangler.jsonc` points the assets at
`.output/public`, adds a `previews` block for PR previews, and runs `npm run generate` as a custom
build before deploying.

Workers Builds settings:

| Setting | Value |
| --- | --- |
| Build command | `npm run generate` |
| Deploy command | `npx wrangler deploy` |
| Non-production branch deploy command | `npx wrangler versions upload` (or `npx wrangler preview`, which needs the `previews` block) |
| Output directory | `.output/public` (set in `wrangler.jsonc`) |
| Environment variable | `NODE_VERSION=20` (or newer) |

## Images

| File | Used for |
| --- | --- |
| `public/assets/hero-clean.png` / `.webp` | Hero portrait (1086 x 1328, transparent) and the Message card |
| `app/assets/hero/hero-helmet.png` / `.webp` | Optional hero cursor reveal layer, same 1086 x 1328 canvas. **Not committed** (git-ignored): the current file comes from an unlicensed stock image. Without it the hero shows the clean portrait only. To ship a licensed helmet, add it here and remove the ignore line from `.gitignore`. |
| `public/assets/me-clean.webp`, `me-clean-tint.webp` | Field Notes and At Work side crops |
| `public/assets/og.jpg` | Open Graph / Twitter image (1200 x 630) |
| `public/images/photo-*.webp` / `.jpg` | Field Notes photos (800 px wide, JPG fallback) |
| `public/favicon.*`, `apple-touch-icon.png` | Tab and home-screen icons (`scripts/make-favicon.py`) |

The hero portrait and helmet share one canvas, so the reveal lines up pixel for pixel. Keep that size
and crop for any replacement.

### Regenerating the portrait set

`scripts/make-portraits.py` builds the `me-*` crops, tints and `og.jpg` from one studio photo. It needs
Python 3 with `pillow`, `numpy` and `fonttools` (dev tools only, not site dependencies):

```bash
python3 -m venv .venv && .venv/bin/pip install pillow numpy fonttools
.venv/bin/python scripts/make-portraits.py "path/to/photo.jpg" public/assets path/to/fonts
```

The favicon set is built with the standard library and ImageMagick:

```bash
python3 scripts/make-favicon.py /usr/share/fonts/liberation-serif-fonts/LiberationSerif-Bold.ttf public
```

To change the handwritten signature path (`app/data/signature.ts`):

```bash
.venv/bin/python scripts/make-signature.py path/to/Yellowtail-Regular.ttf "Rehman" > sig.json
```

### Card placeholders

Server-room, dashboard, shield, cloud, Kubernetes, pipeline and campus visuals are drawn by
`app/components/site/PlaceholderVisual.vue` (marked `data-placeholder="visual"`). Replace any of them
with an `<img>` in `ScatterSection.vue` or `HallOfFameSection.vue`.

## Content

Text lives in `app/data/site.ts` (roles, builds, journey chapters, stack, services, links).

## GSAP timelines used

| # | Where | What it does |
| --- | --- | --- |
| 1 | `HeroSection` intro | Masthead letters rise (stagger), portrait lifts in, ticket + tagline fade up |
| 2 | `HeroSection` scroll-out | Scrubbed: ABDUR / REHMAN drift apart, portrait sinks and scales |
| 3 | `HeroSection` background | `quickTo` cursor parallax on three grey blobs |
| 4 | `MessageSection` colour | Scrubbed bone → ink fill as the section arrives |
| 5 | `MessageSection` rows | Scrubbed: text rows drift in opposite directions, card settles from a slight zoom |
| 6 | `StatementSection` | Scrubbed word-by-word reveal |
| 7 | `ScatterSection` | Per-card parallax (`data-speed`) |
| 8 | `TrackSection` | Pinned horizontal track (`containerAnimation`) + chapter numbers rising |
| 9 | `WorkHoursSection` | Edge portrait parallax + tilted "Live" pop-in |
| 10 | `HallOfFameSection` | Staggered card entrance |
| 11 | `BuildsSection` | Staggered card entrance |
| 12 | `ArtechopsSection` | Curved bone panel rises, service cards float at their own speeds |
| 13 | `SignatureDraw` | Stroke-dashoffset draw then fill (on enter or scrubbed) |
| 14 | `TopoLines` | Contour layer drifts on scroll (every section) |
| 15 | `pages/index.vue` | `ScrollTrigger.batch` reveal for every `[data-reveal]` element |
| 16 | `CustomCursor` | `quickTo` follower |

Not GSAP: the hero cursor reveal (`HeroPortrait.vue`, own `requestAnimationFrame` loop with a CSS
`mask-image`, idles when still and off-screen), the menu overlay (CSS `clip-path`, `cubic-bezier(.65,.05,0,1)`, 0.75s), marquees and the
rotating asterisk (CSS).

Everything is created inside `gsap.matchMedia()` (`useScrollFx`), reverted on unmount, and skipped under
`prefers-reduced-motion` (Lenis is not started either). Hidden start states are applied on the client only,
so the prerendered HTML is fully readable without JavaScript.
