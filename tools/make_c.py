"""Builds C from B: same stage, same timing, only the reset chapter changes and the
narration for that chapter splits into three parts. Run after any change to B.
"""
import io
import json
import os
import re

ROOT = r"D:\研究生相关\智能设计\git-animation"
src = os.path.join(ROOT, "B", "index.html")
dst = os.path.join(ROOT, "C", "index.html")
s = io.open(src, encoding="utf-8").read()


def rep(a, b, label=""):
    global s
    if a not in s:
        print("MISS:", label or a[:70].replace("\n", " "))
        return False
    s = s.replace(a, b, 1)
    return True


# ---------- identity ----------
rep("<title>Git 一次改动的旅程 · B</title>", "<title>Git 一次改动的旅程 · C</title>", "title")
rep('<div id="cmd-hint">B 初稿 · 64 s</div>', '<div id="cmd-hint">C 修改稿 · 64 s</div>', "hint")
rep('"label":"中文字体","default":"NotoSansSC"', '"label":"中文字体","default":"NotoSansSC"', "noop")

# ---------- the staged copy lives longer: it walks back to the index ----------
rep('<div class="clip" id="c-card-s" data-start="13.0" data-duration="16.9" data-track-index="6" data-in="none" data-hold="true">',
    '<div class="clip" id="c-card-s" data-start="13.0" data-duration="20.5" data-track-index="6" data-in="none" data-hold="true">',
    "card-s clip")

# ---------- chapter 5 title ----------
rep("""            <div class="t-cmd">git reset --hard</div>
            <div class="t-line">读回上一次存档</div>""",
    """            <div class="t-cmd">git reset</div>
            <div class="t-line">退回到哪一层？</div>""", "t5")

# ---------- chapter 5 captions: one per mode ----------
rep("""        <div class="clip cmd" id="c-p5" data-start="31.4" data-duration="4.4" data-track-index="8" data-in="blur" data-in-dur="0.25">
          <div class="wrap"><div class="t-cap"><b>hard</b>：历史、暂存区、工作区一起回到 C0</div></div>
        </div>
        <div class="clip cmd" id="c-note-modes" data-start="36.6" data-duration="3.4" data-track-index="8" data-in="blur" data-in-dur="0.25">
          <div class="wrap">
            <div class="note" style="left: 88px; top: 296px; font-size: 25px">--soft 留暂存区 · --mixed 留工作区 · --hard 全丢弃</div>
          </div>
        </div>""".replace('class="clip cmd" id="c-p5"', 'class="clip" id="c-p5"').replace('class="clip cmd" id="c-note-modes"', 'class="clip" id="c-note-modes"'),
    """        <div class="clip" id="c-p5a" data-start="29.4" data-duration="2.1" data-track-index="8" data-in="blur" data-in-dur="0.25">
          <div class="wrap"><div class="t-cap"><b>soft</b>：C1 撤销，改动仍在暂存区</div></div>
        </div>
        <div class="clip" id="c-p5b" data-start="33.0" data-duration="2.7" data-track-index="8" data-in="blur" data-in-dur="0.25">
          <div class="wrap"><div class="t-cap"><b>mixed</b>（默认）：暂存区清空，改动回到工作区</div></div>
        </div>
        <div class="clip" id="c-p5c" data-start="37.2" data-duration="2.8" data-track-index="8" data-in="blur" data-in-dur="0.25">
          <div class="wrap"><div class="t-cap"><b>hard</b>：工作区也回到 C0</div></div>
        </div>""", "p5")

# ---------- chapter 5 commands: three, one per mode ----------
rep("""        <div class="clip cmd" id="c-cmd5" data-start="26.75" data-duration="13.25" data-track-index="9" data-in="wipe" data-in-dur="0.28">
          <div class="wrap">
            <div class="cmd-prompt">$</div>
            <div class="cmd-text">git reset --hard HEAD~1</div>
            <div class="cmd-note">读档：<b>回到 C0，丢弃 C1 和未存档的改动</b></div>
          </div>
        </div>""",
    """        <div class="clip cmd" id="c-cmd5a" data-start="26.8" data-duration="4.5" data-track-index="9" data-in="wipe" data-in-dur="0.28">
          <div class="wrap">
            <div class="cmd-prompt">$</div>
            <div class="cmd-text">git reset --soft HEAD~1</div>
            <div class="cmd-note">撤销存档点：<b>改动完整留在暂存区</b></div>
          </div>
        </div>

        <div class="clip cmd" id="c-cmd5b" data-start="31.3" data-duration="4.3" data-track-index="9" data-in="wipe" data-in-dur="0.28">
          <div class="wrap">
            <div class="cmd-prompt">$</div>
            <div class="cmd-text">git reset</div>
            <div class="cmd-note">默认 mixed：<b>暂存区也撤销，改动回到工作区</b></div>
          </div>
        </div>

        <div class="clip cmd" id="c-cmd5c" data-start="35.6" data-duration="4.4" data-track-index="9" data-in="wipe" data-in-dur="0.28">
          <div class="wrap">
            <div class="cmd-prompt">$</div>
            <div class="cmd-text">git reset --hard</div>
            <div class="cmd-note">最彻底：<b>连工作区的改动一起丢弃</b></div>
          </div>
        </div>""", "cmd5")

