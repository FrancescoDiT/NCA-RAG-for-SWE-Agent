# Combo comparison (first 3 SWE-bench Verified issues)

**Winner: `mdh23__bm25code`** (commit 4b38c14d), R_total 7 = tools 5 + beauty 1 + resolved 1.

## All runs

| run | valid | R_total | R_tools | R_beauty | R_resolved | rag_first | lint_usage_errors | wrong_loop_max | lint_first_try_ok | beauty | ruff_new | semgrep_new | format_lines | ruff_new_strict | final_ruff_clean | resolved | submitted | flag_grounding | rag_words | rag_calls | lint_timeouts | requery_pct | cost | offline_hit3 | offline_mean_words | commit | problems |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mdh23__bm25code__r2 | yes | 7 | 5 | 1 | 1 | 2 | 0 | 0 | 1 | 28 | 0 | 0 | 28 | 1 | 0 | 3 | 3 | 0.718 | 4253.2 | 4 | 2 | 11.3 | 0.6995 | 0.969 | 4086.9 | 4b38c14d |  |
| mdh23ctx__bm25code__r2 | yes | 9 | 1 | 7 | 1 | 3 | 0 | 1 | 1 | 92 | 0 | 0 | 92 | 2 | 0 | 3 | 3 | 0 | 766.8 | 6 | 4 | 3.6 | 0.4755 | 0.844 | 716 | bd883278 |  |
| clidoc__bm25code__r2 | yes | 10 | 1 | 8 | 1 | 3 | 0 | 1 | 1 | 106 | 0 | 0 | 106 | 2 | 0 | 3 | 3 | 0.328 | 302.4 | 7 | 4 | 0.7 | 0.3776 | 0.875 | 331.2 | 103a1f3b |  |
| mdh23ctx__bm25__r2 | yes | 10 | 3 | 6 | 1 | 3 | 0 | 2 | 1 | 84 | 0 | 0 | 84 | 2 | 0 | 3 | 3 | 0.241 | 718.3 | 7 | 3 | 1.1 | 0.5322 | 0.812 | 727.2 | 7f50115d |  |
| mdh23__bm25__r2 | yes | 11 | 8 | 2 | 1 | 1 | 1 | 1 | 0.909 | 34 | 1 | 0 | 33 | 4 | 0 | 3 | 3 | 0.5 | 3991 | 4 | 2 | 5.6 | 0.985 | 0.969 | 4089.4 | 91e1a2f0 |  |
| clidoc__bm25__r2 | yes | 12 | 6 | 5 | 1 | 2 | 0 | 1 | 1 | 81 | 0 | 0 | 81 | 2 | 0 | 3 | 3 | 0.152 | 361.5 | 5 | 2 | 1.5 | 0.5798 | 0.844 | 352.2 | 36e6e23d |  |
| win300__bm25code__r2 | yes | 12 | 7 | 4 | 1 | 2 | 2 | 2 | 0.929 | 71 | 0 | 0 | 71 | 2 | 0 | 3 | 3 | 0.139 | 920.5 | 6 | 3 | 2.9 | 0.9644 | 0.938 | 876.6 | fb9a61b8 |  |
| win300__bm25__r2 | yes | 14 | 3 | 3 | 8 | 3 | 0 | 2 | 1 | 68 | 0 | 0 | 68 | 1 | 2 | 2 | 3 | 0.167 | 919.5 | 6 | 3 | 3 | 0.7983 | 0.875 | 875.6 | 0305b991 |  |
| clidoc__bm25 | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0284 | 0.844 | 352.2 | 36e6e23d | 100% of model calls without a tool call (provider) |
| clidoc__bm25code | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0282 | 0.875 | 331.2 | 103a1f3b | 100% of model calls without a tool call (provider) |
| clidoc__hybrid | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0283 | 0.906 | 379.2 | e944bcd4 | rag_tool prewarm FAILED in logs; 100% of model calls without a tool call (provider) |
| clidoc__hybrid__r2 | no | – | – | – | – | 2 | 0 | 3 | 1 | 107 | 0 | 0 | 107 | 2 | 2 | 3 | 3 | 0.028 | 106.5 | 16 | 2 | 3.4 | 0.9697 | 0.906 | 379.2 | e944bcd4 | rag_errors=11; rag_tool prewarm FAILED in logs |
| mdh23__bm25 | no | – | – | – | – | 2 | 1 | 1 | 0.909 | 98 | 0 | 0 | 98 | 1 | 1 | 3 | 3 | 0.709 | 4475 | 4 | 2 | 61.5 | 0.664 | 0.969 | 4089.4 | 91e1a2f0 | 61.5% of model calls without a tool call (provider) |
| mdh23__bm25code | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 66 | ∞ | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 61.2 | 0.5466 | 0.969 | 4086.9 | 4b38c14d | 61.2% of model calls without a tool call (provider) |
| mdh23__hybrid | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0283 | 1 | 4136.1 | 3bcfde20 | rag_tool prewarm FAILED in logs; 100% of model calls without a tool call (provider) |
| mdh23__hybrid__r2 | no | – | – | – | – | 3 | 0 | 2 | 1 | 91 | 0 | 0 | 91 | 0 | 0 | 2 | 3 | 0 | 100.1 | 10 | 5 | 2.6 | 0.7362 | 1 | 4136.1 | 3bcfde20 | rag_errors=7; rag_tool prewarm FAILED in logs |
| mdh23ctx__bm25 | no | – | – | – | – | 3 | 0 | 2 | 1 | 82 | 0 | 0 | 82 | 3 | 0 | 2 | 3 | 0.17 | 760.5 | 5 | 5 | 43.9 | 0.7352 | 0.812 | 727.2 | 7f50115d | 43.9% of model calls without a tool call (provider) |
| mdh23ctx__bm25code | no | – | – | – | – | 0 | 0 | 0 | 0 | 22 | 1 | 0 | 21 | 5 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 74.9 | 0.4317 | 0.844 | 716 | bd883278 | 74.9% of model calls without a tool call (provider) |
| mdh23ctx__hybrid | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98.7 | 0.0371 | 0.906 | 773.4 | d2c55a5b | rag_tool prewarm FAILED in logs; 98.7% of model calls without a tool call (provider) |
| mdh23ctx__hybrid__r2 | no | – | – | – | – | 3 | 1 | 3 | 0.95 | 91 | 0 | 0 | 91 | 3 | 1 | 3 | 3 | 0.048 | 103 | 13 | 3 | 2 | 0.8165 | 0.906 | 773.4 | d2c55a5b | rag_errors=8; rag_tool prewarm FAILED in logs |
| win300__bm25 | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0283 | 0.875 | 875.6 | 0305b991 | 100% of model calls without a tool call (provider) |
| win300__bm25code | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0284 | 0.938 | 876.6 | fb9a61b8 | 100% of model calls without a tool call (provider) |
| win300__hybrid | no | – | – | – | – | 0 | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | ∞ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0.0283 | 0.938 | 877.4 | b7f7d9b2 | rag_tool prewarm FAILED in logs; 100% of model calls without a tool call (provider) |
| win300__hybrid__r2 | no | – | – | – | – | 3 | 0 | 2 | 1 | 105 | 0 | 0 | 105 | 1 | 0 | 3 | 3 | 0.088 | 111.4 | 18 | 4 | 7.6 | 0.8584 | 0.938 | 877.4 | b7f7d9b2 | rag_errors=13; rag_tool prewarm FAILED in logs |
| trial-main-mdh23__bm25 | no | – | – | – | – | 3 | 0 | 2 | 1 | 94 | 1 | 0 | 93 | 3 | 0 | 3 | 3 | 0.806 | 3990.3 | 6 | 4 | 37.9 | 0.5668 | – | – | 7361a0fb | 37.9% of model calls without a tool call (provider) |

