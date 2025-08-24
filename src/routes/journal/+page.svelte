<script>
  import TextField from "../components/text_field.svelte";
  // Example messages
  let messages = [
    { id: 1, sender: "user", text: "Hello!" },
    { id: 2, sender: "bot", text: "Hi Pogi 👋, what do you want to take note today?" },
    { id: 3, sender: "user", text: "I learned Svelte today!" },
  ];

  let currMessage = "";
</script>

<!-- Logo and Title -->
<div class="flex items-center p-7">
  <img src="/logo.svg" alt="Logo" class="mx-2 h-10 w-auto" />
  <h1 class="ml-3">Journal</h1>
</div>

<!-- Messages -->
<div class="flex justify-center w-full">
  <div class="w-3/5 overflow-y-auto space-y-4">
    {#each messages as msg}
      <div
        class="flex {msg.sender === 'user' ? 'justify-end' : 'justify-start'}"
      >
        <div
          class="max-w-[70%] px-4 py-2 rounded-2xl shadow break-words
            {msg.sender === 'user'
            ? 'bg-[#B11116] text-white rounded-br-none'
            : 'bg-white rounded-bl-none'}"
        >
          {msg.text}
        </div>
      </div>
    {/each}
  </div>
</div>

<!-- Chatbot Input -->
<div class="flex justify-center absolute bottom-0 w-full mb-8">
  <div class="flex w-3/5">
    <TextField
      placeholder="Ask me about farming"
      color="#FFF"
      className="shadow-[0px_0px_8px_rgba(0,0,0,0.2)]"
      width="w-full"
      bind:value={currMessage}
    >
      <button
        class="bg-[#D5B527] text-white ml-4 px-4 py-2 rounded-full hover:bg-red-700 transition-all duration-75"
      >
        Send
      </button>
    </TextField>
  </div>
</div>
