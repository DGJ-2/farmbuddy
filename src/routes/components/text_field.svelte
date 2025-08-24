<script>
    export let placeholder = "";
    export let color = "#F0EFEA";
    export let className = "";
</script>

<input
  type="email"
  placeholder={placeholder}
  class="text-input bg-[{color}] {className}"
/>

<style>
  .text-input {
    width: 80%;
    padding: 12px 16px;
    border: none;
    border-radius: 12px;
    font-size: 1rem;
  }

  .text-input::placeholder {
    color: #6E6E6E;
  }

  .text-input:focus {
    outline: none;
    box-shadow: 0 0 0 2px #D5B527;
  }
</style>
