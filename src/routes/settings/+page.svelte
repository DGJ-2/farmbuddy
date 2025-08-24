<script lang="ts">
    import TextField from "../components/text_field.svelte";
    import Button from "../components/button.svelte";
    import Container from "../components/container.svelte";

    let name: string = "";
    let email: string = "";
    let password: string = "";

    function saveSettings() {
        console.log("Saving settings:", { name, email, password });
        // TODO: call API to save
    }
</script>

<!-- Logo and Title -->
<div class="flex items-center p-7">
    <img src="/logo.svg" alt="Logo" class="mx-2 h-10 w-auto" />
    <h1 class="ml-3">Settings</h1>
</div>

<div class="flex w-full h-1/2 justify-center items-end">
    <div class="w-4/5">
        <Container className="p-6">
            <form class="space-y-5" on:submit|preventDefault={saveSettings}>
                <!-- Name -->
                <div class="flex items-center">
                    <label for="name" class="w-50"><h3>Name</h3></label>
                    <TextField
                        placeholder="Enter your name"
                        width="w-full"
                        className="shadow-sm"
                        bind:value={name}
                    ></TextField>
                </div>
                <!-- Email -->
                <div class="flex items-center">
                    <label for="email" class="w-50"><h3>Email</h3></label>
                    <TextField
                        placeholder="Enter a new email"
                        width="w-full"
                        className="shadow-sm"
                        type="email"
                        bind:value={email}
                    ></TextField>
                </div>
                <!-- Password -->
                <div class="flex items-center">
                    <label
                        for="password"
                        class="block text-sm font-medium text-gray-700 w-50"
                        ><h3>Password</h3></label
                    >
                    <TextField
                        placeholder="Enter your Name"
                        width="w-full"
                        className="shadow-sm"
                        type="password"
                        bind:value={password}
                    ></TextField>
                </div>
                <!-- Save Button -->
                <div class="flex justify-center w-full mt-8">
                    <Button buttonName="Save"></Button>
                </div>
            </form>
        </Container>
    </div>
</div>
