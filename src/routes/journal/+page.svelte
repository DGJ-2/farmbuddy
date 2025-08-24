<script>
  import { page } from '$app/stores';
</script>

<aside class="w-64 h-screen bg-gray-900 text-white flex flex-col p-4">
  <h1 class="text-xl font-bold mb-6">My App</h1>

  <nav class="flex flex-col gap-3">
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

<style>
  a.selected {
    background-color: #374151; /* gray-700 */
  }
</style>
