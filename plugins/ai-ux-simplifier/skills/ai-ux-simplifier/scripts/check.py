#!/usr/bin/env python3
"""ai-ux-simplifier gate: reads a mockup built from assets/template.html and fails when a rule is broken.

Usage: python3 check.py <mockup.html> [--max-words 25] [--max-goal 3]
Exit 0 = every rule holds. Exit 1 = at least one rule broken (each printed as FAIL).
Exit 2 = the file could not be read.

It checks the declared structure (the data-* contract in the template header). It cannot see
whether the copy is in the user's language or whether a "verified" claim is true: those stay
with the author and are listed as MANUAL at the end.
"""
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
PLACEHOLDERS = ["CASE", "PROMISE", "WHAT IT HAD", "WHAT IT BECAME", "WHERE IT LANDED HERE", "real quote",
                "TASK NAME", "REAL_AD", "REAL_ID", "tool_name"]


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children, self.text = [], []

    def has(self, name):
        return name in self.attrs

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def walk(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.walk()

    def find(self, pred):
        return [n for n in self.walk() if pred(n)]

    def all_text(self, skip=lambda n: False):
        out = []
        for c in self.children:
            if isinstance(c, Node):
                if c.tag in ("script", "style") or skip(c):
                    continue
                out.append(c.all_text(skip))
            else:
                out.append(c)
        return " ".join(out)


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def words(s):
    return re.findall(r"[^\W_]+(?:[-'’][^\W_]+)*", s, re.UNICODE)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    max_words, max_goal = 25, 3
    if "--max-words" in argv:
        max_words = int(argv[argv.index("--max-words") + 1])
    if "--max-goal" in argv:
        max_goal = int(argv[argv.index("--max-goal") + 1])
    try:
        src = open(argv[1], encoding="utf-8").read()
    except OSError as e:
        print("cannot read:", e)
        return 2
    t = Tree()
    t.feed(src)
    root = t.root
    fails, passes = [], []

    def rule(ok, name, why=""):
        (passes if ok else fails).append(name + ("" if ok or not why else " — " + why))

    screens = root.find(lambda n: "screen" in n.classes() and n.has("data-screen"))
    happy = [s for s in screens if s.attrs.get("data-path") == "happy"]
    names = {s.attrs["data-screen"] for s in screens}

    # 1. one happy screen
    rule(len(happy) == 1, "one screen on the happy path", "found %d screens with data-path=\"happy\"" % len(happy))
    bad_path = [s.attrs["data-screen"] for s in screens if s.attrs.get("data-path") not in ("happy", "side", "auto")]
    rule(not bad_path, "every screen declares data-path", "missing or unknown on: " + ", ".join(bad_path))

    # 2. doors and click goals
    doors = root.find(lambda n: n.has("data-door"))
    rule(len(doors) >= 1, "at least one entry point (data-door)")
    for d in doors:
        g = d.attrs.get("data-goal", "")
        label = d.attrs.get("data-door") or "?"
        ok = g.isdigit() and 1 <= int(g) <= max_goal
        rule(ok, "entry '%s' has a click goal of at most %d" % (label, max_goal), "data-goal=%r" % g)
        first = d.attrs.get("data-first")
        if first:
            rule(first in names, "entry '%s' opens an existing screen" % label, "data-first=%r" % first)
        rule(d.has("data-count"), "entry '%s' counts as a click" % label, "add data-count")
    rule(bool(root.find(lambda n: n.attrs.get("id") == "clicks")) and bool(root.find(lambda n: n.attrs.get("id") == "goal")),
         "click counter with goal at the top (#clicks, #goal)")

    # 3. per screen: one primary button, never read-only, navigation resolves
    for s in screens:
        nm = s.attrs["data-screen"]
        ctas = s.find(lambda n: "cta" in n.classes())
        buttons = s.find(lambda n: n.tag == "button")
        if s.attrs.get("data-path") == "happy":
            rule(len(ctas) == 1, "happy screen has exactly one primary button (.cta)", "found %d" % len(ctas))
            if ctas:
                rule(ctas[0].has("data-count"), "the primary button counts as a click", "add data-count to .cta")
        else:
            rule(len(ctas) <= 1, "screen '%s' has at most one primary button" % nm, "found %d" % len(ctas))
        if not s.has("data-next"):
            rule(len(buttons) >= 1, "screen '%s' is not read-only" % nm, "no button: a screen with nothing to do")
        for n in s.find(lambda n: n.has("data-go")):
            rule(n.attrs["data-go"] in names, "data-go on '%s' resolves" % nm, "unknown screen %r" % n.attrs["data-go"])
        if s.has("data-next"):
            rule(s.attrs["data-next"] in names, "data-next on '%s' resolves" % nm, "unknown screen %r" % s.attrs["data-next"])

    # 4. happy screen content
    for s in happy:
        things = s.find(lambda n: n.has("data-thing"))
        rule(len(things) >= 1, "happy screen shows the thing itself (data-thing)", "no data-thing: it shows a status, not the thing")
        visible_fields = [n for n in s.find(lambda n: n.tag in ("input", "select", "textarea"))
                          if not any_ancestor(n, s, lambda a: a.has("hidden"))]
        rule(len(visible_fields) == 0, "happy screen has no form fields in view", "found %d visible field(s)" % len(visible_fields))
        tables = [n for n in s.find(lambda n: n.tag == "table") if not any_ancestor(n, s, lambda a: a.has("hidden") or a.has("data-thing"))]
        rule(not tables, "happy screen has no table in view")
        skip = lambda n: (n.tag == "button" or n.has("hidden") or n.has("data-thing") or n.has("data-detail"))
        n_words = len(words(s.all_text(skip)))
        rule(n_words <= max_words, "happy screen running text is at most %d words" % max_words, "found %d" % n_words)

    # 5. questions use real values as buttons
    for s in screens:
        if s.attrs.get("data-path") != "side":
            continue
        nm = s.attrs["data-screen"]
        fields = s.find(lambda n: n.tag in ("select", "textarea")) + s.find(lambda n: n.tag == "table")
        inputs = s.find(lambda n: n.tag == "input")
        rule(not fields and len(inputs) <= 1, "side screen '%s' asks with buttons, not a form" % nm,
             "found %d select/textarea/table and %d inputs (one free-text input is the limit)" % (len(fields), len(inputs)))

    # 6. technical detail and advanced options are off by default
    details = root.find(lambda n: n.has("data-detail"))
    rule(all(d.has("hidden") for d in details), "technical detail (data-detail) starts hidden")
    tog = root.find(lambda n: n.attrs.get("id") == "detailToggle")
    rule(bool(tog) and tog[0].attrs.get("aria-pressed") == "false", "detail switch exists and is off by default")
    for n in root.find(lambda n: n.has("data-toggle")):
        target = root.find(lambda m, i=n.attrs["data-toggle"]: m.attrs.get("id") == i)
        rule(bool(target) and target[0].has("hidden"), "advanced block '#%s' exists and starts hidden" % n.attrs["data-toggle"])

    # 7. colour needs a reason
    for n in root.find(lambda n: {"warn", "bad"} & set(n.classes())):
        rule(len(n.attrs.get("data-problem") or "") >= 8, "yellow/red block names its real problem (data-problem)",
             "class=%r without data-problem" % n.attrs.get("class"))
    for n in root.find(lambda n: "ok" in n.classes()):
        rule(len(n.attrs.get("data-verified") or "") >= 8, "green names what the system checked (data-verified)",
             "class=%r without data-verified" % n.attrs.get("class"))

    # 8. errors: short sentence + a way out
    errs = root.find(lambda n: "err" in n.classes())
    rule(len(errs) >= 1, "at least one error state is drawn")
    for n in errs:
        outs = n.find(lambda m: m.tag in ("button", "a"))
        n_words = len(words(n.all_text(lambda m: m.tag in ("button", "a"))))
        rule(len(outs) >= 1, "error offers a way out", "no button inside .err: a dead end")
        rule(n_words <= 14, "error is one short sentence", "%d words" % n_words)

    # 9. honesty sections
    for sid, label in (("lessons", "lessons table (#lessons)"), ("promises", "promise-gap list (#promises)"), ("datanote", "real-vs-example note (#datanote)")):
        found = root.find(lambda n, i=sid: n.attrs.get("id") == i)
        rule(bool(found) and len(words(found[0].all_text())) >= 4, label)
    less = root.find(lambda n: n.attrs.get("id") == "lessons")
    if less:
        rule(len(less[0].find(lambda n: n.tag == "q")) >= 1, "lessons table quotes real feedback (<q>)")
    prom = root.find(lambda n: n.attrs.get("id") == "promises")
    if prom:
        rule(len(prom[0].find(lambda n: n.tag == "li")) >= 1, "promise-gap list has at least one item (or says there is none)")

    # 10. template placeholders are gone
    body = root.find(lambda n: n.tag == "body")
    text = (body[0] if body else root).all_text() + " " + " ".join(root.find(lambda n: n.tag == "title")[0].all_text().split() if root.find(lambda n: n.tag == "title") else [])
    left = [p for p in PLACEHOLDERS if p in text]
    rule(not left, "no template placeholder left", ", ".join(left))

    for p in passes:
        print("PASS  " + p)
    for f in fails:
        print("FAIL  " + f)
    print()
    print("MANUAL (the script cannot judge these):")
    print("  - copy is in the user's words, no system vocabulary")
    print("  - every data-verified claim is something the real system reads back")
    print("  - every value marked real in #datanote was read from the real system")
    print("  - the page was opened in a browser and each entry reaches its goal on the counter")
    print()
    print("%d passed, %d failed" % (len(passes), len(fails)))
    return 1 if fails else 0


def any_ancestor(node, stop, pred):
    n = node
    while n is not None and n is not stop:
        if pred(n):
            return True
        n = n.parent
    return False


if __name__ == "__main__":
    sys.exit(main(sys.argv))
