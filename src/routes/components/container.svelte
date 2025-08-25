<script>
    export let className = "";
</script>

<div class="w-auto h-auto {className}">
    <slot />
</div>

<style>
    div {
        background-color: white;
        box-shadow: 0px 0px 8px rgba(0, 0, 0, 0.2);
        border-radius: 20px;
    }
</style>
