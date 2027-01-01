# Which handoff should we keep?

[Interactive replay](https://dmoliveira.github.io/agent-swarm-atlas/remap.html) · [Source cases](../docs/handoffs.csv) · [Scores](../docs/remap.csv) · [Python implementation](remap.py)

This follow-up uses the 2,304 [silent swap cases](HANDOFFS.md) unchanged. Each case contains the original answer, an answer after rotating rows and an answer after rotating aliases. Each is a permutation of four source fields. All three should produce the identity mapping. The study is a deterministic exercise inspired by [GraphMeta’s discussion of trusted examples](https://arxiv.org/html/2612.51150v1). It does not implement the authors’ full algorithm or use their benchmark.

## A worked repair

Suppose the original sends B to A and A to B. Test rows 0011 and 0101 arrive as 0011 and 1001. Read vertically. The received signatures are 01, 00, 10 and 11. The expected sequence is 00, 01, 10 and 11. Exchange the first two output positions to restore the intended order.

The first row leaves A and B indistinguishable, as well as C and D. To distinguish every source the second row must split both pairs. Each pair can be 01 or 10. Four of 16 second rows work. Repeating 0011 doubles the examples without adding information.

## Matched comparison

For a first row of 0011 and a [second row of 0101](https://dmoliveira.github.io/agent-swarm-atlas/remap.html?bits=0101&worker=all), each row below starts with 624 correct mappings and 1,680 wrong mappings.

| Policy | Fixed | Broken | Returned correct | Returned wrong | Held |
|---|---:|---:|---:|---:|---:|
| Keep original | 0 | 0 | 624 | 1,680 | 0 |
| Take first change | 48 | 48 | 624 | 1,680 | 0 |
| Majority vote | 0 | 0 | 624 | 1,680 | 0 |
| Select with first row | 48 | 0 | 672 | 864 | 768 |
| Select with both rows | 48 | 0 | 672 | 0 | 1,632 |
| Rewire with both rows | 1,680 | 0 | 2,304 | 0 | 0 |

- **First change** checks the row rotation before the alias rotation. It defaults to the original if neither changes. The 48 gains cancel 48 regressions.
- **Voting** counts complete mappings, breaking ties in favor of the original. Each receiver in this fixture is sensitive to at most one rewrite. The original therefore always has at least two votes. This tells us about correlated answers in the fixture, not the general value of ensembles.
- **Selection** tests the three candidates in order, returning the first match or holding the case. With distinct signatures no wrong candidate passes. Only 48 wrong originals have a correct alternative. Selection alone cannot recover the other 1,632.
- **Rewiring** may construct an answer outside the candidate set. It matches observed signatures to trusted ones, then composes the inverse with the original. Ambiguity triggers a hold even for correct originals. Perfect recovery under unique signatures follows from one-to-one stable copying and control of the test rows. Results do not extend to missing fields, conditional transformations, noisy outputs or untrusted examples.

## Replay and interpretation

Run from the repository root with Python 3.

```sh
python3 tests/check_handoffs.py
python3 tests/check_remap.py
python3 bench/remap.py
git diff --exit-code docs/remap.csv
```

The CSV contains 16 second rows × four workers × six policies. Import the second row as text to preserve leading zeros. Each score covers 576 original cases. Outcomes are mutually exclusive. Preserved plus fixed counts correct deliveries. Broken plus missed counts wrong deliveries. Held right and held wrong count withheld originals separately. The same cases recur across settings. The experiment does not estimate production frequencies, model accuracy, time or token cost.
