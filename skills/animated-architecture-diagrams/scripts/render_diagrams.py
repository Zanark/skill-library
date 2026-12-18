"""Render linked offline diagram and flow pages from one reviewed JSON model."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import sys
import unicodedata
import zipfile
from pathlib import Path

from diagram_model import ARROW, KINDS, ROOT, Box, face, length, official_icons, read_model, require


VERSION = 2
ASSETS = ROOT / "assets"
KINDS_LABEL = {"request": "Request / control", "data": "Evidence / data", "result": "Result",
               "permission": "Identity / access", "optional": "Optional connection"}
SHAPE_LABEL = {"actor": "Person", "component": "Software", "artifact": "Artifact", "store": "Data store",
               "decision": "Decision", "deployment": "Deployment", "identity": "Identity", "service": "Service"}
SHAPES_USED = ("actor", "component", "artifact", "store", "decision", "deployment", "identity", "service")
GLYPHS = {
    "actor": '<circle cx="12" cy="5" r="3.1"/><path d="M12 8.1v8m-7-5h14m-7 5-6 7m6-7 6 7"/>',
    "component": '<rect x="4" y="3" width="17" height="18" rx="1"/><path d="M2 7h6v4H2zm0 6h6v4H2z"/>',
    "artifact": '<path d="M5 2h10l5 5v15H5z M15 2v5h5 M9 12h7m-7 4h6"/>',
    "store": '<path d="M3 6v13c0 2 4 4 9 4s9-2 9-4V6"/><ellipse cx="12" cy="6" rx="9" ry="4"/>',
    "decision": '<path d="m12 2 10 10-10 10L2 12Z"/>',
    "deployment": '<path d="M3 7 8 2h13v15l-5 5H3z M3 7h13l5-5m-5 5v15"/>',
    "identity": '<circle cx="7" cy="8" r="4.3"/><path d="m10 11 11 11m-5-5 3-3m-1 5 3-3"/>',
    "service": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 10h18m-14-3h.1m3 0h.1"/>',
}
SUN = '<circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3m-17-7 2 2m12 12-2-2m0-10 2-2M7 17l-2 2"/>'
MOON = '<path d="M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10Z"/>'
POLICY = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'"
esc = html.escape


def json_payload(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def glyph(shape, x, y, size=1, klass="role-icon"):
    return f'<g class="{klass}" transform="translate({x} {y}) scale({size})" aria-hidden="true">{GLYPHS[shape]}</g>'


def approx(text, size):
    # Conservative whitespace and broad-character allowances, not a font measurement.
    return sum(1 if unicodedata.east_asian_width(c) in {"W", "F"} else
               .28 if c in " .,:;!il'|I" else .85 if c in "MW@%w" else .6 for c in text) * size


def wrap(value, width, size, maximum, owner):
    lines = []
    for paragraph in value.split("\n"):
        line = ""
        for word in paragraph.split():
            trial = f"{line} {word}" if line else word
            if line and approx(trial, size) > width:
                lines.append(line)
                line = word
            else:
                line = trial
        if line:
            lines.append(line)
    require(len(lines) <= maximum and all(approx(line, size) <= width for line in lines),
            f"{owner}: label does not fit. Widen it, shorten its visible label or split the sheet; keep details in the dialog.")
    return lines


def label(lines, x, y, style, *, lead=19, center=False):
    anchor = ' text-anchor="middle"' if center else ""
    return "".join(f'<text class="{style}" x="{x}" y="{y+i*lead}"{anchor}>{esc(line)}</text>'
                   for i,line in enumerate(lines))


def box_shape(b, role):
    x, y, w, h = b.x, b.y, b.w, b.h
    r, foot = b.r, b.b
    if role == "decision":
        return f'<path class="node-shape" d="M{x} {b.cy} {b.cx} {y} {r} {b.cy} {b.cx} {foot}Z"/>'
    if role == "store":
        ry=7
        return (f'<path class="node-shape" d="M{x} {y+ry} A{w/2} {ry} 0 0 1 {r} {y+ry} V{foot-ry} '
                f'A{w/2} {ry} 0 0 1 {x} {foot-ry}Z"/>'
                f'<ellipse class="facet" cx="{b.cx}" cy="{y+ry}" rx="{w/2}" ry="{ry}"/>')
    if role == "artifact":
        return (f'<path class="node-shape" d="M{x} {y}H{r-14}L{r} {y+14}V{foot}H{x}Z"/>'
                f'<path class="facet" d="M{r-14} {y}V{y+14}H{r}Z"/>')
    if role == "deployment":
        return (f'<path class="node-shape" d="M{x} {y+8}L{x+12} {y}H{r}V{foot-8}L{r-12} {foot}H{x}Z"/>'
                f'<path class="facet" d="M{x} {y+8}L{x+12} {y}H{r}L{r-12} {y+8}Z"/>')
    return f'<rect class="node-shape" x="{x}" y="{y}" width="{w}" height="{h}" rx="7"/>'


def svg_node(n, asset):
    b = Box(*n["box"])
    role = n["shape"]
    title = n["title"]
    size = 34
    dy = b.cy - size/2
    offset = 53
    visual = glyph(role,b.x+13,b.cy-13,1.08)
    if asset:
        visual = (f'<rect class="official-mat" x="{b.x+8}" y="{dy-4}" width="{size+8}" height="{size+8}" rx="5"/>'
                  f'<image href="{asset["uri"]}" x="{b.x+12}" y="{dy}" width="{size}" height="{size}" '
                  f'preserveAspectRatio="xMidYMid meet" aria-label="{esc(asset["product"])}"/>')
        offset = 58
    elif role == "decision":
        visual = ""
        offset = 0
    sub = n.get("product", n.get("subtitle", ""))
    width = b.w - offset - 14
    name = wrap(title, width if role != "decision" else b.w * .66, 16, 1 if role == "decision" else 2, n["id"])
    detail = wrap(sub, width, 13, 1, n["id"]) if sub and role != "decision" else []
    require(len(name) == 1 or not detail or b.h >= 82,
            f'{n["id"]}: give a two-line title plus subtitle at least 82 units of height, or shorten the title.')
    first = b.cy + (5 if not detail else -5) - 11*(len(name)-1)
    return (f'<g class="node shape-{role}" data-node="{n["id"]}" data-ref="node:{n["id"]}">'
            f'<title>{esc(title.replace(chr(10), " "))}</title>{box_shape(b,role)}{visual}'
            + label(name, b.cx if role == "decision" else b.x+offset, first,
                    "node-title", center=role=="decision", lead=22)
            + label(detail, b.x+offset, first+22*(len(name)-1)+20, "node-note") + "</g>")


def segment_path(points):
    return "M" + " L".join(f"{x} {y}" for x,y in points)


def hit_path(points, crossings):
    if not crossings:
        return segment_path(points)
    segments = []
    for a, b in zip(points, points[1:]):
        distances = sorted(length(a,p) for p in crossings if length(a,p)+length(p,b) == length(a,b))
        dx,dy = face(a,b)
        start = 0
        for distance in distances + [length(a,b)+9]:
            end = distance-9
            if end > start:
                segments.append(segment_path([(a[0]+dx*start,a[1]+dy*start),(a[0]+dx*end,a[1]+dy*end)]))
            start = distance+9
    return " ".join(segments)


def diagram(sheet, icons, diagram_css, *, standalone=False):
    definition = sheet["definition"]
    sid = definition["id"]
    w, h = definition["canvas"]
    parts = [f'<svg class="diagram" xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
             f'style="--diagram-min:{round(w*.94)}px" '
             f'viewBox="0 0 {w} {h}" aria-labelledby="{sid}-title {sid}-desc" role="group">'
             f'<title id="{sid}-title">{esc(definition["title"])}</title><desc id="{sid}-desc">{esc(definition["caption"])}</desc>']
    if standalone:
        parts.append(f'<style>{diagram_css}</style>')
    parts.append("<defs>")
    for kind in KINDS:
        parts.append(f'<marker id="{sid}-{kind}-arrow" markerWidth="{ARROW}" markerHeight="{ARROW}" '
                     'markerUnits="userSpaceOnUse" viewBox="0 0 16 16" orient="auto" refX="15" refY="8">'
                     f'<path class="head kind-{kind}" d="M0 1 16 8 0 15Z"/></marker>')
    for key, crossings in sheet["gaps"].items():
        parts.append(f'<mask id="{sid}-{key}-under" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
                     f'<rect width="{w}" height="{h}" fill="white"/>')
        parts += [f'<rect x="{x-9}" y="{y-9}" width="18" height="18" fill="black"/>' for x,y in crossings]
        parts.append("</mask>")
    parts.append(f'</defs><rect class="paper" width="{w}" height="{h}"/>'
                 + label(wrap(definition["title"],w-56,28,1,sid),28,47,"figure-title"))
    for panel in definition["panels"]:
        box = Box(*panel["box"])
        key = panel["id"]
        parts.append(f'<g class="panel tone-{panel["tone"]}" data-ref="panel:{key}">'
                     f'<title>{esc(panel["title"])}</title>'
                     f'<rect class="panel-shape" x="{box.x}" y="{box.y}" width="{box.w}" height="{box.h}" rx="10"/>'
                     + label(wrap(panel["title"],box.w-44,19,1,key),box.x+22,box.y+33,"layer-title")
                     + label(wrap(panel.get("subtitle",""),box.w-44,13,2,key),box.x+22,box.y+57,"layer-note",lead=18)
                     + "</g>")
    for key, edge in sheet["edges"].items():
        mask = f' mask="url(#{sid}-{key}-under)"' if key in sheet["gaps"] else ""
        kind = edge["kind"]
        marker = f' marker-end="url(#{sid}-{kind}-arrow)"' if edge["to"] in sheet["nodes"] else ""
        points = sheet["paths"][key]
        parts.append(f'<g class="route" data-ref="edge:{key}"><title>{esc(edge["label"])}</title>'
                     f'<path class="wire kind-{kind}" data-edge="{key}" data-from="{edge["from"]}" data-to="{edge["to"]}" '
                     f'd="{segment_path(points)}"{mask}{marker}/>'
                     f'<path class="click-path" d="{hit_path(points,sheet["gaps"].get(key,()))}"/>')
        if "tag" in edge:
            x,y = edge["tag"]
            width = approx(edge["label"],13)
            tag = Box(x-width/2-3,y-14,width+6,19)
            require(tag.inside(Box(0,0,w,h),14,78)
                    and not any(tag.overlaps(Box(*node["box"])) for node in sheet["nodes"].values()),
                    f"{key}: the route label crowds a block, margin or header.")
            parts.append(label([edge["label"]],x,y,"wire-label",center=True))
        parts.append("</g>")
    for n in sheet["nodes"].values():
        parts.append(svg_node(n, icons.get(n.get("icon"))))
    for join in sheet["joins"].values():
        key = join["id"]
        x,y = join["at"]
        parts.append(f'<g class="junction" data-join="{key}" data-ref="join:{key}">'
                     f'<title>{esc(join["title"])}</title><circle class="join-pulse" cx="{x}" cy="{y}" r="11"/>'
                     f'<circle class="join-dot" cx="{x}" cy="{y}" r="5"/></g>')
    parts.append('<g data-layer="transport" aria-hidden="true"/></svg>')
    return "".join(parts)


def details(sheet, model_status):
    data = {}
    def explain(ref, name, kind, obj, fields):
        data[ref] = {"name": name, "type": kind, "fields": fields + list(obj.get("details", {}).items())}

    names = {key: obj["title"].replace("\n"," ") for key,obj in {**sheet["nodes"], **sheet["joins"]}.items()}
    for n in sheet["nodes"].values():
        key = n["id"]
        parent = next(p for p in sheet["definition"]["panels"] if p["id"] == n["panel"])
        inputs = [f'{names[edge["from"]]}: {edge["label"]}' for edge in sheet["edges"].values() if edge["to"] == key]
        outputs = [f'{names[edge["to"]]}: {edge["label"]}' for edge in sheet["edges"].values() if edge["from"] == key]
        explain(f"node:{key}", names[key], n.get("product", SHAPE_LABEL[n["shape"]]), n, [
            ["What it does", n["purpose"]], ["How it works / dependencies", n["uses"]],
            ["Features", n["features"]], ["Inputs and controls", inputs or "No incoming path on this sheet."],
            ["Outputs", outputs or "This sheet ends here."], ["Owner", n["owner"]],
            ["State and access", n["state"]], ["Limits", n["limits"]], ["If it fails", n["failure"]],
            ["Boundary / status", f'{parent["title"]} · {n.get("status",model_status)}'],
            ["Evidence", n["evidence"]],
        ])
    for p in sheet["definition"]["panels"]:
        nodes = [names[n["id"]] for n in sheet["nodes"].values() if n["panel"] == p["id"]]
        explain(f'panel:{p["id"]}', p["title"], "Boundary", p, [
            ["Why this boundary exists", p["purpose"]],
            ["What it contains", nodes],
            ["Scope and trust", p["boundary"]], ["Evidence", p["evidence"]],
        ])
    for e in sheet["edges"].values():
        explain(f'edge:{e["id"]}', e["label"], KINDS_LABEL[e["kind"]], e, [
            ["Direction", f'{names[e["from"]]} → {names[e["to"]]}'], ["What it carries", e["meaning"]],
            ["When and under what rules", e["contract"]], ["If it fails", e["failure"]], ["Evidence", e["evidence"]],
        ])
    for n in sheet["joins"].values():
        inbound = [f'{names[e["from"]]}: {e["label"]}' for e in sheet["edges"].values() if e["to"] == n["id"]]
        recipient = next(names[e["to"]] for e in sheet["edges"].values() if e["from"] == n["id"])
        explain(f'join:{n["id"]}', n["title"], "Junction", n, [
            ["What joins", n["purpose"]], ["Inputs that retain their meaning", inbound],
            ["One output to", recipient], ["What stays separate", n["uses"]],
            ["Release condition", n["ready"]], ["If an input is missing", n["failure"]], ["Evidence", n["evidence"]],
        ])
    return data


def legend():
    shapes = "".join(f'<span><svg viewBox="0 0 24 24" aria-hidden="true">{glyph(shape,0,0)}</svg>{SHAPE_LABEL[shape]}</span>'
                     for shape in SHAPES_USED)
    kinds = "".join(f'<span><i class="swatch kind-{kind}" aria-hidden="true"></i>{KINDS_LABEL[kind]}</span>' for kind in KINDS)
    return ('<aside class="legend" aria-label="Diagram legend"><h2>How to read the picture</h2>'
            f'<div class="legend-row">{shapes}</div><div class="legend-row">{kinds}</div>'
            '<p>Follow the arrowhead. A dot marks a real join. A gap at a crossing means the paths do not join.</p></aside>')


def controls():
    return ('<section class="player" data-flow-controls aria-label="Flow playback"><div class="toolbar" data-flow-toolbar>'
            '<label>Flow <select id="flow"></select></label>'
            '<button type="button" class="primary" id="play" aria-pressed="false">Play</button>'
            '<button type="button" id="restart">Restart</button>'
            '<button type="button" id="previous" aria-label="Previous step">‹</button>'
            '<button type="button" id="next" aria-label="Next step">›</button>'
            '<label>Speed <select id="speed"><option value=".6">0.6×</option><option value="1" selected>1×</option>'
            '<option value="1.7">1.7×</option></select></label>'
            '<button type="button" data-flow-zoom hidden>Zoom diagram</button></div><p class="hint" id="flow-intro"></p>'
            '<div class="narration" data-flow-narration aria-live="polite"><span id="step-number"></span><div>'
            '<strong id="step-title"></strong><p id="step-copy"></p><p id="step-route" aria-live="off"></p></div></div>'
            '<progress id="progress" value="0" max="1" aria-label="Flow progress"></progress>'
            '<p class="hint" id="motion-note" hidden>Reduced motion: use Previous, Next or select a step.</p>'
            '<ol id="step-list" class="steps" data-flow-steps aria-label="Walkthrough steps"></ol></section>')


def page(model, sheets, illustrations, css, js, icons, animate=False):
    title = "Animated flows" if animate else model["title"]
    other = "architecture.html" if animate else "animated-flows.html"
    arrow_motion = '' if animate else '<button type="button" data-arrow-motion-toggle hidden>Pause arrow motion</button>'
    stage, board, sheet, view, summary = (
        (" data-flow-stage", " data-flow-board", " data-flow-sheet", " data-flow-view", " data-flow-summary")
        if animate else ("", "", "", "", "")
    )
    theme = '<button type="button" id="theme" class="theme" aria-label="Dark theme" aria-pressed="false">' + "".join(
        f'<svg viewBox="0 0 24 24" class="{key}" aria-hidden="true">{drawing}</svg>'
        for key,drawing in (("sun",SUN),("moon",MOON))) + "</button>"
    nav = "".join(f'<a href="#{key}">{esc(sheet["definition"]["title"])}</a>' for key,sheet in sheets.items())
    sections = "".join(
        f'<section class="sheet" id="{key}"{sheet}'+(" hidden" if animate and index else "")+f'><h2 class="sr-only">{esc(spec["definition"]["title"])}</h2>'
        f'<div class="drawing"{view} tabindex="0" aria-label="{esc(spec["definition"]["title"])} drawing">'
        f'{illustrations[key]}</div><p class="caption">{esc(spec["definition"]["caption"])}</p>'
        '<p class="scroll-hint" hidden>Scroll the drawing sideways to follow the full path.</p></section>'
        for index,(key,spec) in enumerate(sheets.items())
    )
    meta = {key: details(spec,model["status"]) for key,spec in sheets.items()}
    credits = (' · Microsoft Azure SVGs used for their named services under the '
               '<a href="https://learn.microsoft.com/en-us/azure/architecture/icons/">diagram-use terms</a>'
               if icons else "")
    return (
        f'<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<meta http-equiv="Content-Security-Policy" content="{POLICY}"><title>{esc(title)}</title><style>{css}</style></head>'
        f'<body data-view="{"flow" if animate else "architecture"}" data-arrow-motion-key="{model["id"]}"><main id="content"{stage}>'
        '<a class="skip" href="#first-picture">Skip to diagram</a><header><div>'
        f'<p class="eyebrow">{esc(model["status"])}</p><h1>{esc(title)}</h1>'
        + ('' if animate else f'<p class="intro">{esc(model["intro"])}</p>') + '</div>'
        f'<nav class="actions" aria-label="Diagram controls"><a class="button" data-theme-hop href="{other}">'
        f'{"← Architecture" if animate else "▶ Animated flows"}</a>{arrow_motion}{theme}</nav></header>'
        + (controls() if animate else f'<nav class="sheet-links" aria-label="Diagram sheets">{nav}</nav>')
        + f'<div id="first-picture"{board}>'+sections+"</div>" + ('' if animate else legend())
        + f'<footer{summary}>'
        + ('<span>Bright = reached. Dim = not reached.</span><span>Click an element for details.</span>'
           '<span>Teaching simulation; no live traffic.</span>' if animate else
           'Click a block, boundary, junction or line for details. Moving color shows direction, not live traffic. '
           'Use the header to pause it.')
        + credits + '</footer></main>'
        + '<noscript>The drawings are visible without scripts. Enable JavaScript for explanations, themes and playback.</noscript>'
        + f'<script id="diagram-data" type="application/json">{json_payload({"key":model["id"],"flows":model["flows"],"explain":meta})}</script>'
        + f'<script>{js}</script></body></html>'
    )


def build(sheets, model, model_sha, icons, dest):
    css = (ASSETS/"diagram.css").read_text(encoding="utf-8")
    motion_css = (ASSETS/"arrow-motion.css").read_text(encoding="utf-8")
    flow_css = (ASSETS/"flow-stage.css").read_text(encoding="utf-8")
    js = (ASSETS/"reader.js").read_text(encoding="utf-8") + "\n" + (ASSETS/"arrow-motion.js").read_text(encoding="utf-8")
    flow_js = (ASSETS/"flow-stage.js").read_text(encoding="utf-8")
    drawings = {key:diagram(sheet,icons,css) for key,sheet in sheets.items()}
    standalone = {key:diagram(sheet,icons,css,standalone=True) for key,sheet in sheets.items()}
    payload = {"architecture.html":page(model,sheets,drawings,css+motion_css,js,icons),
               "animated-flows.html":page(model,sheets,drawings,css+flow_css,js+"\n"+flow_js,icons,animate=True),
               "architecture.svg":next(iter(standalone.values())),
               **{f"sheets/{key}.svg":value for key,value in standalone.items()}}
    data = {name:(value+"\n").encode() for name,value in payload.items()}
    receipt={"rendererVersion":VERSION, "modelSha256":model_sha, "status":model["status"],
             "sheets":list(sheets), "flows":[f["id"] for f in model["flows"]],
             "icons":{key:{a:b for a,b in item.items() if a!="uri"} for key,item in icons.items()},
             "files":{name:sha(content) for name,content in data.items()},
             "review":"Generated/structural only. Browser, native print and human review are separate."}
    data["manifest.json"]=(json.dumps(receipt,indent=2,ensure_ascii=True)+"\n").encode()
    require(not dest.exists() and not dest.is_symlink(), f"Output edition already exists: {dest}")
    dest.mkdir()
    (dest/"sheets").mkdir()
    for name,value in data.items():
        with (dest/name).open("xb") as file:
            file.write(value)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--out", type=Path, help="New edition directory (its parent must exist).")
    parser.add_argument("--azure-icons", type=Path, help="Reviewed Microsoft Azure SVG V25 ZIP, read locally.")
    parser.add_argument("--check", action="store_true", help="Validate the model and labels without writing output.")
    args = parser.parse_args()
    if args.check == bool(args.out):
        parser.error("Choose either --check or --out.")
    try:
        model, sheets, model_sha = read_model(args.model)
        icons = official_icons(sheets,args.azure_icons)
        if args.check:
            for sheet in sheets.values():
                diagram(sheet,icons,"")
            print(f"Checked {len(sheets)} sheets, {len(model['flows'])} narrated flows and {len(icons)} official icon assets.")
        else:
            dest = args.out.absolute()
            receipt = build(sheets,model,model_sha,icons,dest)
            print(f"Rendered {len(receipt['sheets'])} sheets and {len(receipt['flows'])} flows to {dest}")
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as error:
        print(f"Diagram build stopped: {error}",file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    raise SystemExit(main())
