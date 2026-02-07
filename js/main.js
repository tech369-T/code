setInterval(() => {
    if (!intentSignals.currentText) return;

    console.clear();
    console.log("Intent Snapshot:");
    console.log("Text:", intentSignals.currentText);
    console.log("Keystrokes:", intentSignals.keystrokes);
    console.log("Pauses:", intentSignals.pauses);
}, 1500);
