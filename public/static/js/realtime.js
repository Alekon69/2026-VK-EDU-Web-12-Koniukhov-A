const page = document.querySelector(".answers");

const centrifuge = new Centrifuge(page.dataset.wsUrl, {
    getToken: async function () {
        const response = await fetch(page.dataset.tokenUrl);

        if (!response.ok) {
            throw new Error("Не удалось получить токен");
        }

        const data = await response.json();

        return data.token;
    }
});

const subscription = centrifuge.newSubscription(
    "question:" + page.dataset.questionId
);

centrifuge.on("connected", function () {
    console.log("Connected to Centrifugo");
});

subscription.on("subscribed", function () {
    console.log("Subscribed to question channel");
});

let answersVersion = 0;

subscription.on("publication", async function (ctx) {
    if (page.dataset.pageNumber !== "1") {
        alert("Появился новый ответ!");
        return;
    }

    const version = ++answersVersion;

    try {
        const response = await fetch(
            window.location.pathname + "?fragment=answers",
            { cache: "no-store" }
        );

        if (!response.ok) {
            throw new Error("Не удалось обновить ответы");
        }

        const html = await response.text();

        if (version !== answersVersion) {
            return;
        }

        const parser = new DOMParser();
        const newDocument = parser.parseFromString(html, "text/html");

        const newList = newDocument.getElementById("answers-list");

        document.getElementById("answers-list").replaceWith(newList);

        document.getElementById("answers-count").textContent =
            "Answers: " + newList.dataset.count;

        initializeVoteControls(newList);

    } catch (error) {
        console.error(error);
    }
});

subscription.subscribe();
centrifuge.connect();