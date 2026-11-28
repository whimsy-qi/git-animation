import io
import re

p = r"D:\研究生相关\智能设计\git-animation\B\index.html"
s = io.open(p, encoding="utf-8").read()
orig = s


def rep(a, b, label=""):
    global s
    if a not in s:
        print("MISS:", label or a[:70].replace("\n", " "))
        return False
    s = s.replace(a, b, 1)
    return True


# ---------------------------------------------------------------- 1. CSS: camera, flash, new rail parts
rep("""      #root { position: absolute; inset: 0; width: 1920px; height: 1080px; }
      .clip { position: absolute; inset: 0; }""",
    """      #root { position: absolute; inset: 0; width: 1920px; height: 1080px; }
      /* camera: the diagram is pushed in per chapter; the title block and the command band stay fixed */
      #cam { position: absolute; inset: 0; transform-origin: 50% 50%; }
      #flash {
        position: absolute;
        inset: 0;
        background: var(--commit);
        opacity: 0;
        z-index: 30;
        pointer-events: none;
      }
      .clip { position: absolute; inset: 0; }""", "cam css")

rep("""      .t-line {
        position: absolute;
        left: 88px;
        top: 140px;
        width: 980px;
        font-size: 55px;""",
    """      .t-line {
        position: absolute;
        left: 88px;
        top: 136px;
        width: 1000px;
        font-size: 64px;""", "title size")

rep("""      .t-cap {
        position: absolute;
        left: 88px;
        top: 282px;
        width: 940px;
        font-size: 32px;""",
    """      .t-cap {
        position: absolute;
        left: 88px;
        top: 292px;
        width: 940px;
        font-size: 33px;""", "caption size")

# dots carry their own label; HEAD becomes a ring around the commit it points at
rep("""      .dot {
        position: absolute;
        width: 26px;
        height: 26px;
        margin-left: -13px;
        margin-top: -13px;
        border-radius: 50%;
        border: 3px solid var(--ink);
        background: var(--paper);
      }
      .dot.filled { background: var(--ink); }
      .dot.commit { border-color: var(--commit); background: var(--commit); }
      .dot-label {
        position: absolute;
        margin-top: -14px;
        margin-left: -18px;
        transform: translateX(-100%);
        font-family: var(--mono);
        font-size: 21px;
        font-weight: 700;
        letter-spacing: 0.02em;
        color: var(--ink);
        white-space: nowrap;
        background: var(--paper);
        padding: 2px 5px;
      }
      .dot-label.right { margin-left: 26px; transform: none; }""",
    """      .dot {
        position: absolute;
        width: 38px;
        height: 38px;
        margin-left: -19px;
        margin-top: -19px;
        border-radius: 50%;
        border: 2px solid var(--ink);
        background: var(--paper);
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: var(--mono);
        font-size: 15px;
        font-weight: 700;
        letter-spacing: 0.01em;
        color: var(--ink);
      }
      .dot.filled { background: var(--ink); color: var(--paper); }
      .dot.commit { border-color: var(--commit); background: var(--commit); color: #fbfaf6; }""", "dot css")

rep("""      .lane-label {
        position: absolute;
        left: 1596px;
        width: 104px;
        text-align: right;
        font-family: var(--mono);
        font-size: 23px;
        font-weight: 700;
        color: var(--muted);
      }
      #lane-main-label { top: 432px; }
      #lane-dev-label { top: 352px; color: var(--commit); }""",
    """      .lane-label {
        position: absolute;
        left: 1620px;
        width: 86px;
        text-align: right;
        font-family: var(--mono);
        font-size: 19px;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: var(--muted);
      }
      #lane-main-label { top: 436px; }
      #lane-dev-label { top: 356px; color: var(--commit); }""", "lane label css")

rep("""      #head-flag { position: absolute; left: 1240px; top: 470px; width: 0; height: 0; }
      #head-body {
        position: absolute;
        left: -40px;
        top: -50px;
        width: 80px;
        text-align: center;
        font-family: var(--mono);
        font-size: 19px;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: var(--commit);
      }
      #head-pin {
        position: absolute;
        left: -6px;
        top: -27px;
        width: 12px;
        height: 21px;
        background: var(--commit);
      }
      #head-pin::after {
        content: "";
        position: absolute;
        left: -12px;
        top: 21px;
        width: 0;
        height: 0;
        border-left: 12px solid transparent;
        border-right: 12px solid transparent;
        border-top: 10px solid var(--commit);
      }""",
    """      #head-flag { position: absolute; left: 1240px; top: 470px; width: 0; height: 0; }
      #head-ring {
        position: absolute;
        left: -26px;
        top: -26px;
        width: 52px;
        height: 52px;
        border: 2px solid var(--commit);
        border-radius: 50%;
        box-shadow: 0 0 0 3px var(--paper);
      }
      #head-body {
        position: absolute;
        left: -34px;
        top: -50px;
        width: 68px;
        text-align: center;
        font-family: var(--mono);
        font-size: 15px;
        font-weight: 700;
        letter-spacing: 0.1em;
        color: var(--commit);
      }""", "head css")

# ---------------------------------------------------------------- 2. markup: camera wrapper open
rep("""      <div id="stage">
        <div id="paper"></div>""",
    """      <div id="stage">
        <div id="flash"></div>
        <div id="cam">
        <div id="paper"></div>""", "cam open")

