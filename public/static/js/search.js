const searchForm = document.getElementById("search-form");
const searchInput = document.getElementById("search-input");
const searchResults = document.getElementById("search-results");

let searchTimer;
let searchVersion = 0;

async function loadSuggestions(query, version) {
    try {
        const response = await fetch(searchForm.dataset.searchUrl + "?q=" + encodeURIComponent(query));

        if (!response.ok) {
            throw new Error("Ошибка поиска");
        }

        const data = await response.json();

        if (version !== searchVersion) {
            return;
        }

        searchResults.replaceChildren();

        for (const question of data.results) {
            const link = document.createElement("a");

            link.href = question.url;
            link.textContent = question.title;
            link.className = "list-group-item list-group-item-action";

            searchResults.append(link);
        }

        searchResults.classList.toggle("d-none", data.results.length === 0);

    } catch (error) {
        console.error(error);
    }
}

function scheduleSearch(delay) {
    clearTimeout(searchTimer);

    const version = ++searchVersion;
    const query = searchInput.value.trim();

    searchResults.classList.add("d-none");

    if (query.length < 2) {
        return;
    }

    searchTimer = setTimeout(function () {
        loadSuggestions(query, version);
    }, delay);
}

searchInput.addEventListener("input", function () {
    scheduleSearch(350);
});

searchForm.addEventListener("submit", function (event) {
    event.preventDefault();
    scheduleSearch(0);
});