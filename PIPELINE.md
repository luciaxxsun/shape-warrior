项目: 数形勇士（几何 × 微积分 10 关闯关游戏）
阶段: 4 已发布（阶段 2 灰盒审未做；阶段 3 试玩中）
开始: 2026-12-06
试玩: 12/06 🔄 玩家试玩中（用户要求先上线，未等 3 天）
发布: https://luciaxxsun.github.io/shape-warrior/
仓库: https://github.com/luciaxxsun/shape-warrior

验收记录
- forge_playtest（随机探索，60s）：PLAYABLE，fps 平均 59.9，level_start 4 / answer 15 / death 3，
  唯一 issue 是 design「possibly too hard」——随机猜 4 选项的机器人必然如此，不修。
- forge_playtest（自动答对副本，100s）：SOLID，0 issue，
  level_start 12 / answer 69 / level_clear 11 / win 2，证明 10 关 → 通关链路完整。

结构与命令
- game.src.html  源码（CSS + Canvas + 原生 JS，无依赖）
- build_game.py  打包 → game.html（外链资源 76 KB）+ 数形勇士.html（全内联 835 KB）
- _shots.py      一次性截图页（?lv=N 钩子，localhost:8770）
- make_autotest.py  自动答对副本（验证通关链路）
- 本地预览：cd 本目录 && python -m http.server 8770 --bind 127.0.0.1 → /game.html
- 发布：git add -A && git commit && git push（Pages 30~60 秒重建）

待办
- 真机手机（390×844）触摸验证
- Ryan 试玩反馈：难度曲线、第 8~10 关微积分是否太超前
- 若反馈「太难」：把第 9、10 关下移，或给挑战档加提示按钮
