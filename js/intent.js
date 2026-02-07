const intentSignals = {
    keystrokes: 0,
    startTime: Date.now(),
    pauses: [],
    lastKeyTime: null
};

const input = document.getElementById("intent-input");

input.addEventListener("keydown", () => {
    const now = Date.now();

    if (intentSignals.lastKeyTime) {
        const gap = now - intentSignals.lastKeyTime;
        if (gap > 800) {
            intentSignals.pauses.push(gap);
        }
    }

    intentSignals.keystrokes++;
    intentSignals.lastKeyTime = now;
});

input.addEventListener("input", () => {
    intentSignals.currentText = input.value;
});
