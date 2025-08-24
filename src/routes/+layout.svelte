<script lang="ts">
	import "../app.css";
	import favicon from "$lib/assets/favicon.svg";
	import { page } from "$app/stores";

	let { children, username = null } = $props<{
		children?: () => unknown;
		username?: string | null;
	}>();

	const navItems = [
		{ name: "Chatbot", href: "/chatbot" },
		{ name: "Journal", href: "/journal" },
		{ name: "Settings", href: "/settings" },
		{ name: "Logout", href: "/login" },
	];

	const noSidebarRoutes = ["/login", "/signup"];

	let currentPath = $derived($page.url.pathname);
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

<div class="flex h-screen">
	{#if !noSidebarRoutes.includes($page.url.pathname)}
		<aside
			class="flex flex-col w-72 bg-white p-4 shadow-[0px_0px_8px_rgba(0,0,0,0.2)] relative z-1"
		>
			<!-- Username -->
			<div class="flex items-center justify-start gap-5 mt-4 mb-6 mx-3">
				<div class="flex-shrink-0 w-10 h-10 bg-gray-400 rounded-full"></div>

				<h2 class="truncate">
					<!-- last name dapat naka P. -->
					{username ?? "Jordan Pogi"} 
				</h2>
			</div>

			<!-- Separator -->
			<hr class="border-[#D9D9D9]" />

			<!-- Navigation -->
			<nav class="flex flex-col my-4 gap-3">
				{#each navItems as item}
					<a
						href={item.href}
						class="rounded-lg px-3 py-2 transition-colors hover:bg-[#E2DCCA]
                 {currentPath === item.href
							? 'bg-[#F1EEE5] font-semibold'
							: ''}"
					>
						{item.name}
					</a>
				{/each}
			</nav>
		</aside>
	{/if}
	
	<!-- Main content -->
	<main class="flex-1 bg-[#FAF9F6] overflow-y-auto relative z-0">
		{@render children?.()}
	</main>
</div>
