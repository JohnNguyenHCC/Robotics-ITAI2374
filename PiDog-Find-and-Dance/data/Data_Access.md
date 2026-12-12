# Data access and provenance

## Included data

The committed CSV files are small manual transcriptions of aggregate results reported in John's *PiDog Find-and-Dance Plan*, dated November 16, 2026 with updates through November 18. No download or account is required to run the included analysis.

| File | Source | Scope |
| --- | --- | --- |
| `search_trials.csv` | PDF p. 9 | Four simulated starting positions, one run each, across models/decision styles |
| `recovery_trials.csv` | PDF pp. 12-13 | Standalone recovery comparison and separate integrated search-loop comparison; 480 trials per condition |
| `decision_accuracy.csv` | PDF p. 10 | Reported accuracy percentages for choice output formats; missing values preserved |

The same source reports 23/24 option-A selections and 189/189 valid actions. These are separate experiments and are not combined with search success rates. Original raw logs, seeds, trial identifiers, model configurations, confidence intervals, recordings, source code, and experiment harnesses are unavailable in this package. The CSV data therefore support arithmetic and visualization, not independent reproduction of the experiments.

## Definitions

- `successes`: count reported as finding the target in the particular experiment.
- `false_found`: count of false "Found you" claims as reported. The source does not establish event-level overlap with success counts, so do not add these into a single outcome total.
- `attempts`: trial count stated in the source.
- `reported_accuracy_pct`: source percentage, not recomputed from unavailable raw labels.
- Blank values mean not reported or not run, never zero.
- Separate experiment IDs prevent similar-looking standalone and integrated results being merged.

## Excluded assets

No camera images, student voices, personal network addresses, cloud keys, music, raw recordings, or model weights are included. The full writeup is supplied separately by John and is not redistributed in this draft. A reader can inspect the transcribed counts but will need John's source document to audit the original passages.

## External components of the original project

The writeup names SunFounder PiDog software, Ollama-hosted local models, Deepgram services, Vosk, and espeak. Installing or using these requires their own packages, models, accounts or licenses as applicable. No exact runtime dependency versions can be recovered from the PDF alone. The root `requirements.txt` covers only the standard-library analysis in this package.
