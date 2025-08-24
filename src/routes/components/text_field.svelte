<script lang="ts">
  export let placeholder = "";
  export let className = "";
  export let color = "#F0EFEA";
  export let width = "w-4/5";
  export let type = "text";
  
  export let value: string = "";
</script>

<input
  type={type}
  bind:value
  {placeholder}
  class="text-input bg-[{color}] {className} {width}"
/>
<slot />

<style>
  .text-input {
    padding: 12px 16px;
    border: none;
    border-radius: 12px;
    font-size: 1rem;
  }

  .text-input::placeholder {
    color: #6e6e6e;
  }

  .text-input:focus {
    outline: none;
    box-shadow: 0 0 0 2px #d5b527;
  }
</style>
