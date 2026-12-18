(() => {
    "use strict";
    const $ = id => document.getElementById(id);
    const payload = JSON.parse($("diagram-data").textContent);
    const themeKey = `animated-architecture-diagrams.${payload.key}.theme`;
    const root = document.documentElement;
    const reduced = matchMedia("(prefers-reduced-motion: reduce)");
    const validTheme = value => value === "light" || value === "night";
    const storageBlocked = error => ["SecurityError","QuotaExceededError"].includes(error.name);
    function savedTheme() {
        try { return localStorage.getItem(themeKey); }
        catch (error) {
            if (!storageBlocked(error)) throw error;
            return null;
        }
    }
    function persistTheme(value) {
        try { localStorage.setItem(themeKey,value); }
        catch (error) { if (!storageBlocked(error)) throw error; }
    }
    function applyTheme(value, updateAddress = false) {
        root.dataset.theme = value;
        $("theme").setAttribute("aria-pressed", String(value === "night"));
        $("theme").title = value === "night" ? "Switch to light" : "Switch to dark";
        for (const link of document.querySelectorAll("a[data-theme-hop]")) {
            const url = new URL(link.href);
            url.searchParams.set("theme",value);
            link.href = url.href;
        }
        if (updateAddress) {
            const url = new URL(location.href);
            url.searchParams.set("theme",value);
            try { window.history.replaceState(window.history.state,"",url); }
            catch (error) { if (error.name !== "SecurityError") throw error; }
        }
    }
    const carried = new URLSearchParams(location.search).get("theme");
    const chosen = validTheme(carried) ? carried : savedTheme();
    applyTheme(validTheme(chosen) ? chosen : "light");
    if (validTheme(carried)) persistTheme(carried);
    $("theme").addEventListener("click", () => {
        const value = root.dataset.theme === "night" ? "light" : "night";
        applyTheme(value,true);
        persistTheme(value);
    });
    window.addEventListener("storage", event => {
        if (event.key === themeKey && validTheme(event.newValue) && root.dataset.theme !== event.newValue) {
            applyTheme(event.newValue,true);
        }
    });

    const svgNS = "http://www.w3.org/2000/svg";
    function svg(tag, attributes) {
        const created = document.createElementNS(svgNS,tag);
        for (const [key,value] of Object.entries(attributes)) created.setAttribute(key,value);
        return created;
    }
    function element(tag, attributes = {}, text = "") {
        const created = document.createElement(tag);
        for (const [key,value] of Object.entries(attributes)) created.setAttribute(key,value);
        created.textContent = text;
        return created;
    }
    const popup = element("section", {id:"inspector",class:"inspector",hidden:"",role:"dialog","aria-labelledby":"inspector-title"});
    const kind = element("p"), title = element("h2",{id:"inspector-title"});
    const header = element("div",{class:"inspector-header"});
    const left = element("div"), close = element("button",{type:"button","aria-label":"Close details"},"×");
    const fields = element("dl");
    left.append(kind,title);
    header.append(left,close);
    popup.append(header,fields);
    document.body.append(popup);

    let active = null, pin = null, pending = 0, onInspect = () => {};
    function dismiss(restore = false) {
        if (!active) return;
        const old = active;
        old.removeAttribute("data-selected");
        old.setAttribute("aria-expanded","false");
        popup.hidden = true;
        active = null;
        pin = null;
        if (restore) old.focus({preventScroll:true});
    }
    function position() {
        if (!active) return;
        const r = active.getBoundingClientRect();
        if ((!r.width && !r.height) || r.right < 0 || r.left > innerWidth || r.bottom < 0 || r.top > innerHeight) {
            dismiss();
            return;
        }
        const gap = 12;
        const t = pin ? pin.y : r.top, b = pin ? pin.y : r.bottom;
        const above = Math.max(0,t-gap*2), below = Math.max(0,innerHeight-b-gap*2);
        popup.style.maxHeight = `${Math.max(above,below,96)}px`;
        const box = popup.getBoundingClientRect();
        const x = pin ? pin.x : r.left+r.width/2;
        const y = below >= box.height ? b+gap : t-box.height-gap;
        popup.style.top = `${Math.max(gap,Math.min(y,innerHeight-box.height-gap))}px`;
        popup.style.left = `${Math.max(gap,Math.min(x-box.width/2,innerWidth-box.width-gap))}px`;
    }
    function inspect(trigger, info, event) {
        const keyboard = event.type === "keydown";
        if (active === trigger) {
            dismiss(keyboard);
            return;
        }
        dismiss();
        onInspect();
        active = trigger;
        const narrowTarget = trigger.matches(".route,.panel");
        pin = narrowTarget && !keyboard ? {x:event.clientX,y:event.clientY} : null;
        kind.textContent = info.type;
        title.textContent = info.name;
        fields.replaceChildren();
        for (const [name,value] of info.fields) {
            fields.append(element("dt",{},name));
            const dd = element("dd");
            if (Array.isArray(value)) {
                const list = element("ul");
                for (const item of value) list.append(element("li",{},item));
                dd.append(list);
            } else {
                dd.textContent = value;
            }
            fields.append(dd);
        }
        active.setAttribute("data-selected","");
        active.setAttribute("aria-expanded","true");
        popup.hidden = false;
        fields.scrollTop = 0;
        position();
        if (keyboard && active) close.focus({preventScroll:true});
    }
    for (const trigger of document.querySelectorAll(".diagram [data-ref]")) {
        const sheet = trigger.closest(".sheet").id;
        const info = payload.explain[sheet][trigger.dataset.ref];
        if (!info) throw Error(`Missing explanation: ${trigger.dataset.ref}`);
        trigger.setAttribute("role","button");
        trigger.setAttribute("tabindex","0");
        trigger.setAttribute("aria-label",info.name);
        trigger.setAttribute("aria-controls",popup.id);
        trigger.setAttribute("aria-expanded","false");
        trigger.addEventListener("click",event=>{event.stopPropagation();inspect(trigger,info,event);});
        trigger.addEventListener("keydown",event=>{
            if (!["Enter"," "].includes(event.key)) return;
            event.preventDefault();
            event.stopPropagation();
            if (!event.repeat) inspect(trigger,info,event);
        });
    }
    close.addEventListener("click",()=>dismiss(true));
    document.addEventListener("click",event=>{if (!popup.contains(event.target)) dismiss();});
    document.addEventListener("keydown",event=>{
        if (event.key === "Escape" && active) { event.preventDefault(); dismiss(true); }
    });
    function reposition(event) {
        if (!active || (event.target instanceof Node && popup.contains(event.target))) return;
        if (pin && event.type === "scroll") {
            dismiss();
            return;
        }
        cancelAnimationFrame(pending);
        pending = requestAnimationFrame(position);
    }
    window.addEventListener("resize",reposition);
    document.addEventListener("scroll",reposition,true);
    const scrollHints = new ResizeObserver(entries=>{
        for (const {target} of entries) {
            target.closest(".sheet").querySelector(".scroll-hint").hidden =
                !target.clientWidth || target.scrollWidth <= target.clientWidth+1;
        }
    });
    for (const viewport of document.querySelectorAll(".drawing")) scrollHints.observe(viewport);

    if (document.body.dataset.view !== "flow") return;
    const flowSelect = $("flow"), playButton = $("play");
    const flowState = {index:0,time:0,rate:1,playing:false,tick:0,last:0,phase:null,packets:[],arrived:false};
    const travel = 900, arrival = 430, hold = 850, interval = travel + arrival;
    let flow = payload.flows[0];
    let scene;
    for (const choice of payload.flows) flowSelect.add(new Option(choice.title,choice.id));
    const step = () => flow.steps[flowState.index];
    const duration = item => item.waves.length * interval + hold;
    const wire = key => scene.querySelector(`.wire[data-edge="${key}"]`);
    const marked = ref => scene.querySelector(`[data-ref="${ref}"]`);
    const explanation = key => payload.explain[flow.sheet][`edge:${key}`];
    function transport() {
        const done = flowState.index === flow.steps.length-1 && flowState.time >= duration(step());
        playButton.textContent = flowState.playing ? "Pause" : done ? "Replay" : "Play";
        playButton.setAttribute("aria-pressed", String(flowState.playing));
        playButton.disabled = reduced.matches;
        $("motion-note").hidden = !reduced.matches;
        $("previous").disabled = flowState.index === 0;
        $("next").disabled = flowState.index === flow.steps.length-1;
    }
    function pause() {
        flowState.playing = false;
        cancelAnimationFrame(flowState.tick);
        flowState.last = 0;
        transport();
    }
    onInspect = pause;
    function describe() {
        $("step-number").textContent = `Step ${flowState.index + 1} / ${flow.steps.length}`;
        $("step-title").textContent = step().title;
        $("step-copy").textContent = step().explain;
        $("step-route").textContent = step().waves.map(wave=>wave.map(key=>explanation(key).name).join(" + ")).join(" → ");
        [...$("step-list").querySelectorAll("button")].forEach((btn, i) => {
            if (i === flowState.index) btn.setAttribute("aria-current","step");
            else btn.removeAttribute("aria-current");
        });
        transport();
    }
    function illuminate(arrived, newArrivals, pulse) {
        for (const key of arrived) {
            const path = wire(key);
            path.classList.add("passed");
            for (const id of [path.dataset.from,path.dataset.to]) marked(`node:${id}`)?.classList.add("reached");
        }
        for (const key of newArrivals) {
            const target = marked(`node:${wire(key).dataset.to}`);
            if (target) target.classList.add("active");
        }
        for (const join of scene.querySelectorAll(".junction")) {
            const incoming = [...scene.querySelectorAll(`.wire[data-to="${join.dataset.join}"]`)];
            if (!incoming.every(path=>arrived.has(path.dataset.edge))) continue;
            join.classList.add("ready");
            if (pulse && incoming.some(path=>newArrivals.includes(path.dataset.edge))) join.classList.add("active");
        }
    }
    function prepare(wave, started, phase) {
        flowState.phase = phase;
        flowState.arrived = false;
        for (const old of scene.querySelectorAll(".active,.passed,.ready,.reached")) {
            old.classList.remove("active","passed","ready","reached");
        }
        const current = step();
        const earlier = flow.steps.slice(0,flowState.index);
        const completed = current.waves.slice(0,wave).flat();
        flowState.completed = new Set(earlier.flatMap(item=>item.waves.flat()).concat(completed));
        illuminate(flowState.completed, completed, false);
        for (const item of earlier) {
            for (const id of item.focus || []) marked(`node:${id}`)?.classList.add("reached");
        }
        const live = started ? current.waves[wave] || [] : [];
        const overlay = scene.querySelector('[data-layer="transport"]');
        overlay.replaceChildren();
        flowState.packets = live.map(key=>{
            const path = wire(key), kind = path.getAttribute("class").match(/\bkind-[a-z]+\b/)[0];
            path.classList.add("active");
            marked(`node:${path.dataset.from}`)?.classList.add("reached");
            const layer = svg("g",{class:kind});
            if (path.hasAttribute("mask")) layer.setAttribute("mask",path.getAttribute("mask"));
            const distance = path.getTotalLength();
            const trail = svg("path",{class:"track",d:path.getAttribute("d"),"stroke-dasharray":`${distance} ${distance}`});
            const packet = svg("g",{class:"packet"});
            packet.append(svg("circle",{class:"halo",cx:"0",cy:"0",r:"13"}),
                          svg("path",{class:`head ${kind}`,d:"M15 0 -8 8 -4 0 -8 -8Z"}));
            layer.append(trail,packet);
            overlay.append(layer);
            return {path,trail,packet,distance};
        });
        if (started && wave === current.waves.length) {
            for (const id of current.focus || []) marked(`node:${id}`)?.classList.add("active");
        }
    }
    function paint() {
        const s = step(), wave = Math.min(s.waves.length,Math.floor(flowState.time/interval));
        const started = flowState.playing || flowState.time > 0;
        const phase = `${flowState.index}:${wave}:${started}`;
        if (flowState.phase !== phase) prepare(wave,started,phase);
        const portion = Math.min(1,Math.max(0,(flowState.time-wave*interval)/travel));
        for (const {path,trail,packet,distance} of flowState.packets) {
            const at = distance*portion;
            const point = path.getPointAtLength(at);
            const before = path.getPointAtLength(Math.max(0,at-2));
            const after = path.getPointAtLength(Math.min(distance,at+2));
            const angle = Math.atan2(after.y-before.y,after.x-before.x)*180/Math.PI;
            trail.setAttribute("stroke-dashoffset", `${distance-at}`);
            packet.setAttribute("transform", `translate(${point.x} ${point.y}) rotate(${angle})`);
        }
        if (portion === 1 && !flowState.arrived) {
            flowState.arrived = true;
            const arrived = s.waves[wave] || [];
            illuminate(new Set([...flowState.completed,...arrived]),arrived,true);
        }
        const prior = flow.steps.slice(0,flowState.index).reduce((sum,item)=>sum+duration(item),0);
        $("progress").value = (prior+flowState.time)/flow.steps.reduce((sum,item)=>sum+duration(item),0);
    }
    function frame(stamp) {
        if (!flowState.playing) return;
        if (!flowState.last) flowState.last = stamp;
        flowState.time += Math.min(90,stamp-flowState.last)*flowState.rate;
        flowState.last = stamp;
        if (flowState.time >= duration(step())) {
            if (flowState.index === flow.steps.length-1) {
                flowState.time = duration(step());
                paint(); pause(); return;
            }
            flowState.index++;
            flowState.time = 0;
            dismiss();
            describe();
        }
        paint();
        flowState.tick = requestAnimationFrame(frame);
    }
    function jump(index, completed) {
        pause();
        dismiss();
        flowState.index = Math.min(flow.steps.length-1,Math.max(0,index));
        flowState.time = completed ? step().waves.length*interval || hold : 0;
        flowState.phase = null;
        describe();
        paint();
    }
    function select(id) {
        flow = payload.flows.find(item=>item.id===id);
        scene = $(flow.sheet);
        $("flow-intro").textContent = flow.intro;
        for (const sheet of document.querySelectorAll(".sheet")) sheet.hidden = sheet !== scene;
        $("step-list").replaceChildren(...flow.steps.map((item,index)=>{
            const li = element("li");
            const name = `${index+1}. ${item.title}`;
            const btn = element("button",{type:"button","aria-label":name,title:name},String(index+1));
            btn.addEventListener("click",()=>jump(index,true));
            li.append(btn);
            return li;
        }));
        jump(0,reduced.matches);
    }
    flowSelect.addEventListener("change",()=>select(flowSelect.value));
    $("speed").addEventListener("change",()=>{flowState.rate = Number($("speed").value);});
    playButton.addEventListener("click",()=>{
        if (reduced.matches) return;
        if (flowState.playing) { pause(); return; }
        if (flowState.index === flow.steps.length-1 && flowState.time >= duration(step())) jump(0,false);
        flowState.playing = true;
        flowState.last = 0;
        transport();
        flowState.tick = requestAnimationFrame(frame);
    });
    $("restart").addEventListener("click",()=>jump(0,reduced.matches));
    $("previous").addEventListener("click",()=>jump(flowState.index-1,true));
    $("next").addEventListener("click",()=>jump(flowState.index+1,true));
    reduced.addEventListener("change",()=>reduced.matches?jump(flowState.index,true):transport());
    document.addEventListener("visibilitychange",()=>{if (document.hidden) pause();});
    select(flow.id);
})();
