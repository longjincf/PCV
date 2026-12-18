# PCV · Per-Case Verification

**[Open the interactive timeline ↗](https://longjincf.github.io/PCV/)** · [GapToCUDA public overview](https://longjincf.github.io/PCV/gtc/)

The timeline opens in English. Select **中文** in the top navigation to switch to Simplified Chinese. No installation or sign-in is required.

[在线浏览 PCV 时间线](https://longjincf.github.io/PCV/)　首页默认显示英文，点击右上角的 **中文** 即可切换。GapToCUDA 链接只打开项目公开概览。

PCV is a companion archive for a study of cross-backend LLM inference verification. Select a square in the matrix to inspect one package, filter verdict changes, or compare measurements.

## Offline viewing

[Download the repository](https://github.com/longjincf/PCV/archive/refs/heads/main.zip), extract it and open `timeline/index.html` in a browser. Keep the timeline directory together for offline navigation between languages and projects.

## Reproducing the archived checks

For the exact original supplement, use [v1.0](https://github.com/longjincf/PCV/tree/v1.0). The CSV files and verification script on this branch match that release.

Run python check.py with Python 3.8 or later. No network connection, GPU, third-party package, or private repository is needed. Keep the CSV files in their original order.

## Verdicts and retrospective comparison (RQ1)

Each row of verdicts.csv represents an archived package. E8 includes 48 unmodified runs and eight each of execution, missing-artifact and identity-binding challenges. A4 includes 48 holdout runs. Repeated runs and derived challenges share a parent identifier within a batch and are dependent.

B2 applies strict native checks. P0 is the original PCV verdict. G adds two checks to B2. Gplus_archive is the recorded result of the more extensive stage and digest audit. A pass alone permits automatic release.

The one-based row number in audit.csv identifies the corresponding data row in verdicts.csv. The missing-file count was derived by checking each listed path against the archived files. The conflict indicator compares the requested executable digest with the digest declared in the binding record. If either check fails, G rejects the package. Otherwise it retains B2. This permits replay of G without supplying executable files, paths, or identifying digests. The checks do not establish the integrity of the original binding itself.

## Other measurements

- loss.csv gives the scored-token count and paired mean loss difference per chunk (build B minus A). All chunks have equal weight. It reproduces the point estimate in RQ3, not the resampling interval.
- trace-counts.csv gives recorded kernel activity counts for eight CUDA traces, grouped by offload level. Summation does not re-establish event attribution.
- timing.csv records the order and elapsed seconds of each pair. A denotes quiet logging with B2 and B denotes detailed logging with PCV. Added bytes are the difference in native and binding record sizes combined. The script reports the mean paired time difference and median added bytes in Appendix A.

These extracts do not regenerate native verdicts, independently validate reference assessments, reproduce confidence intervals, or rerun hardware experiments. Private logs, model weights, corpora, and identifying metadata are omitted.
