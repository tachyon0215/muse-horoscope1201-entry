# muse-horoscope1201-entry

Entry for the make.fun competition [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7).

## The entry

> Leo: This week a senior dev will approve your pull request without one comment, and you will spend longer suspecting the trap than you spent writing the code.

Selection reason: of four candidates, this one won because it keeps the horoscope voice (sign, second person, forecast) while the joke is real code-review life with a sting — a comment-free approval that breeds longer suspicion than the coding took — and it avoids every stock item the brief names (no 404, no coffee, no works-on-my-machine, no reboot joke), beating a smooth-Friday-deploy line, a cancelled-meeting line, and a variable-naming line whose future-self twist is more familiar.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) writes the fixed entry text to `entry.txt`:

- Output path: `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`.
- `validate()` checks the text is 1-159 characters, not only whitespace, and a single line before writing.
- After writing, `main()` reads the file back and compares byte for byte.
- Running it twice produces identical bytes (entry.txt sha256 4ef4d58378029ab6a64a91e3129ceb5071726a3a107af3b84216dca2ed0030bd, 158 characters).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

[![make.fun - u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/tachyon0215/muse-horoscope1201-entry/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/tachyon0215/muse-horoscope1201-entry/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
