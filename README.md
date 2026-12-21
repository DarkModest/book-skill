# book-skill

Books converted into agent skills with [book-to-skill](https://github.com/virgiliojr94/book-to-skill). Each book lives in its own folder as a self-contained skill (SKILL.md + chapters/ + glossary / patterns / cheatsheet).

## Skills

| Folder | Source book |
|---|---|
| [ai-a-modern-approach](ai-a-modern-approach/) | 《人工智能：现代方法（第4版）》 (Artificial Intelligence: A Modern Approach, 4th ed.) — Stuart Russell & Peter Norvig |
| [basic-accounting](basic-accounting/) | 《基础会计（原初级会计学）（第11版·立体化数字教材版）》 (Basic Accounting, 11th ed.) — 朱小平、秦玉熙、袁蓉丽 |
| [math/linear-algebra](math/linear-algebra/) | 《线性代数及其应用（原书第6版）》 (Linear Algebra and Its Applications, 6th ed.) — David C. Lay, Steven R. Lay & Judi J. McDonald |
| [math/princeton-calculus](math/princeton-calculus/) | 《普林斯顿微积分读本（第2版）》 (The Calculus Lifesaver) — Adrian Banner |
| [math/tongji-calculus](math/tongji-calculus/) | 《高等数学（第八版）上、下册》 (Higher Mathematics, 8th ed.) — 同济大学数学科学学院 |
| [jingshui-2008-perspective](jingshui-2008-perspective/) | 静水2008 · 思维操作系统 — 知乎投资博主人物Skill（222篇回答/专栏蒸馏，非书籍；由女娲·Skill造人术生成，2026-11-15 增量更新） |
| [lidaxiao](lidaxiao/) | 《李大霄投资战略（第三版）》 — 李大霄（经济日报出版社, 2025；扫描版OCR，五部分提炼；支持按原书印刷页码查询 OCR 原文 pages/） |
| [big-debt-crises](big-debt-crises/) | 《债务危机》(Big Debt Crises) — 瑞·达利欧（Ray Dalio）；epub 文本提取（525 张图未提取），已对照原文审计 |

## Install

```bash
npx skills add https://github.com/DarkModest/book-skill --skill ai-a-modern-approach
npx skills add https://github.com/DarkModest/book-skill --skill basic-accounting
npx skills add https://github.com/DarkModest/book-skill --skill linear-algebra
npx skills add https://github.com/DarkModest/book-skill --skill princeton-calculus
npx skills add https://github.com/DarkModest/book-skill --skill tongji-calculus
npx skills add https://github.com/DarkModest/book-skill --skill jingshui-2008-perspective
npx skills add https://github.com/DarkModest/book-skill --skill lidaxiao
```

Note: all content is synthesized chapter summaries and study aids, not the original book text.
