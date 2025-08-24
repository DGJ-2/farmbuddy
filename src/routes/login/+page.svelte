<!-- src/lib/Hello.svelte -->
<script lang="ts">
    import Container from "../components/container.svelte";
    import TextField from "../components/text_field.svelte";
    import Button from "../components/button.svelte";
</script>

<div
    class="flex flex-col items-center justify-center gap-10 bg-[#FAF9F6] min-h-screen"
>
    <div class="flex">
        <img src="/logo.svg" alt="Logo" class="mx-4 h-10 w-auto" />
        <h1>FarmBuddy</h1>
    </div>

    <Container>
        <div
            class="flex flex-col items-center justify-center gap-7 w-[370px] h-[450px]"
        >
            <h2>Login</h2>

            <div class="flex flex-col gap-3 items-center w-full">
                <div class="flex items-start w-[80%]">Email</div>
                <TextField placeholder="Enter Email"></TextField>
            </div>

            <div class="flex flex-col gap-3 items-center w-full">
                <div class="flex items-start w-[80%]">Password</div>
                <TextField placeholder="Enter Password"></TextField>
            </div>

            <Button buttonName="Login" route="/chatbot"></Button>

            <!-- <h4 class="flex items-end text-[#6E6E6E]">
                Dont have an account?
                <a class="text-[#D5B527]" href="/signup">&nbsp;Sign up</a>
            </h4> -->
        </div>
    </Container>
</div>
