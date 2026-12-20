# QEDseal demo (Python)

A small FastAPI service checked by [QEDseal](https://github.com/zeroonething/qedseal)
on every pull request. The logic is in `src/shopapi/pricing.py`, and its spec is
`src/shopapi/pricing.qed.py`, with Hypothesis properties for `clamp` and
`apply_discount`. `clamp` also opts in to the T4 check, where CrossHair looks at
every path instead of generated inputs.

The workflow in `.github/workflows/qedseal.yml` sets up Python, installs the
requirements and runs the QEDseal action. Every pull request gets a check and
one comment with each changed function's tier and spec label, and the check
fails when a change weakens tests or specs. `main` requires that check, so such
a pull request can't be merged.

The spec here is not approved by a human, so claims stop at T1/S1. A person
approves it in their own terminal with `qedseal spec approve
src/shopapi/pricing.qed.py`, and from then on changes to these functions get T2
(properties and mutation testing) and, for `clamp`, T4.

To try it locally

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt qedseal-cli "qedseal-python[all]"
qedseal run
```
