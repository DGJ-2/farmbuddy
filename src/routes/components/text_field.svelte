<script>
    export let placeholder = "";
</script>

<input
  type="email"
  placeholder={placeholder}
  class="text-input"
/>

<style>
  .text-input {
    width: 80%;
    padding: 12px 16px;
    border: none;
    border-radius: 12px;
    background-color: #F0EFEA;
    font-size: 1rem;
  }

  .text-input::placeholder {
    color: #6E6E6E;
  }

  .text-input:focus {
    outline: none;
    box-shadow: 0 0 0 2px #3b82f6;
  }
</style>
