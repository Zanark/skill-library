"""Validate a small, deliberately routed architecture model before rendering."""

from __future__ import annotations

import base64
import hashlib
import json
import re
import zipfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TONES = ("source", "runtime", "decision", "data", "external")
SHAPES = ("actor", "component", "artifact", "store", "decision", "deployment", "identity", "service")
KINDS = ("request", "data", "result", "permission", "optional")
ARROW = 16
APPROACH = 56
CLEARANCE = 38
HEAD_HALF = 11
ID = re.compile(r"[a-z][a-z0-9-]{0,47}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def record(obj, fields, optional=()):
    require(isinstance(obj, dict), "Expected an object.")
    require(set(fields) <= obj.keys(), f"Missing fields: {sorted(set(fields) - obj.keys())}.")
    require(obj.keys() <= set(fields) | set(optional), f"Unknown fields: {sorted(obj.keys() - set(fields) - set(optional))}.")


def text(value, where, cap=280, *, multiline=False):
    require(isinstance(value, str) and 0 < len(value) <= cap and value.strip() == value,
            f"{where}: require 1–{cap} characters with no exterior whitespace.")
    require(all(ord(ch) >= 32 or (multiline and ch == "\n") for ch in value),
            f"{where}: control characters are not allowed.")
    require(not multiline or all(value.splitlines()), f"{where}: empty line.")


def texts(obj, where, fields):
    for key, cap in fields.items():
        if key in obj:
            text(obj[key], f"{where}.{key}", cap, multiline=key in {"title", "subtitle"})


def extra_details(obj, where):
    extra = obj.get("details", {})
    require(isinstance(extra, dict) and len(extra) <= 24, f"{where}: details must be an object with at most 24 sections.")
    for heading, value in extra.items():
        text(heading, f"{where}.details heading", 72)
        if isinstance(value, list):
            require(1 <= len(value) <= 64, f"{where}.{heading}: require 1-64 detail items.")
            for item in value:
                text(item, f"{where}.{heading}", 700)
        else:
            text(value, f"{where}.{heading}", 1800)


def lookup(rows, where, minimum, maximum):
    require(isinstance(rows, list) and minimum <= len(rows) <= maximum,
            f"{where}: require {minimum}–{maximum} entries.")
    result = {}
    for row in rows:
        key = row.get("id") if isinstance(row, dict) else None
        require(isinstance(key, str) and ID.fullmatch(key) and key not in result,
                f"{where}: invalid or duplicate ID {key!r}.")
        result[key] = row
    return result


def vector(value, n, where):
    require(isinstance(value, list) and len(value) == n and all(type(x) is int for x in value),
            f"{where}: require {n} integer coordinates.")
    return tuple(value)


@dataclass(frozen=True)
class Box:
    x: int
    y: int
    w: int
    h: int

    @property
    def r(self):
        return self.x + self.w

    @property
    def b(self):
        return self.y + self.h

    @property
    def cx(self):
        return self.x + self.w / 2

    @property
    def cy(self):
        return self.y + self.h / 2

    def contains(self, point):
        x, y = point
        return self.x <= x <= self.r and self.y <= y <= self.b

    def inside(self, outer, inset, top=None):
        return (outer.x + inset <= self.x and outer.y + (top if top is not None else inset) <= self.y
                and self.r <= outer.r - inset and self.b <= outer.b - inset)

    def overlaps(self, other):
        return self.x < other.r and self.r > other.x and self.y < other.b and self.b > other.y

    def ports(self):
        return {(self.cx, self.y): (0, -1), (self.cx, self.b): (0, 1),
                (self.x, self.cy): (-1, 0), (self.r, self.cy): (1, 0)}


def length(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def face(a, b):
    sign = lambda d: (d > 0) - (d < 0)
    return sign(b[0] - a[0]), sign(b[1] - a[1])


def hits(a, b, rect):
    if a[0] == b[0]:
        return rect.x < a[0] < rect.r and min(a[1], b[1]) < rect.b and max(a[1], b[1]) > rect.y
    return rect.y < a[1] < rect.b and min(a[0], b[0]) < rect.r and max(a[0], b[0]) > rect.x


def intersection(a, b, c, d):
    if (a[0] == b[0]) == (c[0] == d[0]):
        v = 1 if a[0] == b[0] else 0
        if a[1-v] != c[1-v]:
            return None
        lo = max(min(a[v], b[v]), min(c[v], d[v]))
        hi = min(max(a[v], b[v]), max(c[v], d[v]))
        if hi > lo:
            return "overlap"
        return None if hi < lo else (a[0], lo) if v else (lo, a[1])
    if a[0] != b[0]:
        a, b, c, d = c, d, a, b
    x, y = a[0], c[1]
    return (x, y) if min(c[0], d[0]) <= x <= max(c[0], d[0]) and min(a[1], b[1]) <= y <= max(a[1], b[1]) else None


def simplify(points):
    result = []
    for point in points:
        if len(result) > 1 and face(result[-2], result[-1]) == face(result[-1], point):
            result[-1] = point
        else:
            result.append(point)
    return result


def head_zone(start, end):
    dx, dy = face(start, end)
    x, y = end
    if dx:
        return Box(min(x, x-dx*CLEARANCE), y-HEAD_HALF, CLEARANCE, 2*HEAD_HALF)
    return Box(x-HEAD_HALF, min(y, y-dy*CLEARANCE), 2*HEAD_HALF, CLEARANCE)


def validate_sheet(sheet):
    sid = sheet["id"]
    record(sheet, ("id", "title", "caption", "canvas", "panels", "nodes", "edges"), ("junctions",))
    texts(sheet, sid, {"title": 84, "caption": 250})
    width, height = vector(sheet["canvas"], 2, f"{sid}.canvas")
    require(760 <= width <= 2400 and 420 <= height <= 1800, f"{sid}: canvas outside supported limits.")
    canvas = Box(0, 0, width, height)
    panels = lookup(sheet["panels"], f"{sid} panels", 1, 10)
    boundaries = {}
    for key, panel in panels.items():
        record(panel, ("id", "box", "title", "purpose", "tone", "boundary", "evidence"), ("subtitle", "details"))
        texts(panel, key, {"title": 42, "subtitle": 58, "purpose": 300, "boundary": 800, "evidence": 350})
        extra_details(panel, key)
        require(panel["tone"] in TONES, f"{key}: unknown panel tone.")
        boundary = Box(*vector(panel["box"], 4, key))
        require(boundary.w >= 210 and boundary.h >= 190 and boundary.inside(canvas, 24, 94),
                f"{key}: panel too small or outside the drawing margins.")
        require(not any(boundary.overlaps(b) for b in boundaries.values()), f"{key}: panels overlap.")
        boundaries[key] = boundary

    nodes = lookup(sheet["nodes"], f"{sid} nodes", 2, 45)
    boxes = {}
    for key, node in nodes.items():
        record(node, ("id", "box", "panel", "shape", "title", "purpose", "uses", "features", "failure", "evidence",
                      "owner", "state", "limits"), ("subtitle", "icon", "product", "status", "details"))
        texts(node, key, {"title": 50, "subtitle": 62, "purpose": 300, "uses": 800, "product": 60, "status": 55,
                          "failure": 800, "evidence": 350, "owner": 350, "state": 800, "limits": 800})
        extra_details(node, key)
        features = node["features"]
        require(isinstance(features, list) and 1 <= len(features) <= 64,
                f"{key}: list the component's supported features, not just its name.")
        for feature in features:
            text(feature, f"{key}.features", 700)
        require(node["shape"] in SHAPES and node["panel"] in panels, f"{key}: unknown shape or panel.")
        require(("icon" in node) == ("product" in node) and ("icon" not in node or node["shape"] == "service"),
                f"{key}: an official icon needs a named service product.")
        box = Box(*vector(node["box"], 4, key))
        require(box.w >= 146 and box.h >= 66 and box.inside(boundaries[node["panel"]], 22, 89),
                f"{key}: allow 22 units of padding and 89 below the panel header; use a larger box.")
        require(not any(box.overlaps(b) for b in boxes.values()), f"{key}: nodes overlap.")
        boxes[key] = box
    require(set(boundaries) == {n["panel"] for n in nodes.values()}, f"{sid}: an empty panel is not a boundary description.")

    joins = lookup(sheet.get("junctions", []), f"{sid} junctions", 0, 12)
    require(not (nodes.keys() & joins.keys()), f"{sid}: use separate node and junction IDs.")
    join_points = {}
    for key, join in joins.items():
        record(join, ("id", "at", "title", "purpose", "uses", "ready", "failure", "evidence"), ("details",))
        texts(join, key, {"title": 40, "purpose": 300, "uses": 600, "ready": 800, "failure": 800, "evidence": 350})
        extra_details(join, key)
        point = vector(join["at"], 2, key)
        require(canvas.contains(point) and not any(b.contains(point) for b in boxes.values())
                and point not in join_points.values(), f"{key}: junction must be in free space.")
        join_points[key] = point

    edges = lookup(sheet["edges"], f"{sid} edges", 1, 100)
    paths = {}
    touched = set()
    for key, edge in edges.items():
        record(edge, ("id", "from", "to", "kind", "points", "label", "meaning", "contract", "failure", "evidence"),
               ("tag", "details"))
        texts(edge, key, {"label": 46, "meaning": 300, "contract": 800, "failure": 800, "evidence": 350})
        extra_details(edge, key)
        source, target = edge["from"], edge["to"]
        require(source != target and source in nodes.keys() | joins.keys() and target in nodes.keys() | joins.keys(),
                f"{key}: require distinct known endpoints.")
        require(edge["kind"] in KINDS, f"{key}: unknown wire type.")
        require(isinstance(edge["points"], list) and 2 <= len(edge["points"]) <= 12, f"{key}: require 2–12 points.")
        points = [vector(point, 2, key) for point in edge["points"]]
        require(all(canvas.contains(point) and 12 <= point[0] <= width-12 and 85 <= point[1] <= height-12
                    for point in points), f"{key}: path enters the header or canvas margin.")
        require(all(a != b and (a[0] == b[0] or a[1] == b[1]) for a, b in zip(points, points[1:])),
                f"{key}: paths must be orthogonal, without duplicated points.")
        points = simplify(points)
        for endpoint, point, next_point in ((source, points[0], points[1]), (target, points[-1], points[-2])):
            if endpoint in joins:
                require(point == join_points[endpoint], f"{key}: endpoint misses junction {endpoint}.")
            else:
                require(boxes[endpoint].ports().get(point) == face(point, next_point),
                        f"{key}: use a cardinal mid-port and point toward/from the outside of {endpoint}.")
        if target in nodes:
            require(length(*points[-2:]) >= APPROACH, f"{key}: leave at least {APPROACH} units straight before the arrowhead.")
        segments = list(zip(points, points[1:]))
        for index, (a, b) in enumerate(segments):
            for later, (c, d) in enumerate(segments[index+1:], index+1):
                crossing = intersection(a, b, c, d)
                require(crossing is None or (later == index+1 and crossing == b),
                        f"{key}: a route doubles back or crosses itself.")
            exclude = ({source} if index == 0 else set()) | ({target} if index == len(points)-2 else set())
            require(not any(key not in exclude and hits(a, b, box) for key, box in boxes.items()),
                    f"{key}: a route goes through a block.")
        if "tag" in edge:
            x, y = vector(edge["tag"], 2, key)
            require(canvas.contains((x, y)) and not any(b.contains((x, y)) for b in boxes.values()),
                    f"{key}: visible label anchor belongs in open space.")
        touched.update((source, target))
        paths[key] = points
    require(touched == nodes.keys() | joins.keys(), f"{sid}: a block or junction has no route.")

    incoming, outgoing = defaultdict(set), defaultdict(set)
    for key, edge in edges.items():
        incoming[edge["to"]].add(key)
        outgoing[edge["from"]].add(key)
    for join in joins:
        require(len(incoming[join]) >= 2 and len(outgoing[join]) == 1,
                f"{join}: a marked merge needs at least two inputs and one output.")
        require(len({edges[key]["kind"] for key in incoming[join] | outgoing[join]}) == 1,
                f"{join}: incompatible wire kinds must not share a merge.")
    gaps = check_crossings(edges, paths, join_points)
    return {"definition": sheet, "nodes": nodes, "edges": edges, "joins": joins, "paths": paths,
            "gaps": gaps, "incoming": incoming}


def check_crossings(edges, paths, join_points):
    ranks = {"optional": 0, "permission": 1, "request": 2, "result": 3, "data": 4}
    gaps = defaultdict(set)
    entries = list(edges.items())
    for i, (a_id, a) in enumerate(entries):
        a_path = paths[a_id]
        for b_id, b in entries[i+1:]:
            b_path = paths[b_id]
            for edge, path_, other in ((a, a_path, b_path), (b, b_path, a_path)):
                if edge["to"] not in join_points:
                    zone = head_zone(*path_[-2:])
                    require(not any(hits(x, y, zone) for x, y in zip(other, other[1:])),
                            f"{a_id} and {b_id}: another route crowds an arrowhead. Separate the ports or enter from another side.")
            joins = {join_points[key] for key in {a["from"],a["to"]} & {b["from"],b["to"]} if key in join_points}
            for v, w in zip(a_path, a_path[1:]):
                for x, y in zip(b_path, b_path[1:]):
                    point = intersection(v, w, x, y)
                    if point is None or point in joins:
                        continue
                    require(point != "overlap", f"{a_id} and {b_id}: shared line without an explicit junction.")
                    require(min(length(point, p) for p in (v, w, x, y)) >= 11,
                            f"{a_id} and {b_id}: crossing is too close to a port or bend.")
                    under = min((a_id, b_id), key=lambda key: (ranks[edges[key]["kind"]], key))
                    gaps[under].add(point)
    return {key: sorted(locations) for key, locations in gaps.items()}


def validate(data):
    record(data, ("version", "id", "title", "intro", "status", "sheets", "flows"))
    require(type(data["version"]) is int and data["version"] == 1, "Unsupported model version.")
    require(isinstance(data["id"], str) and ID.fullmatch(data["id"]), "Invalid model ID.")
    texts(data, "model", {"title": 88, "intro": 235, "status": 55})
    sheets = {key: validate_sheet(sheet) for key, sheet in lookup(data["sheets"], "sheets", 1, 10).items()}
    for key, flow in lookup(data["flows"], "flows", 1, 12).items():
        record(flow, ("id", "sheet", "title", "intro", "steps"))
        texts(flow, key, {"title": 58, "intro": 175})
        require(flow["sheet"] in sheets, f"{key}: unknown sheet.")
        sheet = sheets[flow["sheet"]]
        seen = set()
        require(isinstance(flow["steps"], list) and 1 <= len(flow["steps"]) <= 12, f"{key}: require 1–12 steps.")
        for step in flow["steps"]:
            record(step, ("title", "explain", "waves"), ("focus",))
            texts(step, key, {"title": 70, "explain": 245})
            focus = step.get("focus", [])
            require(isinstance(focus, list) and all(isinstance(n, str) and n in sheet["nodes"] for n in focus),
                    f"{key}: step focus identifies unknown blocks.")
            require(isinstance(step["waves"], list) and len(step["waves"]) <= 6 and (step["waves"] or focus),
                    f"{key}: require one to six waves or a focus-only stop.")
            for wave in step["waves"]:
                require(isinstance(wave, list) and 1 <= len(wave) <= 5, f"{key}: require one to five paths per wave.")
                accepted = set()
                for path_id in wave:
                    require(isinstance(path_id, str) and path_id in sheet["edges"] and path_id not in seen | accepted,
                            f"{key}: unknown or repeated path {path_id!r}.")
                    start = sheet["edges"][path_id]["from"]
                    if start in sheet["joins"]:
                        require(sheet["incoming"][start] <= seen, f"{key}: {start} cannot release output before every input arrives.")
                    accepted.add(path_id)
                seen.update(accepted)
    return sheets


def read_model(path):
    require(path.is_file() and path.stat().st_size <= 1_000_000, "Supply one reviewed JSON model (maximum one MB).")
    raw = path.read_bytes()
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key: {key}")
            result[key] = value
        return result
    data = json.loads(raw, object_pairs_hook=unique)
    return data, validate(data), hashlib.sha256(raw).hexdigest()


def official_icons(sheets, archive):
    requested = [(node["id"], node["icon"], node["product"]) for sheet in sheets.values()
                 for node in sheet["nodes"].values() if "icon" in node]
    if not requested:
        return {}
    registry = json.loads((ROOT / "assets" / "azure-v25.json").read_text(encoding="utf-8"))
    for node, key, product in requested:
        require(isinstance(key, str) and key in registry["icons"], f"{node}: no registered icon; use a truthful neutral component.")
        require(product == registry["icons"][key]["product"], f"{node}: icon and product must agree.")
    require(archive is not None, "A named service uses an official icon; supply the reviewed local Azure V25 ZIP.")
    payload = {}
    with zipfile.ZipFile(archive) as source:
        for key in sorted({key for _,key,_ in requested}):
            icon = registry["icons"][key]
            member = source.getinfo(icon["member"])
            require(member.file_size <= 200_000, f"{key}: pinned SVG member is too large.")
            raw = source.read(member)
            require(hashlib.sha256(raw).hexdigest() == icon["sha256"], f"{key}: icon does not match the reviewed V25 bytes.")
            payload[key] = {**icon, "uri": "data:image/svg+xml;base64," + base64.b64encode(raw).decode("ascii")}
    return payload
