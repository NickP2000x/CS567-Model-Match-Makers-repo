# Analysis results used in the paper

These are the exact outputs of the analysis run behind the paper's results
(run `analysis-20261201T032114.256605Z`, December 1, 2026 UTC), made by
`scripts/analyze_csv.py` on the final study export.

| File | Contents |
|---|---|
| `condition_summary.csv` | Medians, IQRs, means and ranges by condition: completion time, adapted NASA-TLX workload, large-model choice rate, oracle agreement, model calls and tokens |
| `paired_comparisons.csv` | Override-minus-Automatic differences per participant |
| `routing_summary.csv` | Checkpoint counts, choice changes, departures from the router and oracle agreement |
| `paper_tables.tex` | LaTeX versions of the results tables |
| `results_summary.md` | All results in text form, with the analysis method |
| `data_quality_report.json` | Included sessions, sequence balance, settings and SHA-256 hashes of the input files |

The data files this run read are byte-for-byte identical to those in
[`../study-data/`](../study-data/), as the hashes in `data_quality_report.json` show
(only `manifest.json` differs, because it records the export time). To regenerate
these files, run from the repository root:

```bash
python3 scripts/analyze_csv.py --input study-data
```

The new run writes to `backend/data/analysis/`, and its files match these exactly,
except for the `manifest.json` hash in `data_quality_report.json`.
