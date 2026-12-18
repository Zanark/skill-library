(() => {
    "use strict";
    const stage = document.querySelector("[data-flow-stage]");
    const button = stage.querySelector("[data-flow-zoom]");
    button.addEventListener("click",()=>{
        const zoomed = stage.toggleAttribute("data-flow-zoomed");
        button.textContent = zoomed ? "Fit diagram" : "Zoom diagram";
        if (!zoomed) {
            for (const view of stage.querySelectorAll("[data-flow-view]")) view.scrollTo(0,0);
        }
    });
    button.hidden = false;
})();
