#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 _autotest.html：自动答对，用来验证 10 关 → 通关整条链路。用完删掉。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
HOOK = """
if (location.search.indexOf("auto") >= 0) {
  setTimeout(function loop(){
    try {
      if (GF.state.scene === "intro") beginLevel();
      else if (GF.state.scene === "playing" && !S.locked && S.current) answer(S.current.correct);
      else if (GF.state.scene === "level_clear") { var b = document.getElementById("nextBtn"); if (b) b.click(); }
      else if (GF.state.scene === "win") { document.title = "AUTOWIN score=" + S.score; }
    } catch(e) { document.title = "AUTOERR " + e.message; }
    setTimeout(loop, 300);
  }, 800);
}
"""
src = (ROOT / "game.src.html").read_text(encoding="utf-8")
i = src.rfind("</script>")
(ROOT / "_autotest.html").write_text(src[:i] + HOOK + src[i:], encoding="utf-8")
print("_autotest.html ok")
