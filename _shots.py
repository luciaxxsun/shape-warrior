#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成一次性截图页 _shot.html（带 ?lv= / ?intro= / ?sk= 调试钩子），然后截图。用完删掉。

用法:
  python _shots.py lv:0 3 7      # 直接进第 N 关（0 基）
  python _shots.py intro:2       # 第 3 关的关卡介绍
  python _shots.py sk:2 8 9      # 招式图鉴（选中第 N 个，全部解锁）
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 8770
HOOK = """
<script>
(function(){
  const q = location.search;
  const lv = q.match(/lv=(\\d+)/), it = q.match(/intro=(\\d+)/), sk = q.match(/sk=(\\d+)/);
  if(lv){
    setTimeout(function(){
      S.tier = 1; S.level = +lv[1];
      document.getElementById('scrMenu').hidden = true;
      beginLevel();
    }, 200);
  } else if(it){
    setTimeout(function(){
      S.tier = 1; S.level = +it[1];
      document.getElementById('scrMenu').hidden = true;
      openIntro();
      clearInterval(introTimer);
      document.getElementById('introCd').textContent = '按 Enter 进入';
    }, 200);
  } else if(sk){
    setTimeout(function(){
      S.sk = [0,1,2,3,4,5,6,7,8,9]; S.skSel = +sk[1];
      document.getElementById('scrMenu').hidden = true;
      openSkills();
    }, 200);
  }
})();
</script>
"""

def build():
    src = (ROOT / "game.src.html").read_text(encoding="utf-8")
    (ROOT / "_shot.html").write_text(src.replace("</body>", HOOK + "</body>"), encoding="utf-8")

def shoot(query, out):
    url = f"http://127.0.0.1:{PORT}/_shot.html?{query}"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=1440,900", "--virtual-time-budget=5000",
                    f"--screenshot={out}", url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    build()
    outdir = ROOT / "_shots"
    outdir.mkdir(exist_ok=True)
    args = sys.argv[1:] or ["intro:2"]
    if ":" in args[0]:
        head = args[0].split(":")
        mode, vals = head[0], head[1:] + args[1:]
    else:
        mode, vals = "lv", args
    for v in [int(x) for x in vals]:
        out = outdir / f"{mode}{v}.png"
        shoot(f"{mode}={v}", str(out))
        print("shot", out.name)
