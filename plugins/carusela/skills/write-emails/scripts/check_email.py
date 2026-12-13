# check_email.py <file.json> - layout check for a Carusela email body_doc. Python 3 stdlib only.
# The file may hold the body_doc itself, a JSON string of it, or a tool reply that contains it.
import json, re, sys
from html.parser import HTMLParser

LIMIT = {14: 38, 24: 20, 28: 16, 32: 14, 40: 10}  # drafting targets; the render decides
BOLD14 = 36
CTA = re.compile(r"<a\b[^>]*>(?:(?!</a>).)*?(&lt;&lt;&lt;|&gt;&gt;&gt;|<<<|>>>)", re.S)

def find_doc(x):
    if isinstance(x, str):
        try: x = json.loads(x)
        except ValueError: return None
    if isinstance(x, dict):
        if isinstance(x.get("blocks"), list): return x
        for v in x.values():
            d = find_doc(v)
            if d: return d
    if isinstance(x, list):
        for v in x:
            d = find_doc(v)
            if d: return d
    return None

class Lines(HTMLParser):
    """Splits inline html into visual lines; each line keeps its runs as (text, size, bold)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.lines, self.cur = [], [], []
    def _state(self):
        size, bold = 14, False
        for tag, attrs in self.stack:
            if tag in ("b", "strong"): bold = True
            s = attrs.get("data-size")
            if s and s.isdigit(): size = int(s)
        return size, bold
    def _break(self):
        self.lines.append(self.cur); self.cur = []
    def handle_starttag(self, tag, attrs):
        if tag == "br": self._break(); return
        if tag in ("p", "div", "li", "ul", "ol") and self.cur: self._break()
        self.stack.append((tag, dict(attrs)))
    def handle_startendtag(self, tag, attrs):
        if tag == "br": self._break()
    def handle_endtag(self, tag):
        if tag in ("p", "div", "li") and self.cur: self._break()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag: del self.stack[i:]; break
    def handle_data(self, data):
        if data: self.cur.append((data.replace(" ", " "), *self._state()))
    def result(self):
        if self.cur: self._break()
        return self.lines

def text_blocks(blocks):
    for b in blocks:
        if b.get("type") == "columns":
            for col in b.get("columns", []):
                yield from text_blocks(col.get("blocks", []))
        else:
            yield b

def check(doc):
    # Huge 40px lines may repeat; runs of short 14px paragraphs between big lines may be any length.
    issues, big_run, prev_huge, in_ps = [], 0, False, False
    gaps, since, seen_big = [], 0, False
    blocks = doc["blocks"]
    if len(blocks) > 60: issues.append(f"{len(blocks)} blocks, the limit is 60")
    for b in text_blocks(blocks):
        bid, kind = b.get("id", "?"), b.get("type")
        if kind == "heading": issues.append(f"{bid}: heading block, use a big text line"); big_run = 0; prev_huge = False; continue
        if kind not in ("text", "callout"): big_run = 0; prev_huge = False; continue
        if kind == "text" and b.get("size") != "small": issues.append(f"{bid}: body size is not small (14px)")
        html = b.get("html", "")
        if " ".join(re.sub(r"<[^>]+>", " ", html).split()).startswith(("נ.ב", "P.S")): in_ps = True
        if not in_ps and CTA.search(html) and re.sub(r"<[^>]+>|&nbsp;|\s", "", re.sub(r"<a\b.*?</a>", "", html, flags=re.S)):
            issues.append(f"{bid}: call to action shares its block with other text; give the link its own block (only a P.S. keeps a line above it)")
        p = Lines(); p.feed(html); p.close()
        lines = [[r for r in L if r[0].strip()] for L in p.result()]
        visible = [L for L in lines if L]
        sizes = {r[1] for L in visible for r in L}
        bad = sorted(s for s in sizes if s not in LIMIT)
        if bad: issues.append(f"{bid}: size {bad}, allowed 14, 24, 28, 32, 40")
        big = bool(visible) and all(r[1] >= 24 for L in visible for r in L)
        huge = big and 40 in sizes
        if not big and any(r[1] >= 24 for L in visible for r in L):
            issues.append(f"{bid}: big and body text in one block; give the big line its own block")
        big_run = big_run + 1 if big else 0
        if big:
            if seen_big: gaps.append(since)
            seen_big, since = True, 0
        if big_run == 3: issues.append(f"{bid}: third big block in a row")
        if huge and prev_huge: issues.append(f"{bid}: two huge (40px) lines next to each other")
        if huge and len(visible) > 2: issues.append(f"{bid}: huge (40px) line over two lines; keep it to a word or a few")
        prev_huge = huge
        # paragraphs = runs of non-empty lines
        paras, cur = [], []
        for L in lines:
            if L: cur.append(L)
            elif cur: paras.append(cur); cur = []
        if cur: paras.append(cur)
        if not big: since += len(paras)
        for para in paras:
            words = []
            for L in para:
                t = " ".join("".join(r[0] for r in L).split())
                size = max(r[1] for r in L)
                all_bold = all(r[2] for r in L)
                lim = LIMIT.get(size, 38) if size != 14 else (BOLD14 if all_bold else 38)
                if len(t) > lim: issues.append(f"{bid}: {len(t)} chars at {size}px{' bold' if all_bold and size == 14 else ''}: {t}")
                words.append(t)
            ends = tuple(".?!:…")
            lonely = [w for i, w in enumerate(words) if " " not in w and w not in ("נ.ב.", "נ.ב", "P.S.")
                      and not (not big and w.rstrip('"\'”').endswith(ends[:4])
                               and (i == 0 or words[i - 1].rstrip('"\'”').endswith(ends + (",", "-", "–"))))]
            sign_off = not big and len(para) == 2 and sum(map(len, words)) <= 20
            stacked = len(lonely) == len(words)  # every line one word on purpose: "אפס<br>שקל."
            if len(para) > 1 and lonely and not sign_off and not stacked:
                issues.append(f"{bid}: one word alone on a line: {lonely[0]}")
    gaps.sort()
    if len(gaps) >= 3 and gaps[len(gaps) // 2] < 3:
        issues.append(f"big lines come {gaps[len(gaps) // 2]} short paragraphs apart on median; put 3 to 7 between two big lines")
    return issues

if __name__ == "__main__":
    doc = find_doc(json.load(open(sys.argv[1], encoding="utf-8")))
    if doc is None: sys.exit("no body_doc with blocks found in the file")
    print("\n".join(check(doc)) or "structure OK")
