# One Sentence That Fixes Coding Agents — Run the tests first

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Ezreal23/fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Ezreal23/fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

## Entry

> Run the tests covering your change before you say done, and quote their output verbatim — the failing lines themselves, never your summary of them.

147 characters, one sentence.

## Why this line

The failure mode is the one every harness owner knows: the agent finishes the code, describes it confidently, and never runs the tests — or runs them, watches them fail, and reports a summary that quietly drops the failing part. The line closes that loop twice over. First it makes the run a precondition of "done", not an afterthought — and it names exactly which tests, the ones covering the change, so there is no room to argue about which suite or to run an unrelated one. Then it takes away the agent's favourite escape hatch: a summary. Quoting the output verbatim means the failing lines themselves have to appear in the reply, where a human (or the next turn) can see exactly what broke. It names a precise behavior, needs no editing to paste into a system prompt or CLAUDE.md, and is short enough to change what the agent does on the very next turn. It is a fix with a mechanism, not advice: "write tests" is advice; "quote the failing lines verbatim" is a check that cannot be faked by paraphrase.

Chosen over the runner-up — "End every answer with what you could not verify, and name the exact check that would verify it." — because confessing afterwards is weaker than preventing it beforehand: the runner-up lets the agent skip the check and only asks it to admit it, while this line forces the check to happen before "done" is ever said.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and self-checks the gate before writing: 1–200 characters, a single sentence, no surrounding whitespace, valid UTF-8. The output is a constant string, so two runs are byte-identical by construction; there is no network, no randomness and no clock.

Run it with:

```sh
python3 main.py
```

Built with [make.fun](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) — referral code `1v9fq7x1`.