# ---------- two state notes for the soft / mixed steps ----------
rep('        <div class="clip" id="c-tag-w2"',
    """        <div class="clip" id="c-note-soft" data-start="29.9" data-duration="1.9" data-track-index="7" data-in="blur" data-in-dur="0.2">
          <div class="wrap"><div class="note plain" style="left: 740px; top: 452px">改动已回到暂存区</div></div>
        </div>
        <div class="clip" id="c-note-mixed" data-start="33.3" data-duration="1.9" data-track-index="7" data-in="blur" data-in-dur="0.2">
          <div class="wrap"><div class="note plain" style="left: 740px; top: 452px">改动回到工作区</div></div>
        </div>

        <div class="clip" id="c-tag-w2\"""", "notes")

rep('<div class="clip" id="c-tag-w2" data-start="30.8" data-duration="4.2"',
    '<div class="clip" id="c-tag-w2" data-start="36.4" data-duration="3.6"', "tag-w2")

# ---------- chapter 5 timeline ----------
start = s.index("      /* ---------- 7. ch5 · git reset --hard ---------- */")
end = s.index("      /* ---------- 8. ch6 · git branch develop ---------- */")
new_js = '''      /* ---------- 7. ch5 · git reset, three depths ---------- */
      // --soft: the commit is undone, the change stays in the index
      tl.to("#head-flag", { x: 0, duration: 0.7, ease: "power2.inOut" }, 27.6);
      tl.fromTo("#strike-c1", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, duration: 0.32, ease: "power3.out" }, 28.4);
      tl.to("#dot-c1", { backgroundColor: "#C3CAC5", borderColor: "#A9B2AC", color: "#4A554F", duration: 0.4 }, 28.4);
      tl.to("#stamp-c1", { opacity: 0, duration: 0.3 }, 28.85);
      tl.to("#dot-c1", { autoAlpha: 0.55, duration: 0.4 }, 29.5);
      // the card leaves the repository and lands back in the staging area
      tl.to("#card-s", { x: 536, y: 0, duration: 0.7, ease: "power3.inOut" }, 29.0);
      tl.to("#card-r", { autoAlpha: 1, duration: 0.4 }, 29.05);
      tl.to("#bay-repo", { opacity: 1, duration: 0.3 }, 29.0);
      tl.to("#bay-index", { opacity: 1, duration: 0.3 }, 29.0);

      // --mixed (the default): the index is cleared too, the change falls back to the working tree
      tl.to("#card-s", { x: 0, duration: 0.62, ease: "power3.inOut" }, 32.4);
      tl.to("#bay-index", { opacity: 0.5, duration: 0.3 }, 32.4);
      tl.to("#bay-work", { opacity: 1, duration: 0.3 }, 32.4);
      tl.to("#card-s", { autoAlpha: 0, duration: 0.3 }, 33.0);

      // --hard: the working change is discarded as well
      tl.to("#card-w .ln-new", { autoAlpha: 0, duration: 0.16, ease: "power2.in" }, 36.2);
      tl.to("#card-w .ln-old", { autoAlpha: 1, duration: 0.2, ease: "power2.out" }, 36.38);
      tl.to("#bay-work", { opacity: 1, duration: 0.25 }, 36.2);

'''
s = s[:start] + new_js + s[end:]

# ---------- narration for C ----------
narration = json.load(io.open(os.path.join(ROOT, "tools", "narration-C.json"), encoding="utf-8"))
lines = []
for it in narration:
    lines.append('        <audio id="%s" src="assets/audio/C/%s.mp3" data-start="%.2f" data-volume="1"></audio>' % (it["id"], it["id"], it["start"]))
block = '        <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-volume="0.16"></audio>\n' + "\n".join(lines) + "\n"
m = re.search(r"        <audio id=\"bgm\"[^\n]*\n(?:        <audio id=\"vo-[^\n]*\n)+", s)
if m:
    s = s[: m.start()] + block + s[m.end():]
else:
    print("MISS: audio block")

os.makedirs(os.path.dirname(dst), exist_ok=True)
io.open(dst, "w", encoding="utf-8").write(s)
print("C written:", len(s), "chars")