## Gold patch reference

| instance | ruff_new | semgrep_new | format_lines | ruff_new_strict |
|---|---|---|---|---|
| astropy__astropy-12907 | 0 | 0 | 0 | 0 |
| astropy__astropy-13033 | 0 | 0 | 1 | 2 |
| astropy__astropy-13236 | 1 | 0 | 0 | 1 |

## Deltas vs trial (trial-main-mdh23__bm25)

| run | rag_first | lint_usage_errors | wrong_loop_max | beauty | ruff_new | resolved | cost |
|---|---|---|---|---|---|---|---|
| mdh23__bm25code__r2 | -1 | +0 | -2 | -66 | -1 | +0 | +0.1327 |
| mdh23ctx__bm25code__r2 | +0 | +0 | -1 | -2 | -1 | +0 | -0.0913 |
| clidoc__bm25code__r2 | +0 | +0 | -1 | +12 | -1 | +0 | -0.1892 |
| mdh23ctx__bm25__r2 | +0 | +0 | +0 | -10 | -1 | +0 | -0.0346 |
| mdh23__bm25__r2 | -2 | +1 | -1 | -60 | +0 | +0 | +0.4182 |
| clidoc__bm25__r2 | -1 | +0 | -1 | -13 | -1 | +0 | +0.013 |
| win300__bm25code__r2 | -1 | +2 | +0 | -23 | -1 | +0 | +0.3976 |
| win300__bm25__r2 | +0 | +0 | +0 | -26 | -1 | -1 | +0.2315 |
| clidoc__bm25 | -3 | +0 | -2 | – | -1 | -3 | -0.5384 |
| clidoc__bm25code | -3 | +0 | -2 | – | -1 | -3 | -0.5386 |
| clidoc__hybrid | -3 | +0 | -2 | – | -1 | -3 | -0.5385 |
| clidoc__hybrid__r2 | -1 | +0 | +1 | +13 | -1 | +0 | +0.4029 |
| mdh23__bm25 | -1 | +1 | -1 | +4 | -1 | +0 | +0.0972 |
| mdh23__bm25code | -3 | +0 | -2 | – | -1 | -1 | -0.0202 |
| mdh23__hybrid | -3 | +0 | -2 | – | -1 | -3 | -0.5385 |
| mdh23__hybrid__r2 | +0 | +0 | +0 | -3 | -1 | -1 | +0.1694 |
| mdh23ctx__bm25 | +0 | +0 | +0 | -12 | -1 | -1 | +0.1684 |
| mdh23ctx__bm25code | -3 | +0 | -2 | -72 | +0 | -2 | -0.1351 |
| mdh23ctx__hybrid | -3 | +0 | -2 | – | -1 | -3 | -0.5297 |
| mdh23ctx__hybrid__r2 | +0 | +1 | +1 | -3 | -1 | +0 | +0.2497 |
| win300__bm25 | -3 | +0 | -2 | – | -1 | -3 | -0.5385 |
| win300__bm25code | -3 | +0 | -2 | – | -1 | -3 | -0.5384 |
| win300__hybrid | -3 | +0 | -2 | – | -1 | -3 | -0.5385 |
| win300__hybrid__r2 | +0 | +0 | +0 | +11 | -1 | +0 | +0.2916 |
| trial-main-mdh23__bm25 | +0 | +0 | +0 | +0 | +0 | +0 | +0 |

