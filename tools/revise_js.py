import io

p = r"D:\研究生相关\智能设计\git-animation\B\index.html"
s = io.open(p, encoding="utf-8").read()


def rep(a, b, label=""):
    global s
    if a not in s:
        print("MISS:", label or a[:70].replace("\n", " "))
        return False
    s = s.replace(a, b, 1)
    return True


# ---- 1. discarded commit: ghost fill + paper-coloured label, strike in ink
rep('tl.to("#dot-c1", { backgroundColor: "#A9B2AC", borderColor: "#A9B2AC", duration: 0.4 }, 28.4);\ntl.to("#lbl-c1", { color: "#A9B2AC", duration: 0.4 }, 28.4);',
    'tl.to("#dot-c1", { backgroundColor: "#C3CAC5", borderColor: "#A9B2AC", color: "#4A554F", duration: 0.4 }, 28.4);',
    "ghost c1")
rep('tl.to("#dot-c1", { autoAlpha: 0.3, duration: 0.4 }, 29.5);\ntl.to("#lbl-c1", { color: "#5B6761", duration: 0.3 }, 29.5);',
    'tl.to("#dot-c1", { autoAlpha: 0.55, duration: 0.4 }, 29.5);',
    "ghost c1 fade")

# ---- 2. a "reveal" entrance for titles: wipe up from the baseline
rep("""          } else if (mode === "wipe") {
            from.clipPath = "inset(0% 100% 0% 0%)";
            to.clipPath = "inset(0% 0% 0% 0%)";
          }""",
    """          } else if (mode === "wipe") {
            from.clipPath = "inset(0% 100% 0% 0%)";
            to.clipPath = "inset(0% 0% 0% 0%)";
          } else if (mode === "reveal") {
            from.clipPath = "inset(0% 0% 100% 0%)";
            to.clipPath = "inset(0% 0% 0% 0%)";
            from.y = 10;
            to.y = 0;
            to.ease = "power4.out";
          }""", "reveal mode")

# ---- 3. camera, focus borders, impact flashes, at the end of the build (C-safe zone)
rep("""      /* ---------- 12. pad the timeline to the composition length ---------- */""",
    """      /* ---------- 12. camera: push in on the diagram, pull back at the end ---------- */
      const CAM = [
        [0.00, 1.000, 0, 0],
        [4.80, 1.030, -12, -26],
        [12.20, 1.045, -26, -34],
        [19.20, 1.050, -58, -34],
        [26.70, 1.052, -72, -34],
        [40.20, 1.045, -58, -40],
        [45.70, 1.050, -70, -40],
        [52.70, 1.052, -78, -34],
        [58.70, 1.036, -46, -26],
        [61.20, 1.000, 0, 0],
      ];
      CAM.forEach((k, i) => {
        if (i === 0) return;
        tl.to("#cam", { scale: k[1], x: k[2], y: k[3], duration: 0.8, ease: "power2.inOut" }, k[0]);
      });

      /* ---------- 13. which area is under discussion: heavier border on it ---------- */
      const FOCUS = [
        [5.00, "work"],
        [12.20, "index"],
        [19.20, "repo"],
        [26.70, "repo"],
        [40.20, "repo"],
        [45.70, "work"],
        [52.70, "repo"],
        [58.70, "remote"],
      ];
      const BAYS = { work: "#bay-work", index: "#bay-index", repo: "#bay-repo", remote: "#bay-remote" };
      FOCUS.forEach(([t, id]) => {
        Object.keys(BAYS).forEach((k) => {
          tl.to(BAYS[k], { borderWidth: k === id ? "4px" : "2px", duration: 0.3, ease: "power2.out" }, t);
        });
      });

      /* ---------- 14. impact: a short accent pulse when a commit lands ---------- */
      [13.92, 21.15, 50.20, 56.22, 59.98].forEach((t) => {
        tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.13, duration: 0.09, ease: "power2.out" }, t);
        tl.to("#flash", { opacity: 0, duration: 0.26, ease: "power2.in" }, t + 0.09);
      });

      /* ---------- 15. pad the timeline to the composition length ---------- */""",
    "camera section")

# ---- 4. titles use the reveal entrance
for cid in ["c-t1", "c-t2", "c-t3", "c-t4", "c-t5", "c-t6", "c-t7", "c-t8", "c-t9", "c-end"]:
    import re

    m = re.search(r'(<div class="clip" id="' + cid + r'"[^>]*?)data-in="blur"', s)
    if m:
        s = s[: m.start()] + m.group(1) + 'data-in="reveal"' + s[m.end():]
    else:
        print("MISS title:", cid)

# ---- 5. player: sync <audio> in standalone mode, and do not autoplay when there is sound
rep("""          playBtn.addEventListener("click", function () {
            if (t.paused()) {
              t.paused(false);
            } else {
              t.pause();
            }
            tick();
          });
          replayBtn.addEventListener("click", function () {
            t.pause(0);
            t.play(0);
            tick();
          });""",
    """          const media = Array.prototype.slice.call(document.querySelectorAll("audio"));
          function syncMedia() {
            const now = t.time();
            for (let i = 0; i < media.length; i += 1) {
              const a = media[i];
              const startAt = parseFloat(a.dataset.start || "0");
              const span = parseFloat(a.dataset.duration || "0") || a.duration || 0;
              const inside = now >= startAt && now < startAt + span;
              if (inside) {
                const want = Math.min(now - startAt, Math.max(0, (a.duration || span) - 0.06));
                if (Math.abs(a.currentTime - want) > 0.28) {
                  try {
                    a.currentTime = want;
                  } catch (e) {}
                }
                if (a.paused) {
                  const pr = a.play();
                  if (pr && pr.catch) pr.catch(function () {});
                }
              } else if (!a.paused) {
                a.pause();
              }
            }
          }
          t.eventCallback("onUpdate", function () {
            tick();
            syncMedia();
          });
          playBtn.addEventListener("click", function () {
            if (t.paused()) {
              t.paused(false);
              syncMedia();
            } else {
              t.pause();
              media.forEach(function (a) { a.pause(); });
            }
            tick();
          });
          replayBtn.addEventListener("click", function () {
            media.forEach(function (a) { a.pause(); a.currentTime = 0; });
            t.pause(0);
            t.play(0);
            tick();
          });""", "player sync")

rep("""          } else {
            t.play(0);
            tick();
          }""",
    """          } else if (media.length) {
            playBtn.textContent = "▶ 播放（含配音）";
            tick();
          } else {
            t.play(0);
            tick();
          }""", "no autoplay with audio")

io.open(p, "w", encoding="utf-8").write(s)
print("js patched")
