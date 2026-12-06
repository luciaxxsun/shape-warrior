#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成一次性截图页 _shot.html（带 ?lv= 调试钩子），然后按关卡截图。用完删掉。"""
import pathlib, subprocess, sys, os

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
HOOK = """
<script>
(function(){
  const m = location.search.match(/lv=(\\d+)/);
  if(m){
    setTimeout(function(){
      S.tier = 1; S.level = +m[1];
      document.getElementById('scrMenu').hidden = true;
      beginLevel();
    }, 200);
  }
})();
</script>
"""

def build():
    src = (ROOT / "game.src.html").read_text(encoding="utf-8")
    out = src.replace("</body>", HOOK + "</body>")
    (ROOT / "_shot.html").write_text(out, encoding="utf-8")

def shoot(lv, out):
    url = f"http://127.0.0.1:8770/_shot.html?lv={lv}"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=1440,900", "--virtual-time-budget=5000",
                    f"--screenshot={out}", url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    build()
    outdir = ROOT / "_shots"
    outdir.mkdir(exist_ok=True)
    for lv in [int(x) for x in sys.argv[1:]] or [0, 3, 7, 8]:
        shoot(lv, str(outdir / f"lv{lv}.png"))
        print("shot", lv)
