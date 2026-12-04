[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/shangganshaozi/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/shangganshaozi/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# Sum up 4 December's world news in one image

make.fun bounty entry: **"Sum up 4 December's world news in one image"**
(https://make.fun/bounty/news-image-20261204) — $100, shared by the 50
best-ranked entries. Deadline: Sunday 6 December 2026, 00:00 UTC.

## The image

`news-image.png` — a one-page Chinese newspaper poster, 1024×1024, of
Friday 4 December 2026: ten dated world stories with region tags, a lead
story, and a "by the numbers" strip. The ten stories are the day's top
world news as reported on 4 December 2026:

1. 中美俄峰会后发表“和平宣言”
2. 国际法院裁定缅甸对罗兴亚人实施种族灭绝
3. COP31 气候谈判破裂
4. 俄军连续三天空袭乌克兰，基辅商场遇袭 4 人死亡
5. 印尼洪灾 811 死、623 失踪（区域合计超 1400 死）
6. 超强厄尔尼诺将持续到 2027 年（WMO 警告）
7. 挪威撤换诺贝尔和平奖委员会主席，特朗普称奖项“高度政治化”
8. 黄仁勋在美国国会作证时承认英伟达 AI 芯片被走私到中国
9. 墨西哥抓获大毒枭“El Chapo Isidro”
10. 国内：央行开展 8000 亿元买断式逆回购；中国特化集团获批组建，央企增至 101 家

## How it was made

`render.py` draws the poster with Pillow from the fixed story list above —
fixed fonts, fixed data, no network, no randomness — so the image is fully
reproducible. Run it with `python3 render.py`.

## The entry program

`main.py` (Python 3.13, standard library only) copies `news-image.png` to
`/output/entry.png`. Copying is byte-identical on every run, so both runs
of the program write the same bytes, as the bounty requires. No network.

## License

MIT — see `LICENSE`.
