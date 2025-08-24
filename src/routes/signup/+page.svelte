<!-- src/lib/Hello.svelte -->
<script lang="ts">
    import Logo from "$lib/assets/Logo.svelte";
    import Container from "../components/container.svelte";
    import TextField from "../components/text_field.svelte";
    import Button from "../components/button.svelte";
</script>

<div
    class="flex flex-col items-center justify-center gap-10 bg-[#FAF9F6] min-h-screen"
>
    <div class="flex">
        <Logo />
        <h1>FarmBuddy</h1>
    </div>

    <Container>
        <div
            class="flex flex-col items-center justify-center gap-7 w-[370px] h-[550px]"
        >
            <h2>Sign Up</h2>

            <div class="flex flex-col gap-3 items-center w-full">
                <div class="flex items-start w-[80%]">Full Name</div>
                <TextField placeholder="Enter Name"></TextField>
            </div>

            <div class="flex flex-col gap-3 items-center w-full">
                <div class="flex items-start w-[80%]">Email</div>
                <TextField placeholder="Enter Email"></TextField>
            </div>

            <div class="flex flex-col gap-3 items-center w-full">
                <div class="flex items-start w-[80%]">Password</div>
                <TextField placeholder="Enter Password"></TextField>
            </div>

            <Button buttonName="Sign Up"></Button>

            <h4 class="flex items-end text-[#6E6E6E]">
                Already have an account?
                <a class="text-[#D5B527]" href="/login">&nbsp;Log in</a>
            </h4>
        </div>
    </Container>
</div>
