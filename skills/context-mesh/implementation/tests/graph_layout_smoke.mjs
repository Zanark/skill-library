import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright-core";

const supplied = path.resolve(process.argv[2] || "");
assert.ok(fs.existsSync(supplied), "Pass the generated candidate or live dashboard path");
const edge = [process.env.EDGE_PATH,
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe"
].find(file => file && fs.existsSync(file));
assert.ok(edge, "Microsoft Edge is required");
const browser = await chromium.launch({ executablePath: edge, headless: true });
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  await page.route(/^https?:/, route => route.abort());
  await page.goto(pathToFileURL(supplied).href);
  await page.click('[data-view="graph-view"]');
  await page.waitForFunction(() => window.CONTEXT_MESH_GRAPH?.graphData().nodes.length);
  assert.equal(await page.locator("#link-thickness").inputValue(), "0.5");
  assert.equal(await page.locator("#link-thickness-value").textContent(), "0.50x");

  const fixtures = await page.evaluate(() => {
    graph.pauseAnimation();
    const node = (id, x, y, fixed = false) => ({
      id, x, y, vx: 0, vy: 0, ...(fixed ? { fx: x, fy: y } : {})
    });
    const integrate = nodes => nodes.forEach(item => {
      if (item.fx == null) item.x += (item.vx *= 0.6);
      if (item.fy == null) item.y += (item.vy *= 0.6);
    });
    const nodes = [node("a", -200, 0, true), node("b", 200, 0, true),
      node("c", -120, 1), node("d", 120, 1)];
    const links = [{ source: "a", target: "b" }, { source: "c", target: "d" }];
    const force = forceEdgeClearance(links);
    force.initialize(nodes);
    for (let tick = 0; tick < 160; tick += 1) {
      force(0.5);
      integrate(nodes);
    }
    const parallelGap = Math.min(nodes[2].y, nodes[3].y);
    const pinsUnchanged = nodes.slice(0, 2).every(item => item.y === 0 && item.vx === 0 && item.vy === 0);

    const spokes = [node("center", 0, 0, true),
      ...Array.from({ length: 8 }, (_, i) => node(`spoke-${i}`, 200 + i * 8, 0))];
    const star = forceEdgeClearance(spokes.slice(1).map(item => ({ source: "center", target: item.id })));
    star.initialize(spokes);
    for (let tick = 0; tick < 400; tick += 1) {
      star(0.7);
      integrate(spokes);
    }
    const angles = spokes.slice(1).map(item => Math.atan2(item.y, item.x)).sort((a, b) => a - b);
    const minimumAngle = Math.min(...angles.map((angle, i) =>
      (i === angles.length - 1 ? angles[0] + 2 * Math.PI : angles[i + 1]) - angle));

    const coincident = [node("left", -100, 0, true), node("right", 100, 0, true),
      node("on-line-1", 0, 0), node("on-line-2", 0, 0)];
    const singular = forceEdgeClearance([
      { source: "left", target: "right" }, { source: "right", target: "left" },
      { source: "on-line-1", target: "on-line-2" }, { source: "left", target: "left" }
    ]);
    singular.initialize(coincident);
    singular(1);
    const coincidentMoved = coincident.slice(2).every(item => Math.abs(item.vy) > 0);
    const finite = [...nodes, ...spokes, ...coincident].every(item =>
      [item.x, item.y, item.vx, item.vy].every(Number.isFinite));
    const duplicate = forceEdgeClearance([{ source: "left", target: "right" }]);
    const expected = coincident.map(item => ({ ...item, vx: 0, vy: 0 }));
    duplicate.initialize(expected);
    duplicate(1);
    const deduplicated = expected.every((item, i) => item.vy === coincident[i].vy);
    const filtered = [node("left", 0, 0), node("on-line-1", 20, 0)];
    singular.initialize(filtered);
    singular(1);
    const axisPinned = [node("start", -100, 0), node("end", 100, 0),
      { ...node("axis-pinned", 0, 1), fy: 1 }];
    const axisForce = forceEdgeClearance([{ source: "start", target: "end" }]);
    axisForce.initialize(axisPinned);
    axisForce(1);
    return { parallelGap, minimumAngle, pinsUnchanged, coincidentMoved, finite, deduplicated,
      fixedAxisRespected: axisPinned[2].vy === 0 && axisPinned.slice(0, 2).some(item => item.vy !== 0),
      filteredStable: filtered.every(item => item.vx === 0 && item.vy === 0),
      forceInstalled: typeof graph.d3Force("edge-clearance") === "function" };
  });
  assert.ok(fixtures.parallelGap > 24, `Parallel lines remained bundled: ${fixtures.parallelGap}`);
  assert.ok(fixtures.minimumAngle > 0.08, `Hub spokes remained bundled: ${fixtures.minimumAngle}`);
  for (const key of ["pinsUnchanged", "coincidentMoved", "finite", "deduplicated", "fixedAxisRespected", "filteredStable", "forceInstalled"]) {
    assert.equal(fixtures[key], true, key);
  }

  const layout = await page.evaluate(() => {
    const original = JSON.stringify(INDEX.graph);
    const settle = separated => {
      const data = buildGraphData();
      data.nodes.forEach(node => {
        for (const key of ["x", "y", "vx", "vy", "fx", "fy"]) delete node[key];
      });
      const simulation = d3.forceSimulation(data.nodes).stop()
        .force("charge", d3.forceManyBody().strength(-Math.pow(physics.repel, 3)).distanceMin(30).theta(0.9))
        .force("link", d3.forceLink(data.links).id(node => node.id).distance(physics.distance)
          .strength(link => forceCurve(physics.link) /
            Math.min(degreeById.get(nodeId(link.source)) || 1, degreeById.get(nodeId(link.target)) || 1)))
        .force("x", d3.forceX(node => node.familyX || 0).strength(forceCurve(physics.center)))
        .force("y", d3.forceY(node => node.familyY || 0).strength(forceCurve(physics.center)))
        .force("collide", d3.forceCollide(node => Math.max(physics.collision, nodeRadius(node) + 8)).strength(0.5))
        .alphaDecay(physics.cooling).velocityDecay(physics.friction);
      if (separated) simulation.force("edge-clearance", forceEdgeClearance(data.links));
      const start = performance.now();
      simulation.tick(300);
      const elapsedMs = performance.now() - start;
      const width = Math.max(...data.nodes.map(node => node.x)) - Math.min(...data.nodes.map(node => node.x));
      const height = Math.max(...data.nodes.map(node => node.y)) - Math.min(...data.nodes.map(node => node.y));
      const core = data.nodes.filter(node => node.familyConnected);
      const coreWidth = Math.max(...core.map(node => node.x)) - Math.min(...core.map(node => node.x));
      const coreHeight = Math.max(...core.map(node => node.y)) - Math.min(...core.map(node => node.y));
      let bundledSpokes = 0;
      const bundles = [];
      for (const center of data.nodes) {
        const rays = data.links.flatMap(link => {
          if (link.source === center) return [link.target];
          if (link.target === center) return [link.source];
          return [];
        }).map(node => Math.atan2(node.y - center.y, node.x - center.x)).sort((a, b) => a - b);
        if (rays.length < 2) continue;
        for (let i = 0; i < rays.length; i += 1) {
          const gap = (i === rays.length - 1 ? rays[0] + 2 * Math.PI : rays[i + 1]) - rays[i];
          if (gap < Math.PI / 36) {
            bundledSpokes += 1;
            bundles.push({ center: center.label, gap });
          }
        }
      }
      return { elapsedMs, bundledSpokes, bundles, aspectRatio: Math.max(width, height) / Math.max(1, Math.min(width, height)),
        coreAspectRatio: Math.max(coreWidth, coreHeight) / Math.max(1, Math.min(coreWidth, coreHeight)),
        finite: data.nodes.every(node => [node.x, node.y].every(Number.isFinite)),
        nodes: data.nodes.length, links: data.links.length };
    };
    const baseline = settle(false);
    const separated = settle(true);
    return { baseline, separated, sourceUnchanged: original === JSON.stringify(INDEX.graph) };
  });
  assert.equal(layout.sourceUnchanged, true);
  assert.equal(layout.separated.finite, true);
  assert.equal(layout.separated.nodes, layout.baseline.nodes);
  assert.equal(layout.separated.links, layout.baseline.links);

  await page.selectOption("#detail-level", "full");
  const detailed = await page.evaluate(() => {
    graph.pauseAnimation();
    const data = graph.graphData();
    const force = graph.d3Force("edge-clearance");
    const start = performance.now();
    for (let tick = 0; tick < 30; tick += 1) force(0.1);
    return { nodes: data.nodes.length, links: data.links.length, elapsedMs: performance.now() - start,
      finite: data.nodes.every(node => [node.x, node.y, node.vx, node.vy].every(Number.isFinite)) };
  });
  assert.equal(detailed.finite, true);
  await page.selectOption("#detail-level", "core");

  await page.locator("#link-thickness").evaluate(input => {
    input.value = "0.75";
    input.dispatchEvent(new Event("input"));
  });
  assert.equal(await page.locator("#link-thickness-value").textContent(), "0.75x");
  await page.locator("#link-thickness").evaluate(input => {
    input.value = "0.5";
    input.dispatchEvent(new Event("input"));
  });
  await page.click("#reheat-graph");
  await page.waitForTimeout(3000);
  if (process.env.CONTEXT_MESH_SCREENSHOT) {
    await page.click("#fit-graph");
    await page.waitForTimeout(800);
    await page.locator("#graph-stage").screenshot({ path: process.env.CONTEXT_MESH_SCREENSHOT });
  }
  assert.deepEqual(errors, []);
  assert.ok(layout.separated.bundledSpokes <= layout.baseline.bundledSpokes,
    `More bundled spokes in the current graph: ${JSON.stringify(layout)}`);
  console.log(JSON.stringify({ fixtures, layout, detailed }));
} finally {
  await browser.close();
}
