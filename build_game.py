#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 game.src.html 打包成两个版本：
   game.html      —— 外链资源版（本地服务 / 手机 / 隧道用，页面小）
   数形勇士.html   —— 全内联单文件（双击 / 发邮件给妹妹用）

源码里资源用 `const A = 'assets/'` 前缀 + 'sprites/xxx.png' 相对串表示，
内联时把 A 置空、把相对串整体换成 data URI。
"""
import base64, mimetypes, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "game.src.html"
ASSET_RE = re.compile(r"'((?:sprites|audio)/[A-Za-z0-9_\-]+\.(?:png|mp3))'")


def data_uri(path: pathlib.Path) -> str:
    mime, _ = mimetypes.guess_type(path.name)
    if mime is None:
        mime = "application/octet-stream"
    b = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b}"


def main() -> int:
    src = SRC.read_text(encoding="utf-8")
    (ROOT / "game.html").write_text(src, encoding="utf-8")

    refs = sorted(set(ASSET_RE.findall(src)))
    missing = [r for r in refs if not (ROOT / "assets" / r).exists()]
    if missing:
        print("缺少素材：", missing)
        return 1

    out = src.replace("const A = 'assets/'", "const A = ''")
    total = 0
    for r in refs:
        p = ROOT / "assets" / r
        total += p.stat().st_size
        out = out.replace("'" + r + "'", "'" + data_uri(p) + "'")

    dst = ROOT / "数形勇士.html"
    dst.write_text(out, encoding="utf-8")
    print(f"素材 {len(refs)} 个，原始 {total/1024:.0f} KB")
    print(f"game.html      {(ROOT/'game.html').stat().st_size/1024:.0f} KB")
    print(f"数形勇士.html   {dst.stat().st_size/1024:.0f} KB")
    if "assets/" in out:
        print("警告：内联版仍有 assets/ 引用")
    return 0


if __name__ == "__main__":
    sys.exit(main())
