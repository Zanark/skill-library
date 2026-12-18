(() => {
    "use strict";
    const root = document.documentElement;
    const button = document.querySelector("[data-arrow-motion-toggle]");
    const key = `architecture-arrow-motion.${document.body.dataset.arrowMotionKey}`;
    const valid = value => value === "paused" || value === "playing";
    const carried = new URLSearchParams(location.search).get("arrowMotion");
    const storageUnavailable = error => ["SecurityError","QuotaExceededError"].includes(error.name);
    function saved() {
        try { return localStorage.getItem(key); }
        catch (error) {
            if (!storageUnavailable(error)) throw error;
            return null;
        }
    }
    let preference = valid(carried) ? carried : saved();
    function updateLinks() {
        if (!valid(preference)) return;
        for (const link of document.querySelectorAll("a[data-theme-hop]")) {
            const url = new URL(link.href);
            url.searchParams.set("arrowMotion",preference);
            link.href = url.href;
        }
    }
    updateLinks();
    if (!button) return;

    const wires = [...document.querySelectorAll("svg path.wire[data-edge]")];
    if (!wires.length) return;
    const reduced = matchMedia("(prefers-reduced-motion: reduce)");
    let paused = reduced.matches || preference === "paused";
    const svgNS = "http://www.w3.org/2000/svg";
    const path = wire => {
        const element = document.createElementNS(svgNS,"path");
        for (const attribute of ["d","transform","pathLength"]) {
            if (wire.hasAttribute(attribute)) element.setAttribute(attribute,wire.getAttribute(attribute));
        }
        return element;
    };
    const sheets = new Set();
    const overlays = wires.map((wire,index)=>{
        const svg = wire.ownerSVGElement;
        const layer = path(wire);
        const existingMask = wire.getAttribute("mask");
        const style = getComputedStyle(wire);
        layer.setAttribute("class","arrow-motion-sheen");
        layer.setAttribute("aria-hidden","true");
        // A moving highlight must not fill the original dash gaps or an unrelated crossing.
        if (style.strokeDasharray !== "none") {
            const ink = path(wire);
            ink.setAttribute("fill","none");
            ink.setAttribute("stroke","white");
            ink.setAttribute("stroke-width",style.strokeWidth);
            ink.setAttribute("stroke-dasharray",style.strokeDasharray);
            ink.setAttribute("stroke-dashoffset",style.strokeDashoffset);
            ink.setAttribute("stroke-linecap",style.strokeLinecap);
            if (existingMask) ink.setAttribute("mask",existingMask);
            const mask = document.createElementNS(svgNS,"mask");
            mask.id = `arrow-motion-ink-${index}`;
            mask.setAttribute("maskUnits","userSpaceOnUse");
            for (const attr of ["x","y","width","height"]) mask.setAttribute(attr,svg.viewBox.baseVal[attr]);
            mask.append(ink);
            svg.querySelector("defs").append(mask);
            layer.setAttribute("mask",`url(#${mask.id})`);
        } else if (existingMask) {
            layer.setAttribute("mask",existingMask);
        }
        layer.style.setProperty("--arrow-motion-ink",style.stroke);
        wire.after(layer);
        sheets.add(svg);
        return [wire,layer];
    });
    const observer = new IntersectionObserver(entries=>{
        for (const {target,isIntersecting} of entries) target.toggleAttribute("data-arrow-motion-in-view",isIntersecting);
    });
    for (const sheet of sheets) observer.observe(sheet);
    new MutationObserver(()=>{
        for (const [wire,layer] of overlays) layer.style.setProperty("--arrow-motion-ink",getComputedStyle(wire).stroke);
    }).observe(root,{attributes:true,attributeFilter:["data-theme"]});

    function update() {
        root.dataset.arrowMotion = paused || document.hidden ? "paused" : "playing";
        button.textContent = paused ? "Play arrow motion" : "Pause arrow motion";
    }
    button.addEventListener("click",()=>{
        paused = !paused;
        preference = paused ? "paused" : "playing";
        try { localStorage.setItem(key,preference); }
        catch (error) { if (!storageUnavailable(error)) throw error; }
        const url = new URL(location.href);
        url.searchParams.set("arrowMotion",preference);
        try { history.replaceState(history.state,"",url); }
        catch (error) { if (error.name !== "SecurityError") throw error; }
        updateLinks();
        update();
    });
    reduced.addEventListener("change",()=>{
        paused = reduced.matches || preference === "paused";
        update();
    });
    document.addEventListener("visibilitychange",update);
    button.hidden = false;
    update();
})();