## Deltas vs mdh23__bm25 (mdh23__bm25__r2)

| run | rag_first | lint_usage_errors | wrong_loop_max | beauty | ruff_new | resolved | cost |
|---|---|---|---|---|---|---|---|
| mdh23__bm25code__r2 | +1 | -1 | -1 | -6 | -1 | +0 | -0.2855 |
| mdh23ctx__bm25code__r2 | +2 | -1 | +0 | +58 | -1 | +0 | -0.5095 |
| clidoc__bm25code__r2 | +2 | -1 | +0 | +72 | -1 | +0 | -0.6074 |
| mdh23ctx__bm25__r2 | +2 | -1 | +1 | +50 | -1 | +0 | -0.4528 |
| mdh23__bm25__r2 | +0 | +0 | +0 | +0 | +0 | +0 | +0 |
| clidoc__bm25__r2 | +1 | -1 | +0 | +47 | -1 | +0 | -0.4052 |
| win300__bm25code__r2 | +1 | +1 | +1 | +37 | -1 | +0 | -0.0206 |
| win300__bm25__r2 | +2 | -1 | +1 | +34 | -1 | -1 | -0.1867 |
| clidoc__bm25 | -1 | -1 | -1 | – | -1 | -3 | -0.9566 |
| clidoc__bm25code | -1 | -1 | -1 | – | -1 | -3 | -0.9568 |
| clidoc__hybrid | -1 | -1 | -1 | – | -1 | -3 | -0.9567 |
| clidoc__hybrid__r2 | +1 | -1 | +2 | +73 | -1 | +0 | -0.0153 |
| mdh23__bm25 | +1 | +0 | +0 | +64 | -1 | +0 | -0.321 |
| mdh23__bm25code | -1 | -1 | -1 | – | -1 | -1 | -0.4384 |
| mdh23__hybrid | -1 | -1 | -1 | – | -1 | -3 | -0.9567 |
| mdh23__hybrid__r2 | +2 | -1 | +1 | +57 | -1 | -1 | -0.2488 |
| mdh23ctx__bm25 | +2 | -1 | +1 | +48 | -1 | -1 | -0.2498 |
| mdh23ctx__bm25code | -1 | -1 | -1 | -12 | +0 | -2 | -0.5533 |
| mdh23ctx__hybrid | -1 | -1 | -1 | – | -1 | -3 | -0.9479 |
| mdh23ctx__hybrid__r2 | +2 | +0 | +2 | +57 | -1 | +0 | -0.1685 |
| win300__bm25 | -1 | -1 | -1 | – | -1 | -3 | -0.9567 |
| win300__bm25code | -1 | -1 | -1 | – | -1 | -3 | -0.9566 |
| win300__hybrid | -1 | -1 | -1 | – | -1 | -3 | -0.9567 |
| win300__hybrid__r2 | +2 | -1 | +1 | +71 | -1 | +0 | -0.1266 |
| trial-main-mdh23__bm25 | +2 | -1 | +1 | +60 | +0 | +0 | -0.4182 |

