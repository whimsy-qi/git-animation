import io
import re

p = r"D:\研究生相关\智能设计\git-animation\B\index.html"
s = io.open(p, encoding="utf-8").read()


def rep(a, b, label=""):
    global s
    if a not in s:
        print("MISS:", label or a[:60])
        return False
    s = s.replace(a, b, 1)
    return True


# 1. the command band is a surface, not a foreground: it must sit under the command clips.
rep("      #cmd-band { z-index: 3; }", "      #cmd-band { z-index: 1; }\n      .clip.cmd { z-index: 2; }", "band z")
rep("""        top: 862px;
        right: 0;
        height: 218px;""",
    """        top: 862px;
        right: 0;
        height: 260px;""", "band height")

# 2. command clips paint above the band
count = 0
for m in re.finditer(r'<div class="clip" id="(c-cmd[^"]*)""', s):
    pass
for cid in re.findall(r'id="(c-cmd[a-z0-9-]*)"', s):
    s = s.replace('<div class="clip" id="' + cid + '"', '<div class="clip cmd" id="' + cid + '"', 1)
    count += 1
print("command clips tagged:", count)

# 3. camera: pans stay inside the frame, the push comes from scale + a small rise
rep("""      const CAM = [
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
      ];""",
    """      const CAM = [
        [0.00, 1.000, 0, 0],
        [4.80, 1.028, -8, -22],
        [12.20, 1.038, -16, -28],
        [19.20, 1.044, -26, -28],
        [26.70, 1.046, -30, -28],
        [40.20, 1.040, -22, -32],
        [45.70, 1.044, -28, -32],
        [52.70, 1.046, -32, -28],
        [58.70, 1.028, -16, -22],
        [61.20, 1.000, 0, 0],
      ];""", "camera values")

io.open(p, "w", encoding="utf-8").write(s)
print("ok")
