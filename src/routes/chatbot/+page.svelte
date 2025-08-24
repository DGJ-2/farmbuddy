<script>
  import TextField from "../components/text_field.svelte";

  let message = "";
</script>

<!-- Logo and Title -->
<div class="flex items-center p-7">
  <img src="/logo.png" alt="Logo" class="h-12 w-auto" />
  <h1 class="ml-3">Chatbot</h1>
</div>

<!-- Chatbot Input -->
<div class="flex absolute w-full justify-center bottom-0 mb-8">
  <TextField
    placeholder="Ask me about farming"
    color="#FFF"
    className="shadow-[0px_0px_8px_rgba(0,0,0,0.3)]"
  ></TextField>
</div>
