# C++ PR Behavioral Regression Detection

An LLM-based pipeline that looks for behavioral regressions in C++ pull requests (PRs). For each merged PR, it generates small C++ programs, runs them on the library before and after the PR, and asks an LLM whether each difference matches what the PR says it does.

CS 6158 final project by Parvi Chadha (pc728) and Dennis Chen (dc777), Cornell University.

## How it works

| Stage | Script | What it does | Uses the LLM |
|---|---|---|---|
| Collect | `pipeline/collect.py` | Finds merged PRs and filters them | No |
| Build | `pipeline/env.py` | Exports and builds the old and new versions | No |
| Change analysis | `pipeline/changes.py` | Maps the diff to changed functions and finds public functions that reach private ones | No |
| Test context | `pipeline/context.py` | Picks existing upstream tests from the PR's parent commit | No |
| Generate | `pipeline/generate.py` | Writes 20 standalone C++ programs | Yes |
| Refine | `pipeline/coverage_loop.py` | Measures changed-line coverage and asks once for programs that reach the missed lines | Yes |
| Run | `pipeline/run.py` | Compiles and runs every program on both versions, three times each | No |
| Fix | `pipeline/fix.py` | Repairs compile errors, but never a program that fails only on the new version | Yes |
| Classify | `pipeline/classify.py` | Groups the differences and labels each group intended, unintended, or unclear | Yes |
| Report | `pipeline/report.py` | Writes the tables in `results/` | No |

`pipeline/batch.py` runs Generate through Report for many PRs and can be stopped and resumed.

## Results

We ran the pipeline on 244 PRs with Gemini 3.5 Flash Lite.

| | nlohmann/json | QuantLib | duckdb |
|---|---|---|---|
| PRs | 122 | 60 | 62 |
| Generated programs | 2,790 | 1,383 | 1,474 |
| Compile on both versions, after fix | 89.0% | 63.0% | 90.6% |
| PRs with a behavioral difference | 41 | 40 | 16 |
| Regression candidates | #4958, #5890, #6005 | #3033 | None |

#4958, #5890, and #6005 are confirmed by later fixes in nlohmann/json. #3033 is likely a false positive. The pipeline missed one known regression, duckdb #27903.

Full tables for each library are in `results/<target>/`:

- `report.md`: the full pipeline
- `baseline/report.md`: the baseline, which only sees the PR text and diff
- `comparison.md`: the two side by side

The cluster counts in these reports include some QuantLib programs that failed the same way on both versions. See "Compile-error comparison fix" in `NOTES.md`.

## Repository layout

| Path | Contents |
|---|---|
| `pipeline/` | Pipeline code and unit tests |
| `targets/<target>/` | Settings and Dockerfile for each library |
| `data/<target>/` | PR lists, GitHub metadata, change analysis, test context, and every generated program with its results |
| `results/<target>/` | Final tables |
| `scripts/` | Helper scripts for cloning, building images, and checking results |
| `docker/` | Shared base image (Ubuntu 24.04, GCC 14) |
| `NOTES.md` | Running log of decisions and problems |

The targets are `nlohmann-json`, `quantlib`, and `duckdb`.

## Rebuilding the tables

This only reads the saved results. It needs Python 3.11 or newer, and no Docker or API key.

```bash
python3 pipeline/report.py quantlib
python3 pipeline/report.py quantlib --variant baseline
python3 pipeline/report.py quantlib --compare
python3 scripts/corrected_counts.py
```

## Running the pipeline

You need Linux, macOS, or WSL, Docker, Git, and Python 3.11 or newer as `python3`. We used Python 3.12.

1. Clone the library and build its Docker image:

   ```bash
   scripts/fetch.sh nlohmann-json
   scripts/image.sh nlohmann-json
   ```

2. Set up Gemini access. Either put an API key in a `.env` file in the repo root, which Git ignores:

   ```
   GEMINI_API_KEY=your-key
   ```

   or use Google Cloud. Run `gcloud auth application-default login`, then put this in `.env`:

   ```
   GOOGLE_GENAI_USE_ENTERPRISE=true
   GOOGLE_CLOUD_PROJECT=your-project-id
   ```

   The Google Cloud option is billed per token. Set `PRH_LLM_RPD` in your shell to limit the number of requests per day.

3. Run the pipeline:

   ```bash
   # See what would run, without running it
   python3 pipeline/batch.py nlohmann-json --all --docker --dry-run

   # Full pipeline, then the baseline
   python3 pipeline/batch.py nlohmann-json --all --docker
   python3 pipeline/batch.py nlohmann-json --all --docker --baseline
   ```

`batch.py` skips stages that are already done. This repo includes our results, so use `--prs` with `--redo` to run a PR again. This overwrites its saved results:

```bash
python3 pipeline/batch.py nlohmann-json --prs 4958 --docker --redo generate
```

The collected PRs, change analysis, and test context are already in `data/`. To redo them, run `collect.py`, `changes.py`, and `context.py`. `changes.py` also needs `pip install libclang` and an installed Clang, and should be run on Linux or macOS.

QuantLib and duckdb are compiled for every PR, so they take much longer than nlohmann/json.

## Tests

```bash
python3 -m unittest discover -s pipeline -p 'test_*.py'
```

Some tests need the library clones in `repos/`, so run `scripts/fetch.sh` first.

## Related work

Our approach builds on three papers:

- [Testora](https://doi.org/10.1145/3744916.3764527): uses the PR text to decide whether a difference was intended
- [DiffTestGen](https://arxiv.org/abs/2607.16024): generates tests that reach changed code
- [ChaCo](https://doi.org/10.1145/3744916.3787768): uses existing tests as context
