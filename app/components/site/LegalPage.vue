<script setup lang="ts">
defineProps<{ title: string }>()
</script>

<template>
  <main class="legal" data-theme="bone">
    <NuxtLink to="/" class="back t-label link-line">← Back to the site</NuxtLink>
    <h1 class="t-sans title">{{ title }}</h1>
    <div class="body">
      <slot />
    </div>
  </main>
</template>

<style scoped>
.legal {
  min-height: 100svh;
  max-width: 760px;
  margin: 0 auto;
  padding: 72px var(--pad) 96px;
}

.back {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  margin-bottom: 40px;
}

.title {
  font-size: clamp(3rem, 10vw, 6rem);
  margin-bottom: 32px;
}

.body :deep(p) {
  font-size: 1.0625rem;
  margin-bottom: 18px;
  color: var(--ink-soft);
}

.body :deep(a) { color: var(--ink); }
</style>
