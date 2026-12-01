// https://nuxt.com/docs/api/configuration/nuxt-config
const title = 'Abdur Rehman | DevOps & DevSecOps Engineer, Islamabad'
const description = 'Abdur Rehman, DevOps & DevSecOps Engineer in Islamabad and founder of ARTechOps. Secure CI/CD pipelines, Kubernetes, cloud infrastructure and network security.'

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },

  components: [{ path: '~/components', pathPrefix: false }],

  css: ['lenis/dist/lenis.css', '~/assets/css/main.css'],

  nitro: {
    preset: 'static',
    prerender: { routes: ['/', '/privacy', '/terms'], crawlLinks: true },
  },

  app: {
    head: {
      title,
      htmlAttrs: { lang: 'en' },
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' },
        { name: 'description', content: description },
        { name: 'theme-color', content: '#0e1116' },
        { name: 'author', content: 'Abdur Rehman' },
        { property: 'og:type', content: 'website' },
        { property: 'og:title', content: title },
        { property: 'og:description', content: description },
        { property: 'og:image', content: '/assets/og.jpg' },
        { property: 'og:image:width', content: '1200' },
        { property: 'og:image:height', content: '630' },
        { property: 'og:image:alt', content: 'Abdur Rehman, DevOps & DevSecOps Engineer' },
        { name: 'twitter:card', content: 'summary_large_image' },
        { name: 'twitter:title', content: title },
        { name: 'twitter:description', content: description },
        { name: 'twitter:image', content: '/assets/og.jpg' },
      ],
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg?v=2' },
        { rel: 'icon', type: 'image/x-icon', sizes: '16x16 32x32 48x48', href: '/favicon.ico?v=2' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32x32.png?v=2' },
        { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16x16.png?v=2' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/apple-touch-icon.png?v=2' },
        { rel: 'preload', as: 'image', href: '/assets/hero-clean.webp', type: 'image/webp' },
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        {
          rel: 'stylesheet',
          href: 'https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,500..900&family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700&display=swap',
        },
      ],
      script: [
        {
          type: 'application/ld+json',
          innerHTML: JSON.stringify({
            '@context': 'https://schema.org',
            '@type': 'Person',
            name: 'Abdur Rehman',
            jobTitle: 'DevOps & DevSecOps Engineer',
            address: { '@type': 'PostalAddress', addressLocality: 'Islamabad', addressCountry: 'PK' },
            email: 'mailto:abdurrehmann54@gmail.com',
            worksFor: { '@type': 'Organization', name: 'AIIT Solutions' },
            founder: { '@type': 'Organization', name: 'ARTechOps', url: 'https://artechops.com' },
            sameAs: [
              'https://github.com/abdur-rehman-tech',
              'https://www.linkedin.com/in/muhamad-abdur-rehman-81777b366/',
              'https://artechops.com',
            ],
          }),
        },
      ],
    },
  },
})
