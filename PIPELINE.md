项目: 数形勇士（几何 × 微积分 10 关闯关游戏）
阶段: 4 已发布（阶段 2 灰盒审未做；阶段 3 试玩中）
开始: 2026-12-06
试玩: 12/07 招式成长线上线，等 Ryan 反馈难度曲线
发布: https://luciaxxsun.github.io/shape-warrior/
仓库: https://github.com/luciaxxsun/shape-warrior

核心机制
- 每关 6 题，看 canvas 图形选答案；答对出剑，答错扣心，心归零本关重来
- 10 个招式逐关解锁（识形之眼 / 绕行之环 / 割补之手 / 圆周之律 / 弦图之矢 /
  容积之匙 / 坡度之尺 / 切线之刃 / 积分之手 / 数形合一），存 localStorage 'sx_sk'
- 关卡介绍页写「本关解锁 X」+「要用到：前面某几招」，NEEDS 表在 game.src.html 里
- 招式图鉴：右上角 ✦ 或 Esc 打开，画每招的图解；老存档按 maxLevel 补发招式
- 三档难度：轻松 3 选项 5 心 / 标准 4 选项 4 心 / 挑战 4 选项 3 心

验收记录
- forge_playtest（随机探索，60s）：PLAYABLE，fps 59.9，唯一 issue 是猜题机必然「too hard」，不修
- forge_playtest（自动答对副本，100s，招式上线前）：SOLID，level_start 12 / answer 69 / level_clear 11 / win 2
- forge_playtest（自动答对副本，120s，招式上线后）：SOLID，0 issue，
  level_start 14 / answer 81 / level_clear 13 / win 4，fps 平均 59.9
- 视觉检查：关卡介绍（本关解锁/要用到）、招式图鉴 4 页（割补之手/弦图之矢/积分之手/数形合一）

结构与命令
- game.src.html  源码（CSS + Canvas + 原生 JS，无依赖）；SKILLS 数组 + NEEDS 表 + 图鉴面板
- build_game.py  打包 → game.html（外链 88 KB）+ 数形勇士.html（全内联 847 KB）
- _shots.py      一次性截图页，支持 ?lv=N / ?intro=N / ?sk=N（localhost:8770）
- make_autotest.py  自动答对副本（验证通关链路）
- 本地预览：cd 本目录 && python -m http.server 8770 --bind 127.0.0.1 → /game.html
- 发布：git add -A && git commit && git push（Pages 30~60 秒重建）

待办
- 真机手机（390×844）触摸验证
- Ryan 试玩反馈：难度曲线、第 8~10 关微积分是否太超前、招式有没有看懂
- 若反馈「太难」：把第 9、10 关下移，或给挑战档加提示按钮
