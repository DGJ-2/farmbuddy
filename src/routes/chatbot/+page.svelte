<script>
  import { page } from '$app/stores';
// Example username (replace with your store/prop later)
  export let username = null; 
         let message = "";
</script>

<aside class="w-64 h-screen bg-green-900 text-white flex flex-col p-4 relative">
  <!-- Logo and Title -->

<!-- Username -->
<div 
  class="absolute left-1/2 transform -translate-x-1/2"
  style="top:47px; font-family: 'Nunito', sans-serif; font-weight: 700; font-size: 28px; color:#2E2E2E;"
>
  {username ?? "Jordan Pogi "}
</div>


  <div 
    class="absolute flex items-center"
    style="top:50px; left:306px;"
  >
    <img src="/logo.png" alt="Logo" class="h-12 w-auto" />
    <span 
      class="ml-3"
      style="font-family: 'Poppins', sans-serif; font-size: 32px; font-weight: 600; color:#2E2E2E;"
    >
      Chatbot
    </span>
  </div>

  <!-- Navigation -->
  <nav 
  class="flex flex-col gap-3"
  style="margin-top: 200px;"  >

    <a
      href="/journal"
      class="p-2 rounded-lg hover:bg-gray-700 transition"
      class:selected={$page.url.pathname === '/journal' ? 'bg-gray-700' : ''}
    >
      Journal
    </a>
    <a
      href="/chatbot"
      class="p-2 rounded-lg hover:bg-gray-700 transition"
      class:selected={$page.url.pathname === '/chatbot' ? 'bg-gray-700' : ''}
    >
      Chatbot
    </a>
    <a
      href="/settings"
      class="p-2 rounded-lg hover:bg-gray-700 transition"
      class:selected={$page.url.pathname === '/settings' ? 'bg-gray-700' : ''}
    >
      Settings
    </a>
  </nav>
</aside>

<!-- Chatbot Input -->
<input
  bind:value={message}
  type="text"
  placeholder="Ask me about Farming"
  class="absolute border border-gray-400 rounded-lg px-4 py-2"
  style="top:1210px; left:400px; width:1150px; font-family: 'Nunito', sans-serif; font-size:16px;"
/>
<style>

  a.selected {
    background-color: #374151; /* gray-700 */
  }
</style>
