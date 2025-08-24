<!-- src/lib/Hello.svelte -->
<script lang="ts">
  export let name = "world";     // prop
  let count = 0;                  // local state
  $: doubled = count * 2;         // reactive statement
</script>

<h1>Hello {name}!</h1>
<button on:click={() => count++}>
  Clicked {count} times (doubled = {doubled})
</button>

<style>
  button { padding: .5rem .75rem; border-radius: .5rem; }
</style>