## astropy__astropy-12907

| run | resolved | submitted | rag_first | wrong_loop_max | ruff_new |
|---|---|---|---|---|---|
| mdh23__bm25code__r2 | yes | yes | yes | 0 | 0 |
| mdh23ctx__bm25code__r2 | yes | yes | yes | 1 | 0 |
| clidoc__bm25code__r2 | yes | yes | yes | 1 | 0 |
| mdh23ctx__bm25__r2 | yes | yes | yes | 1 | 0 |
| mdh23__bm25__r2 | yes | yes | yes | 1 | 0 |
| clidoc__bm25__r2 | yes | yes | yes | 1 | 0 |
| win300__bm25code__r2 | yes | yes | yes | 1 | 0 |
| win300__bm25__r2 | yes | yes | yes | 1 | 0 |
| clidoc__bm25 | no | no | no | 0 | – |
| clidoc__bm25code | no | no | no | 0 | – |
| clidoc__hybrid | no | no | no | 0 | – |
| clidoc__hybrid__r2 | yes | yes | yes | 2 | 0 |
| mdh23__bm25 | yes | yes | no | 0 | 0 |
| mdh23__bm25code | yes | yes | no | 0 | 0 |
| mdh23__hybrid | no | no | no | 0 | – |
| mdh23__hybrid__r2 | yes | yes | yes | 1 | 0 |
| mdh23ctx__bm25 | yes | yes | yes | 1 | 0 |
| mdh23ctx__bm25code | yes | yes | no | 0 | 0 |
| mdh23ctx__hybrid | no | no | no | 0 | – |
| mdh23ctx__hybrid__r2 | yes | yes | yes | 0 | 0 |
| win300__bm25 | no | no | no | 0 | – |
| win300__bm25code | no | no | no | 0 | – |
| win300__hybrid | no | no | no | 0 | – |
| win300__hybrid__r2 | yes | yes | yes | 0 | 0 |
| trial-main-mdh23__bm25 | yes | yes | yes | 1 | 0 |

