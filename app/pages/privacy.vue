<script setup lang="ts">
import { LINKS } from '~/data/site'

useHead({ title: 'Privacy | Abdur Rehman' })
</script>

<template>
  <LegalPage title="Privacy">
    <p>This site does not use cookies, analytics or tracking scripts, and it does not collect personal data.</p>
    <p>Contact links open your own email client or an external site (GitHub, LinkedIn, ARTechOps). Anything you send by email is used only to reply to you.</p>
    <p>Fonts are loaded from Google Fonts, which receives your IP address as part of the request.</p>
    <p>Questions: <a :href="`mailto:${LINKS.email}`">{{ LINKS.email }}</a></p>
  </LegalPage>
</template>
