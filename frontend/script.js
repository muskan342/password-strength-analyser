
async function analysePassword() {

    const password = document.getElementById("password").value;

    const result = document.getElementById("result");
    const error = document.getElementById("error");
    const button = document.getElementById("analyseBtn");

    error.textContent = "";

    if (!password) {
        result.classList.add("hidden");
        error.textContent = "Please enter a password.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analysing...";

    try {

        const response = await fetch("/analyse", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                password: password
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        document.getElementById("score").textContent = data.score;

        document.getElementById("strength").textContent =
            data.strength;

        document.getElementById("length").textContent =
            data.length;

        document.getElementById("entropy").textContent =
            data.entropy;

        const progress = document.getElementById("progressBar");

        progress.style.width = data.score + "%";

        if (data.score < 30) {
            progress.style.background = "#ef4444";
        } else if (data.score < 50) {
            progress.style.background = "#f97316";
        } else if (data.score < 70) {
            progress.style.background = "#eab308";
        } else {
            progress.style.background = "#22c55e";
        }

        const suggestionList =
            document.getElementById("suggestions");

        suggestionList.innerHTML = "";

        if (data.suggestions.length === 0) {
            const item = document.createElement("li");
            item.textContent = "Your password passed all implemented checks.";
            suggestionList.appendChild(item);
        } else {

            data.suggestions.forEach(suggestion => {

                const item = document.createElement("li");

                item.textContent = suggestion;

                suggestionList.appendChild(item);

            });
        }

        result.classList.remove("hidden");

    } catch (err) {

        result.classList.add("hidden");
        error.textContent = err.message;

    } finally {

        button.disabled = false;
        button.textContent = "Analyse Password";

    }
}

