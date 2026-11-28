import io

p = r"D:\研究生相关\智能设计\git-animation\B\index.html"
s = io.open(p, encoding="utf-8").read()


def rep(a, b, label=""):
    global s
    if a not in s:
        print("MISS:", label or a[:60])
        return False
    s = s.replace(a, b, 1)
    return True


# (a) the impact pulse is a pulse, not a colour cast
rep('tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.13, duration: 0.09, ease: "power2.out" }, t);',
    'tl.fromTo("#flash", { opacity: 0 }, { opacity: 0.07, duration: 0.08, ease: "power2.out" }, t);', "flash level")
rep('tl.to("#flash", { opacity: 0, duration: 0.26, ease: "power2.in" }, t + 0.09);',
    'tl.to("#flash", { opacity: 0, duration: 0.22, ease: "power2.in" }, t + 0.08);', "flash decay")

# (b) a branch pointer dot where develop leaves C0, so the HEAD ring has something to point at
rep("""      .dot.commit { border-color: var(--commit); background: var(--commit); color: #fbfaf6; }""",
    """      .dot.commit { border-color: var(--commit); background: var(--commit); color: #fbfaf6; }
      .dot.branch {
        width: 26px;
        height: 26px;
        margin-left: -13px;
        margin-top: -13px;
        border: 2px dashed var(--commit);
        background: var(--paper);
      }""", "branch dot css")
rep("""          <div class="wrap"><div class="lane-label" id="lane-dev-label">develop</div></div>""",
    """          <div class="wrap">
            <div class="lane-label" id="lane-dev-label">develop</div>
            <div class="dot branch" id="dot-dev" style="left: 1240px; top: 390px"></div>
          </div>""", "branch dot markup")

# (c) the opening card is the hero: start closer, settle smaller
rep('gsap.set("#card-w", { x: 156, y: -130, scale: 1.5, rotation: -4, transformOrigin: "50% 50%" });',
    'gsap.set("#card-w", { x: 200, y: -120, scale: 2.0, rotation: -4, transformOrigin: "50% 50%" });', "hook scale")
rep('tl.fromTo("#card-w", { y: -196, rotation: -5, autoAlpha: 0 }, { y: -130, rotation: 0, autoAlpha: 1, duration: 0.55, ease: "back.out(1.2)" }, 1.1);',
    'tl.fromTo("#card-w", { y: -190, rotation: -5, autoAlpha: 0 }, { y: -120, rotation: 0, autoAlpha: 1, duration: 0.6, ease: "back.out(1.2)" }, 1.05);', "hook entrance")
rep('tl.to("#card-w", { x: 0, y: 0, scale: 1, rotation: 0, duration: 0.7, ease: "power2.inOut" }, 5.35);',
    'tl.to("#card-w", { x: 0, y: 0, scale: 1, rotation: 0, duration: 0.85, ease: "power2.inOut" }, 5.3);', "hook settle")

io.open(p, "w", encoding="utf-8").write(s)
print("ok")
