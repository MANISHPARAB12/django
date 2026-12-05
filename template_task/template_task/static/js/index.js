const topScrollbar = document.getElementById("topScrollbar");
const scrollbarContent = document.getElementById("scrollbarContent");

let isSyncing = false;

// Set scrollbar width according to website width
function updateScrollbarWidth() {
    scrollbarContent.style.width =
        document.documentElement.scrollWidth + "px";
}

// Top scrollbar controls entire website
topScrollbar.addEventListener("scroll", () => {
    if (isSyncing) return;

    isSyncing = true;

    window.scrollTo({
        left: topScrollbar.scrollLeft,
        top: window.scrollY,
        behavior: "instant"
    });

    isSyncing = false;
});

// Website scrolling updates top scrollbar
window.addEventListener("scroll", () => {
    if (isSyncing) return;

    isSyncing = true;

    topScrollbar.scrollLeft = window.scrollX;

    isSyncing = false;
});

// Update on resize
window.addEventListener("resize", updateScrollbarWidth);

// Initial setup
updateScrollbarWidth();