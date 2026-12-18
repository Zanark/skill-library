from pathlib import Path
import tempfile
import unittest

from test_animated_architecture_diagrams import build_example

try:
    from playwright.sync_api import Error as PlaywrightError, expect, sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipIf(sync_playwright is None, "Optional Playwright is not installed.")
class AnimatedDiagramBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        try:
            cls.browser = cls.playwright.chromium.launch(channel="msedge", headless=True)
        except PlaywrightError as error:
            cls.playwright.stop()
            raise unittest.SkipTest(f"Optional Edge browser is unavailable: {error}")
        cls.addClassCleanup(cls.playwright.stop)
        cls.addClassCleanup(cls.browser.close)
        storage = tempfile.TemporaryDirectory()
        cls.addClassCleanup(storage.cleanup)
        cls.output = Path(storage.name) / "example"
        build_example("reading-room", cls.output)

    def setUp(self):
        self.context = self.browser.new_context(viewport={"width": 1560, "height": 1000}, offline=True)
        self.addCleanup(self.context.close)
        self.context.add_init_script("""
            Object.defineProperty(window, 'localStorage', {
                get() { throw new DOMException('Storage blocked for the test', 'SecurityError'); }
            });
        """)
        self.page = self.context.new_page()
        self.errors = []
        self.external_requests = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.on("request", lambda request: self.external_requests.append(request.url)
                     if request.url.startswith(("http:", "https:")) else None)

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(self.external_requests, [])

    def load(self, page="architecture.html"):
        self.page.goto((self.output / page).as_uri())

    def test_each_semantic_element_opens_a_complete_inspector(self):
        self.load()
        dialog = self.page.get_by_role("dialog")
        triggers = self.page.locator(".diagram [role=button]").all()
        self.assertEqual(len(triggers), 30)
        for trigger in triggers:
            trigger.scroll_into_view_if_needed()
            trigger.focus()
            self.page.keyboard.press("Enter")
            expect(dialog).to_be_visible()
            expect(dialog.locator("dt", has_text="Evidence")).to_have_count(1)
            expect(self.page.get_by_role("button", name="Close details")).to_be_focused()
            self.page.keyboard.press("Escape")
            expect(dialog).to_be_hidden()
            expect(trigger).to_be_focused()

        node = self.page.locator('#overview [data-node="form"]')
        node.click()
        expect(dialog.get_by_text("Implementation gaps")).to_be_visible()
        node.click()
        expect(dialog).to_be_hidden()
        label = self.page.locator('#overview [data-ref="edge:submitted"] .wire-label')
        label.click()
        expect(dialog.get_by_text("Request form → Availability check")).to_be_visible()
        self.page.locator("h1").click()
        expect(dialog).to_be_hidden()

    def test_theme_round_trip_without_storage_and_mobile_inspection(self):
        self.load()
        for theme in ("night", "light"):
            self.page.locator("#theme").click()
            for _ in range(2):
                self.page.locator("a[data-theme-hop]").click()
                expect(self.page.locator("html")).to_have_attribute("data-theme", theme)
        self.page.set_viewport_size({"width": 390, "height": 760})
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        expect(self.page.locator("#overview .scroll-hint")).to_be_visible()
        self.page.locator('#overview [data-node="note"]').click()
        popup = self.page.get_by_role("dialog")
        expect(popup).to_be_visible()
        bounds = popup.bounding_box()
        self.assertGreaterEqual(min(bounds["x"], bounds["y"]), 0)
        self.assertLessEqual(bounds["x"] + bounds["width"], 390)
        self.assertLessEqual(bounds["y"] + bounds["height"], 760)
        self.page.get_by_role("button", name="Close details").click()
        expect(popup).to_be_hidden()

    def test_motion_joins_only_after_all_inputs_and_handles_missing_record(self):
        self.load("animated-flows.html")
        self.page.locator("#flow").select_option("records-merge")
        self.page.locator("#speed").select_option("1.7")
        self.page.evaluate("""
          window.moments = [];
          const sample = () => {
            const scene = document.querySelector('#evidence');
            const arrivals = [...scene.querySelectorAll('.packet')]
              .map(packet => packet.getAttribute('transform'));
            if (scene.querySelector('.junction.active') && arrivals.length === 3 &&
                arrivals.every(at => at?.startsWith('translate(432 406)')) &&
                !window.moments.includes('arrived')) window.moments.push('arrived');
            if (scene.querySelector('[data-edge=combined].active') &&
                !window.moments.includes('outbound')) window.moments.push('outbound');
            if (!window.moments.includes('outbound')) requestAnimationFrame(sample);
          };
          requestAnimationFrame(sample);
        """)
        self.page.locator("#play").click()
        moving = self.page.locator("#evidence .packet").first
        initial = moving.get_attribute("transform")
        self.page.wait_for_function(
            "initial => document.querySelector('#evidence .packet')?.getAttribute('transform') !== initial", arg=initial
        )
        self.page.locator("#play").click()
        parked = moving.get_attribute("transform")
        self.page.wait_for_timeout(145)
        self.assertEqual(moving.get_attribute("transform"), parked)
        self.page.locator("#play").click()
        expect(self.page.locator("#play")).to_have_text("Replay", timeout=10000)
        self.assertEqual(self.page.evaluate("window.moments"), ["arrived", "outbound"])
        self.page.locator("#restart").click()
        expect(self.page.locator("#step-number")).to_have_text("Step 1 / 3")

        self.page.emulate_media(reduced_motion="reduce")
        self.page.locator("#flow").select_option("stop-on-missing")
        expect(self.page.locator("#play")).to_be_disabled()
        self.page.get_by_role("button", name="Next step").click()
        expect(self.page.locator("#step-title")).to_have_text("Only two records arrive")
        expect(self.page.locator("#evidence .junction.ready")).to_have_count(0)
        expect(self.page.locator("#evidence .packet")).to_have_count(0)
        self.page.get_by_role("button", name="4. Stop for human review").click()
        expect(self.page.locator('#evidence [data-node="hold"].active')).to_have_count(1)
        expect(self.page.locator('#evidence [data-edge="known"]:is(.active,.passed)')).to_have_count(0)

    def test_arrow_highlight_moves_with_the_wire_and_keeps_dashed_gaps(self):
        self.load()
        upward = self.page.locator('#overview [data-edge="availability"] + .arrow-motion-sheen')
        expect(upward).to_have_attribute("d", "M796 481 L796 366")
        self.page.wait_for_function("""() => {
            const arrow = document.querySelector('#overview [data-edge=availability] + .arrow-motion-sheen');
            const offset = parseFloat(getComputedStyle(arrow).strokeDashoffset);
            return offset < -4 && offset > -15;
        }""")
        offset = upward.evaluate("arrow => parseFloat(getComputedStyle(arrow).strokeDashoffset)")
        self.page.wait_for_function("""before => {
            const arrow = document.querySelector('#overview [data-edge=availability] + .arrow-motion-sheen');
            return parseFloat(getComputedStyle(arrow).strokeDashoffset) < before - 2;
        }""", arg=offset)
        ink = self.page.locator('#evidence [data-edge="permission"] + .arrow-motion-sheen').evaluate("""layer => {
            const mask = document.getElementById(layer.getAttribute("mask").slice(5,-1));
            const source = layer.previousElementSibling;
            return [mask.firstElementChild.getAttribute("stroke-dasharray"), getComputedStyle(source).strokeDasharray];
        }""")
        self.assertNotEqual(ink[0], "none")
        self.assertEqual(*ink)
        before = upward.evaluate("arrow => getComputedStyle(arrow).stroke")
        self.page.locator("#theme").click()
        self.page.wait_for_function("""before =>
            getComputedStyle(document.querySelector('#overview [data-edge=availability] + .arrow-motion-sheen')).stroke !== before
        """, arg=before)
        self.page.emulate_media(media="print")
        expect(upward).to_be_hidden()

    def test_arrow_pause_survives_reload_and_walkthrough_without_storage(self):
        self.load()
        toggle = self.page.locator("[data-arrow-motion-toggle]")
        expect(toggle).to_have_text("Pause arrow motion")
        toggle.click()
        sheen = self.page.locator("#overview .arrow-motion-sheen").first
        parked = sheen.evaluate("arrow => getComputedStyle(arrow).strokeDashoffset")
        self.page.wait_for_timeout(145)
        self.assertEqual(sheen.evaluate("arrow => getComputedStyle(arrow).strokeDashoffset"), parked)
        self.page.reload()
        expect(toggle).to_have_text("Play arrow motion")
        self.page.locator("a[data-theme-hop]").click()
        expect(self.page.locator(".arrow-motion-sheen,[data-arrow-motion-toggle]")).to_have_count(0)
        expect(self.page.locator("#play")).to_have_text("Play")
        self.page.locator("a[data-theme-hop]").click()
        expect(toggle).to_have_text("Play arrow motion")
        toggle.press("Enter")
        expect(toggle).to_have_text("Pause arrow motion")
        self.page.emulate_media(reduced_motion="reduce")
        expect(toggle).to_have_text("Play arrow motion")
        expect(sheen).to_be_hidden()
        toggle.click()
        expect(toggle).to_have_text("Pause arrow motion")

    def test_selected_flow_fits_with_controls_and_narration_without_page_scroll(self):
        self.load("animated-flows.html")
        self.page.locator("#flow").evaluate(
            "select => select.add(new Option('A walkthrough with a longer descriptive title', 'long-title'))"
        )
        self.page.locator("#flow").select_option("records-merge")
        self.page.get_by_role("button", name="3. Move as one bundle").click()
        for width, height in ((1440, 900), (1280, 720), (390, 760)):
            with self.subTest(viewport=(width, height)):
                self.page.set_viewport_size({"width": width, "height": height})
                metrics = self.page.evaluate("""() => {
                    const svg = document.querySelector('#evidence svg');
                    const svgRect = svg.getBoundingClientRect();
                    const box = svg.viewBox.baseVal;
                    const matrix = svg.getScreenCTM();
                    const bottom = new DOMPoint(box.x + box.width, box.y + box.height).matrixTransform(matrix);
                    const controls = document.querySelector('[data-flow-controls]').getBoundingClientRect();
                    return {
                        pageHeight:document.documentElement.scrollHeight,
                        pageWidth:document.documentElement.scrollWidth,
                        picture:[svgRect.left,svgRect.top,bottom.x,bottom.y],
                        overlapsControls:svgRect.right>controls.left+1 && svgRect.top<controls.bottom-1
                    };
                }""")
                self.assertLessEqual(metrics["pageHeight"], height)
                self.assertLessEqual(metrics["pageWidth"], width)
                self.assertGreaterEqual(metrics["picture"][0], 0)
                self.assertFalse(metrics["overlapsControls"])
                self.assertLessEqual(metrics["picture"][2], width)
                self.assertLessEqual(metrics["picture"][3], height)
        zoom = self.page.get_by_role("button", name="Zoom diagram")
        zoom.click()
        view = self.page.locator("#evidence .drawing")
        self.assertTrue(view.evaluate("el => el.scrollWidth > el.clientWidth"))
        self.assertEqual(self.page.evaluate("window.scrollY"), 0)
        self.page.get_by_role("button", name="Fit diagram").click()
        self.assertFalse(view.evaluate("el => el.scrollWidth > el.clientWidth"))

    def test_walkthrough_reveals_destinations_on_arrival_and_preserves_history(self):
        self.load("animated-flows.html")
        scene = self.page.locator("#overview")
        member = scene.locator('[data-node="member"]')
        form = scene.locator('[data-node="form"]')
        note = scene.locator('[data-node="note"]')
        for shape in (member, form, note):
            expect(shape).to_have_css("opacity", "0.28")
        self.page.locator("#play").click()
        expect(member).to_have_class(r"node shape-actor reached")
        expect(form).to_have_css("opacity", "0.28")
        expect(form).to_have_css("opacity", "1")
        expect(note).to_have_css("opacity", "0.28")
        self.page.get_by_role("button", name="Next step").click()
        expect(member).to_have_css("opacity", "1")
        expect(scene.locator('[data-node="check"]')).to_have_css("opacity", "1")
        expect(note).to_have_css("opacity", "0.28")
        self.page.locator("#restart").click()
        expect(form).to_have_css("opacity", "0.28")
