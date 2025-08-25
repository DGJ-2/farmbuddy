<script lang="ts">
    import Container from "../components/container.svelte";
    import { createEventDispatcher } from "svelte";

    const dispatch = createEventDispatcher();

    let selectedUser: string | null = null;
    let users = [
        { id: 1, name: "David Andal", creditScore: 720 },
        { id: 2, name: "Justin Gonzales", creditScore: 640 },
        { id: 3, name: "Jordan Sta. Maria", creditScore: 580 },
    ];

    let uploadedFiles: File[] = [];

    function handleFileUpload(event: Event) {
        const input = event.target as HTMLInputElement;
        if (input.files) {
            uploadedFiles = [...uploadedFiles, ...Array.from(input.files)];
        }
    }

    function viewCreditScore(userId: number) {
        selectedUser = userId.toString();
    }
</script>

<!-- Logo and Title -->
<div class="flex items-center p-7">
    <img src="/logo.svg" alt="Logo" class="mx-2 h-10 w-auto" />
    <h1 class="ml-3">Admin</h1>
</div>

<div class="flex flex-row p-8 gap-4 justify-center">
    <!-- User Selection -->
    <Container className="p-6 h-full w-1/4">
        <h2 class="text-lg font-semibold mb-2">Select User</h2>
        <ul class="space-y-2">
            {#each users as user}
                <li>
                    <button
                        on:click={() => viewCreditScore(user.id)}
                        class="w-full text-left px-4 py-2 h-10 hover:bg-[#E2DCCA] cursor-pointer
                        transition-[background-color] duration-[0.2s] ease-[ease] rounded-xl border-[none]
                        {selectedUser === user.id.toString()
                            ? 'bg-[#E2DCCA] font-semibold'
                            : 'bg-[#F1EEE5]'}"
                    >
                        {user.name}
                    </button>
                </li>
            {/each}
        </ul>
    </Container>

    <div class="flex flex-col gap-4 h-fit w-3/4">
        {#if selectedUser}
            {#each users.filter((u) => u.id.toString() === selectedUser) as user}
                <!-- Credit Score Section -->
                <Container className="p-6 h-full">
                    <h2 class="text-lg font-semibold mb-2">Credit Score</h2>
                    <p class="text-gray-700">
                        {user.name}'s Credit Score:
                        <span
                            class="font-bold {user.creditScore >= 700
                                ? 'text-green-600'
                                : user.creditScore >= 600
                                  ? 'text-yellow-600'
                                  : 'text-red-600'}"
                        >
                            {user.creditScore}
                        </span>
                    </p>
                </Container>

                <!-- File Upload Section -->
                <Container className="p-6 h-full">
                    <h2 class="text-lg font-semibold mb-2">Upload Documents</h2>
                    <input
                        type="file"
                        multiple
                        on:change={handleFileUpload}
                        class="mb-4"
                    />
                    <h3 class="text-md font-medium mb-2">Uploaded Files:</h3>
                    {#if uploadedFiles.length > 0}
                        <ul class="list-disc list-inside text-gray-600">
                            {#each uploadedFiles as file}
                                <li>{file.name}</li>
                            {/each}
                        </ul>
                    {:else}
                        <p class="text-gray-500 italic">
                            No files uploaded yet.
                        </p>
                    {/if}
                </Container>
            {/each}
        {/if}
    </div>
</div>
