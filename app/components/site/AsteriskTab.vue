<template>
  <div class="tab" aria-hidden="true">
    <AsteriskIcon class="spin" />
  </div>
</template>

<style scoped>
.tab {
  position: fixed;
  right: 0;
  top: calc(var(--nav-h) + 14px);
  z-index: 900;
  display: grid;
  place-items: center;
  width: 44px;
  height: 52px;
  background: var(--orange);
  color: var(--ink);
  border-radius: 10px 0 0 10px;
  font-size: 22px;
  pointer-events: none;
}

.spin { animation: spin 7s linear infinite; }

@keyframes spin { to { transform: rotate(360deg); } }

@media (max-width: 600px) {
  .tab { width: 34px; height: 42px; font-size: 18px; }
}
</style>
