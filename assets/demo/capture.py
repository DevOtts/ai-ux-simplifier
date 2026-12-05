#!/usr/bin/env python3
"""Records the README GIFs from the real pages. Needs: pip install playwright, playwright install chromium, ffmpeg.

Usage: python3 assets/demo/capture.py [hero|two-clicks|one-question|way-out ...]   (no argument = all)
Output: assets/ai-ux-simplifier-<name>.gif
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/example.html"
HERO = ROOT / "assets/demo/hero.html"
OUT = ROOT / "assets"

CURSOR = """
(() => {
  const c = document.createElement('div');
  c.style.cssText = 'position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.9);border:2px solid #171a26;box-shadow:0 2px 8px rgba(0,0,0,.5);pointer-events:none;transform:translate(-50%,-50%);transition:width .12s,height .12s;left:-50px;top:-50px';
  document.body.appendChild(c);
  addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
  addEventListener('mousedown', () => { c.style.width = '14px'; c.style.height = '14px'; }, true);
  addEventListener('mouseup', () => { c.style.width = '22px'; c.style.height = '22px'; }, true);
})();
"""


def click(page, selector, pause=700):
    box = page.locator(selector).first.bounding_box()
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    page.mouse.move(x, y, steps=28)
    page.wait_for_timeout(350)
    page.mouse.down()
    page.wait_for_timeout(110)
    page.mouse.up()
    page.wait_for_timeout(pause)


def hero(page):
    page.goto(HERO.as_uri() + "?manual")
    page.wait_for_timeout(300)
    start = page.evaluate("performance.now()")
    page.evaluate("window.__start()")
    page.wait_for_timeout(12000)
    return start / 1000, 12.0


def demo(steps):
    def run(page):
        page.goto(EXAMPLE.as_uri())
        page.evaluate(CURSOR)
        page.mouse.move(480, 420)
        page.wait_for_timeout(400)
        start = page.evaluate("performance.now()")
        steps(page)
        end = page.evaluate("performance.now()")
        return start / 1000, (end - start) / 1000
    return run


def two_clicks(page):
    page.wait_for_timeout(900)
    click(page, '[data-door="replace"]', pause=2600)
    page.wait_for_timeout(900)
    click(page, "#cta", pause=2600)


def one_question(page):
    page.wait_for_timeout(700)
    click(page, '[data-door="new"]', pause=1300)
    click(page, ".choice", pause=2600)
    click(page, '[data-toggle="adv"]', pause=1100)
    click(page, "#detailToggle", pause=1600)
    click(page, "#cta", pause=2400)


def way_out(page):
    page.wait_for_timeout(500)
    click(page, "#errToggle", pause=500)
    click(page, '[data-door="duplicate"]', pause=2600)
    page.wait_for_timeout(1300)
    click(page, "#noart", pause=1300)
    click(page, "#cta", pause=2400)


SHOTS = {
    "hero": (hero, 1200, 630, 1000, 12),
    "two-clicks": (demo(two_clicks), 1000, 640, 820, 10),
    "one-question": (demo(one_question), 1000, 640, 820, 10),
    "way-out": (demo(way_out), 1000, 640, 820, 10),
}


def record(name):
    fn, w, h, out_w, fps = SHOTS[name]
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="auxs-"))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme="dark",
                                  record_video_dir=str(tmp), record_video_size={"width": w, "height": h})
        page = ctx.new_page()
        start, length = fn(page)
        ctx.close()
        browser.close()
    video = next(tmp.glob("*.webm"))
    gif = OUT / ("ai-ux-simplifier-%s.gif" % name)
    vf = "fps=%d,scale=%d:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" % (fps, out_w)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.2f" % start, "-t", "%.2f" % length,
                    "-i", str(video), "-vf", vf, "-loop", "0", str(gif)], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print("%s  %.1fs  %d KB" % (gif.name, length, gif.stat().st_size // 1024))


if __name__ == "__main__":
    for n in (sys.argv[1:] or list(SHOTS)):
        record(n)
