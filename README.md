# Trend Alpha — research starter v0.1.0

Can measurable growth in Chinese product activity predict subsequent product adoption in Lebanon before the local market becomes crowded? We test, rather than assume, that it can.

## Run on Windows (PowerShell) or macOS/Linux

Requires Python 3.10+; no third-party packages, keys or paid services. From this folder:

```powershell
python -m unittest discover -s tests -v
python trend_alpha.py freeze examples/demo_candidates.csv demo_registry.json --demo
python trend_alpha.py evaluate demo_registry.json examples/demo_outcomes.csv
```

The example is **synthetic**. It illustrates the process, not real predictions. Use `python3` or `py` if your system uses that executable. A second freeze to the same output path deliberately fails; choose a different file for another demo.

## Live experiment

1. Read `PROTOCOL.md`. Start with the 10 unvalidated search ideas in `examples/seed_ideas.csv` to check feasibility, not to claim trend status.
2. Establish one authorized Chinese source with comparable weekly counts and one fixed Lebanon seller panel. Record source permissions, date, filters and evidence. A lifetime listing sales badge is not two weekly counts. Do not invent missing values or treat inaccessible listings as zero.
3. Create the `private/` folder if needed, then create a private copy of `examples/live_candidates_template.csv`. Build a universe of 100 unique unbranded products using the predetermined collection rule. Fill in all fields, preserve evidence and use UTC date. No data scraping that violates source terms or bypasses access restrictions.
4. Run `python trend_alpha.py freeze private/candidates.csv private/registry.json`. Publish the printed SHA-256, date and protocol version in a public dated record if desired; never publish confidential source rows. The hash proves consistency against a prior commitment, not independent timestamping or evidence authenticity. Keep the original registry unchanged.
5. On the due date, record the same seller panel counts for the selected products (ideally all 100). Copy the outcome template into `private/outcomes.csv` and run `python trend_alpha.py evaluate private/registry.json private/outcomes.csv`.
6. Report results including missing observations, overlapping selections, misses and baseline performance. Separately assess actual demand and margin before buying inventory.

## What is and is not included

- Included: candidate CSV validation, deterministic scoring, baseline selection, hashed prediction registry, 30-day outcome evaluator, tests and source feasibility notes.
- Not included: live connectors, verified products, real trend forecasts, dashboard, automated collection, commercial sourcing, or a statistically validated edge.
- `private/` is excluded from version control. Keep customer data, credentials, supplier terms and non-public data out of GitHub. Evidence references may point to privately stored permitted snapshots. Publish aggregated results only where permitted.
- Proposed public project: research methodology, code, synthetic examples and connector interfaces. Private business: supplier relationships, permitted private data, costs, and commercial opportunities.

Before making a public repository, select an open-source license (MIT is proposed, subject to owner approval), verify the project name, and review every file for private data. No license has been applied yet.
