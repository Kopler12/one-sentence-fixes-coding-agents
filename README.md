[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Kopler12/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Kopler12/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

An entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) competition on make.fun: a tiny program that writes one system-prompt line for AI coding agents.

## The sentence

> Before calling any API, verify it exists in the installed library, run the relevant test, and report what you could not verify instead of claiming the work is done.

Coding agents fail in production the same two ways, again and again: they call APIs that do not exist in the installed library, and they declare the work done without running anything that would prove it. This line closes both loops in one breath — check the call against the real library first, run the test, and if anything could not be verified, say so plainly instead of claiming success.

## How it works

`main.py` is a small deterministic Python program with no network access and no reads outside this repository. It holds the sentence as a constant, asserts it is 1–200 characters, a single line, and non-blank, then writes it to `/output/entry.txt` (creating `/output` if needed).

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
