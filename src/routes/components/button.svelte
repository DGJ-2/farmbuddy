<script lang="ts">
  import { goto } from "$app/navigation";

  function routeTo(route: string) {
    goto(route);
  }

  export let buttonName = "";
  export let route = "";
</script>

<button class="btn-primary" on:click={() => routeTo(route)}>{buttonName}</button>

<style>
  .btn-primary {
    width: 80%;
    height: 40px;
    background-color: #b11116;
    color: #f0efea;
    border: none;
    border-radius: 12px;
    cursor: pointer;
    transition: background-color 0.2s ease;
  }

  .btn-primary:hover {
    background-color: #941012; /* slightly darker red */
  }

  .btn-primary:active {
    background-color: #7a0e0f; /* deeper red when clicked */
  }

  .btn-primary:focus {
    outline: none;
    box-shadow: 0 0 0 2px #f5f4f1; /* subtle focus outline */
  }
</style>