# ---------------------------------------------------------------- 3. markup: rail, lanes, dots, head
old_rail_start = s.index("        <!-- ================= commit rail ================= -->")
old_rail_end = s.index("        <!-- ================= remote history ================= -->")
new_rail = """        <!-- ================= commit rail ================= -->
        <div class="clip" id="c-rail" data-start="6.45" data-duration="57.55" data-track-index="2" data-in="none" data-hold="true">
          <div class="wrap">
            <svg id="rail-svg" viewBox="0 0 660 160" aria-hidden="true">
              <path id="rail-main-path" class="rail-line" d="M0 120 L520 120" />
              <path id="rail-dev-path" class="rail-line" d="M60 120 Q60 40 130 40 L520 40" />
              <path id="rail-merge-path" class="rail-line" d="M240 40 C300 40 322 78 340 120" />
            </svg>
            <div class="lane-label" id="lane-main-label">main</div>
          </div>
        </div>

        <div class="clip" id="c-lane-dev" data-start="41.0" data-duration="23.0" data-track-index="2" data-in="none" data-hold="true">
          <div class="wrap"><div class="lane-label" id="lane-dev-label">develop</div></div>
        </div>

        <div class="clip" id="c-dot-c0" data-start="6.9" data-duration="57.1" data-track-index="3" data-in="pop" data-in-dur="0.3" data-hold="true">
          <div class="wrap"><div class="dot filled" id="dot-c0" style="left: 1240px; top: 470px">C0</div></div>
        </div>

        <div class="clip" id="c-dot-c1" data-start="21.7" data-duration="42.3" data-track-index="3" data-in="pop" data-in-dur="0.3" data-hold="true">
          <div class="wrap">
            <div class="dot commit" id="dot-c1" style="left: 1380px; top: 470px">C1</div>
            <div id="strike-c1" style="position: absolute; left: 1360px; top: 469px; width: 40px; height: 3px; background: var(--ink); transform-origin: 0 50%; opacity: 0"></div>
          </div>
        </div>

        <div class="clip" id="c-dot-c2" data-start="50.6" data-duration="13.4" data-track-index="3" data-in="pop" data-in-dur="0.3" data-hold="true">
          <div class="wrap"><div class="dot commit" id="dot-c2" style="left: 1420px; top: 390px">C2</div></div>
        </div>

        <div class="clip" id="c-dot-m" data-start="56.2" data-duration="7.8" data-track-index="3" data-in="pop" data-in-dur="0.32" data-hold="true">
          <div class="wrap"><div class="dot filled" id="dot-m" style="left: 1520px; top: 470px">M</div></div>
        </div>

        <div class="clip" id="c-head" data-start="7.2" data-duration="56.8" data-track-index="4" data-in="none" data-hold="true">
          <div class="wrap">
            <div id="head-flag">
              <div id="head-ring"></div>
              <div id="head-body">HEAD</div>
            </div>
          </div>
        </div>

"""
s = s[:old_rail_start] + new_rail + s[old_rail_end:]

# ---------------------------------------------------------------- 4. remote history labels
rep("""            <div class="dot" id="dot-r-c0" style="left: 1204px; top: 258px"></div>
            <div class="dot-label right" style="left: 1204px; top: 258px; color: var(--muted); font-size: 20px">origin/main · C0</div>""",
    """            <div class="dot" id="dot-r-c0" style="left: 1204px; top: 258px">C0</div>
            <div class="lane-label" style="left: 1180px; top: 206px; width: auto; text-align: left; font-size: 18px">origin/main</div>""",
    "remote c0")
rep("""            <div class="dot commit" id="dot-r-m" style="left: 1738px; top: 258px"></div>
            <div class="dot-label right" id="lbl-r-m" style="left: 1738px; top: 258px; color: var(--commit)">M</div>""",
    """            <div class="dot commit" id="dot-r-m" style="left: 1738px; top: 258px">M</div>""",
    "remote m")

# ---------------------------------------------------------------- 5. remove the four rail annotations
for cid in ["c-note-c1", "c-note-branch", "c-note-c2", "c-note-m"]:
    m = re.search(r'\n        <div class="clip" id="' + cid + r'"[^\n]*\n(?:.*?\n){1,4}?        </div>\n', s)
    if m:
        s = s[: m.start()] + s[m.end():]
    else:
        print("MISS note:", cid)

# ---------------------------------------------------------------- 6. close the camera before the title block
rep("""        <!-- ================= chapter titles ================= -->""",
    """        </div><!-- /cam -->

        <!-- ================= chapter titles ================= -->""", "cam close")

# ---------------------------------------------------------------- 7. audio
audio_b = """
        <!-- ================= sound ================= -->
        <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-volume="0.16"></audio>
        <audio id="vo-01" src="assets/audio/B/vo-01.mp3" data-start="0.70" data-volume="1"></audio>
        <audio id="vo-02" src="assets/audio/B/vo-02.mp3" data-start="5.00" data-volume="1"></audio>
        <audio id="vo-03" src="assets/audio/B/vo-03.mp3" data-start="12.40" data-volume="1"></audio>
        <audio id="vo-04" src="assets/audio/B/vo-04.mp3" data-start="19.50" data-volume="1"></audio>
        <audio id="vo-05" src="assets/audio/B/vo-05.mp3" data-start="27.00" data-volume="1"></audio>
        <audio id="vo-06" src="assets/audio/B/vo-06.mp3" data-start="36.80" data-volume="1"></audio>
        <audio id="vo-07" src="assets/audio/B/vo-07.mp3" data-start="40.40" data-volume="1"></audio>
        <audio id="vo-08" src="assets/audio/B/vo-08.mp3" data-start="45.90" data-volume="1"></audio>
        <audio id="vo-09" src="assets/audio/B/vo-09.mp3" data-start="52.90" data-volume="1"></audio>
        <audio id="vo-10" src="assets/audio/B/vo-10.mp3" data-start="58.90" data-volume="1"></audio>
"""
rep("""        <div id="player-ui">""", audio_b + """
        <div id="player-ui">""", "audio")

io.open(p, "w", encoding="utf-8").write(s)
print("markup done, chars", len(s), "delta", len(s) - len(orig))
