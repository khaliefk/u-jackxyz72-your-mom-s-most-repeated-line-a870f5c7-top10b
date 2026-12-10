# Your Mom's Most Repeated Line

[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/khaliefk/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7-top10b/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/khaliefk/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7-top10b/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Every school night, the same audit at the sink. The lunch box, the blue lid, the spoon, counted one by one, because her Tupperware is counted nightly and one missing piece earns tomorrow's lunch a banana-leaf wrap. In Indonesian, the way she actually says it: "Kotak bekalnya mana? Tutup birunya mana? Sendoknya mana? Ibu hitung tiap malam ya, Tupperware Ibu kurang satu saja, besok bekalmu Ibu bungkus daun pisang!"

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the line against the bounty gate (UTF-8, 1-200 characters, one line, no control characters), then writes it out. If `/output` is not writable, it falls back to `entry.txt` in the current folder. The output is deterministic: every run writes the same bytes.
