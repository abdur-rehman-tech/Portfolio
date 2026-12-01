<script setup lang="ts">
import { LINKS } from '~/data/site'

useHead({ title: 'Terms | Abdur Rehman' })
</script>

<template>
  <LegalPage title="Terms">
    <p>The content of this site (text, photos and design) belongs to Abdur Rehman unless stated otherwise. Please do not reuse it without permission.</p>
    <p>Project descriptions are summaries of real work and are provided for information only.</p>
    <p>The source code is released under the MIT licence in the repository.</p>
    <p>Contact: <a :href="`mailto:${LINKS.email}`">{{ LINKS.email }}</a></p>
  </LegalPage>
</template>
