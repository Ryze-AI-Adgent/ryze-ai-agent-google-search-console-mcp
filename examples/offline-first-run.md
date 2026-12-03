# Local first-run transcript

From the `skills/gsc-cannibalization` folder with Python 3.11. CSV data is synthetic.

```text
> python first_run.py sample.csv
Search Console URL split candidates
running shoes | /collections/running | /guides/running | 12 clicks / 100 impressions | 8 clicks / 40 impressions | query rows: 150 impressions
[exit 0]

> python first_run.py counterexample.csv
Input error: clicks exceed impressions for /collections/running
[exit 2]
```
