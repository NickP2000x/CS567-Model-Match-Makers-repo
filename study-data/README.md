# Study data (anonymized)

The final data from the Fall 2026 study: 12 participants, each completing one
Automatic and one Override task in November 2026. It is a `--study-only` CSV export
of the study database, so development and test sessions are left out. Oracle results
are included.

**Anonymization:** participants appear only as `P01`–`P12`. The `prolific_id` column
holds the numbers 1–12, not real Prolific IDs. There are no names, email addresses,
IP addresses or device details. Free text (chat messages and optional feedback) was
checked and contains no identifying information. Demographics are age, gender and
prior LLM use only. Consent was given through the class data collection form.

**Files:** `data_dictionary.json` describes every column, its units and how the
files join. `manifest.json` lists row counts and the filters used.

**Reproduce the paper's results** from the repository root:

```bash
python3 scripts/analyze_csv.py --input study-data
```

See [Reproduce the paper's results](../README.md#5-reproduce-the-papers-results) for
what each output contains. Do not edit these files: the analysis checks them against
`manifest.json`.
