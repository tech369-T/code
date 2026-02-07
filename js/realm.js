window.addEventListener("load", () => {
    const header = document.getElementById("realm-header");

    setTimeout(() => {
        header.style.opacity = "1";
        header.style.pointerEvents = "auto";
    }, 1500);
});
