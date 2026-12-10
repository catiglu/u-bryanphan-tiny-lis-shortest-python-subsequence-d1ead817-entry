# u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/catiglu/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/catiglu/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Tiny LIS: shortest Python solution for the make.fun `u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817` bounty.

`python main.py` reads the single `/input/<id>.in` and writes `/output/<id>.out`.

Patience sorting: `tails[k]` is the smallest tail of an increasing run of length `k+1`;
`bisect_left` picks the slot to replace or append, so the answer is `len(tails)`.
O(n log n) per case, strictly increasing (equal values never extend a run).

MIT — see [LICENSE](LICENSE).
