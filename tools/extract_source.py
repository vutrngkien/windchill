"""Trich van ban goc EN (va ban VI) tu windchill-admin-vn.html ra notes/source/.
Dung: python3 -I extract_source.py <html> <outdir>
"""
import json, sys, re, html
from html.parser import HTMLParser
from pathlib import Path

SLUGS = ["1-install-deploy-configure", "2-monitor-manage-properties",
         "3-file-vaults-replication", "4-maintenance-activities", "5-backups-tuning"]
BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "table", "ul", "ol",
         "pre", "blockquote", "section", "hr", "figure", "figcaption"}


class Txt(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.list_stack, self.pre = [], [], 0
        self.in_cell, self.first_cell = 0, True

    def nl(self):
        if self.in_cell:
            if self.out and not self.out[-1].endswith((" ", "| ")):
                self.out.append(" ")
            return
        if self.out and re.fullmatch(r"\s*(-|\d+\.) ", self.out[-1]):
            return
        if self.out and not self.out[-1].endswith("\n"):
            self.out.append("\n")

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("ul", "ol"):
            st = a.get("start")
            self.list_stack.append([tag, int(st) - 1 if st and st.isdigit() else 0])
        if tag == "li":
            self.nl()
            ind = "  " * max(len(self.list_stack) - 1, 0)
            if self.list_stack and self.list_stack[-1][0] == "ol":
                self.list_stack[-1][1] += 1
                self.out.append(f"{ind}{self.list_stack[-1][1]}. ")
            else:
                self.out.append(f"{ind}- ")
        elif tag == "br":
            self.out.append(" / " if self.in_cell else "\n")
        elif tag in ("td", "th"):
            if not self.first_cell:
                self.out.append(" | ")
            self.first_cell = False
            self.in_cell += 1
        elif tag == "tr":
            self.nl(); self.first_cell = True
        elif tag == "img":
            alt = (a.get("alt") or "").strip()
            self.nl(); self.out.append(f"[Image{': ' + alt if alt else ''}]\n")
        elif tag == "iframe":
            self.nl(); self.out.append("[Video]\n")
        elif tag in BLOCK:
            self.nl()
        if tag == "pre":
            self.pre += 1

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.in_cell:
            self.in_cell -= 1
            while self.out and self.out[-1].strip() in ("", "/") and "\n" not in self.out[-1] and not self.out[-1].endswith("| "):
                self.out.pop()
            if self.out:
                self.out[-1] = self.out[-1].rstrip(" ")
            return
        if tag in ("ul", "ol") and self.list_stack:
            self.list_stack.pop()
        if tag == "pre":
            self.pre -= 1
        if tag in BLOCK or tag == "li":
            self.nl()

    def handle_data(self, d):
        if not self.pre:
            d = re.sub(r"\s+", " ", d)
        if not d.strip() and self.out and re.fullmatch(r"\s*(-|\d+\.) ", self.out[-1]):
            return
        if d.strip() or (self.out and not self.out[-1].endswith((" ", "\n"))):
            self.out.append(d)

    def text(self):
        t = "".join(self.out).replace(" ", " ").replace("​", "")
        t = "\n".join(re.sub(r" {2,}", " ", l).strip() if " | " in l else l.rstrip() for l in t.split("\n"))
        return re.sub(r"\n{3,}", "\n\n", t).strip()


def h2t(s):
    p = Txt(); p.feed(s or ""); p.close(); return p.text()


def render(course, lang):
    o = [f"# {course['title_' + lang]} (course {course['id']})", ""]
    for s in course["sections"]:
        if s.get("type") == "module":
            o += ["", "=" * 70, f"MODULE: {s['t_' + lang]}", "=" * 70, ""]
            continue
        o += ["", f"[{s['i']}] {s['t_' + lang]}" + ("  (QUIZ)" if s.get("quiz") else ""), "-" * 60]
        if s.get("quiz"):
            for qi, q in enumerate(s["quiz"]["qs"], 1):
                o.append(f"Q{qi}{' [multi-select]' if q.get('multi') else ''}: {h2t(q['q_' + lang])}")
                for c in q["c_" + lang]:
                    o.append(f"   ( ) {h2t(c)}")
            o.append("")
        body = h2t(s.get(lang))
        if body:
            o.append(body)
    return "\n".join(o).strip() + "\n"


def main():
    src, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    line = next(l for l in src.read_text(encoding="utf-8").split("\n") if l.startswith("const DATA="))
    data = json.loads(line[len("const DATA="):].rstrip().rstrip(";"))
    outdir.mkdir(parents=True, exist_ok=True)
    for slug, c in zip(SLUGS, data):
        for lang, suf in (("en", ".txt"), ("vi", ".vi.txt")):
            p = outdir / (slug + suf)
            p.write_text(render(c, lang), encoding="utf-8")
            n = sum(1 for s in c["sections"] if s.get("type") != "module")
            print(p.name, c["id"], n, "lessons", p.stat().st_size, "bytes")


main()