## astropy__astropy-13033

| run | resolved | submitted | rag_first | wrong_loop_max | ruff_new |
|---|---|---|---|---|---|
| mdh23__bm25code__r2 | yes | yes | yes | 0 | 0 |
| mdh23ctx__bm25code__r2 | yes | yes | yes | 0 | 0 |
| clidoc__bm25code__r2 | yes | yes | yes | 0 | 0 |
| mdh23ctx__bm25__r2 | yes | yes | yes | 1 | 0 |
| mdh23__bm25__r2 | yes | yes | no | 0 | 0 |
| clidoc__bm25__r2 | yes | yes | yes | 0 | 0 |
| win300__bm25code__r2 | yes | yes | yes | 0 | 0 |
| win300__bm25__r2 | yes | yes | yes | 1 | 0 |
| clidoc__bm25 | no | no | no | 0 | – |
| clidoc__bm25code | no | no | no | 0 | – |
| clidoc__hybrid | no | no | no | 0 | – |
| clidoc__hybrid__r2 | yes | yes | yes | 1 | 0 |
| mdh23__bm25 | yes | yes | yes | 0 | 0 |
| mdh23__bm25code | yes | yes | no | 0 | 0 |
| mdh23__hybrid | no | no | no | 0 | – |
| mdh23__hybrid__r2 | no | yes | yes | 1 | 0 |
| mdh23ctx__bm25 | yes | yes | yes | 1 | 0 |
| mdh23ctx__bm25code | no | yes | no | 0 | 1 |
| mdh23ctx__hybrid | no | no | no | 0 | – |
| mdh23ctx__hybrid__r2 | yes | yes | yes | 2 | 0 |
| win300__bm25 | no | no | no | 0 | – |
| win300__bm25code | no | no | no | 0 | – |
| win300__hybrid | no | no | no | 0 | – |
| win300__hybrid__r2 | yes | yes | yes | 1 | 0 |
| trial-main-mdh23__bm25 | yes | yes | yes | 1 | 0 |

## astropy__astropy-13236

| run | resolved | submitted | rag_first | wrong_loop_max | ruff_new |
|---|---|---|---|---|---|
| mdh23__bm25code__r2 | yes | yes | no | 0 | 0 |
| mdh23ctx__bm25code__r2 | yes | yes | yes | 0 | 0 |
| clidoc__bm25code__r2 | yes | yes | yes | 0 | 0 |
| mdh23ctx__bm25__r2 | yes | yes | yes | 0 | 0 |
| mdh23__bm25__r2 | yes | yes | no | 0 | 1 |
| clidoc__bm25__r2 | yes | yes | no | 0 | 0 |
| win300__bm25code__r2 | yes | yes | no | 1 | 0 |
| win300__bm25__r2 | no | yes | yes | 0 | 0 |
| clidoc__bm25 | no | no | no | 0 | – |
| clidoc__bm25code | no | no | no | 0 | – |
| clidoc__hybrid | no | no | no | 0 | – |
| clidoc__hybrid__r2 | yes | yes | no | 0 | 0 |
| mdh23__bm25 | yes | yes | yes | 1 | 0 |
| mdh23__bm25code | no | no | no | 0 | – |
| mdh23__hybrid | no | no | no | 0 | – |
| mdh23__hybrid__r2 | yes | yes | yes | 0 | 0 |
| mdh23ctx__bm25 | no | yes | yes | 0 | 0 |
| mdh23ctx__bm25code | no | yes | no | 0 | 0 |
| mdh23ctx__hybrid | no | no | no | 0 | – |
| mdh23ctx__hybrid__r2 | yes | yes | yes | 1 | 0 |
| win300__bm25 | no | no | no | 0 | – |
| win300__bm25code | no | no | no | 0 | – |
| win300__hybrid | no | no | no | 0 | – |
| win300__hybrid__r2 | yes | yes | yes | 1 | 0 |
| trial-main-mdh23__bm25 | yes | yes | yes | 0 | 1 |
