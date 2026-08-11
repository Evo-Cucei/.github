# Contributing to Evo-Cucei

**If you only read one line:** open an issue, work on a branch, open a pull
request. Everything else on this page is help, not requirements.

> **Español:** puedes escribir issues y pull requests en español sin problema.
> Solo el código y la documentación pública van en inglés, para que el trabajo
> sea citable y reutilizable fuera del grupo.

---

## Never used git before?

That is completely fine — most people in the group started here. The whole
workflow is six commands:

```bash
git clone https://github.com/Evo-Cucei/<repo>.git   # get a copy
cd <repo>
git checkout -b feat/my-change                       # your own branch
# ...edit files...
git add .
git commit -m "add my change"                        # save a snapshot
git push -u origin feat/my-change                    # send it to GitHub
```

Then open the repository on GitHub and click **"Compare & pull request"**.

You cannot break anything doing this. Your branch is yours; `main` is protected;
nothing you push is permanent until someone reviews and merges it. If you get
stuck at any step — including "what is a branch?" — ask in
[Discussions](https://github.com/orgs/Evo-Cucei/discussions). That is what it is for.

## The three rules

1. **Open an issue before big work**, so two people don't solve the same problem.
2. **Never commit directly to `main`.** Always a branch, always a pull request.
3. **Never commit secrets or big data.** No API keys, no passwords, no datasets
   over a few MB. Use a download script instead. Check `git status` before committing.

That's it. The rest below is convention — follow it when you can, ask when you can't.

---

<details>
<summary><b>Conventions we like (open when you want the details)</b></summary>

<br>

### Branch and commit names

Branches: `feat/…`, `fix/…`, `docs/…`, `exp/…` for exploratory work.

Commits, one logical change each:

```
feat(pso): add adaptive inertia weight variant
fix(segmentation): correct off-by-one in histogram bins
docs(readme): document the reproduction script
```

### Python

- Python 3.10+
- [Ruff](https://docs.astral.sh/ruff/) for formatting and linting: `ruff format . && ruff check .`
- Type hints and a docstring on public functions
- `pytest` for tests. A new algorithm should have at least one test showing it
  converges on a known benchmark.
- **Every stochastic component takes an explicit `seed` or `rng`.** No bare
  global `random` calls — this is the one convention we are strict about,
  because without it nothing is reproducible.

Setup:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"     # or: pip install -r requirements.txt
```

### MATLAB

MATLAB code lives here on equal terms — a lot of the group's work is written in
it, and a working implementation is worth more than the language it is in.

- Keep it in a `matlab/` folder, or in its own repository if that is the whole project.
- Say in the README which **MATLAB version and toolboxes** it needs. This is the
  single thing that most often blocks someone from running MATLAB code.
- Use functions with explicit inputs and outputs rather than scripts that depend
  on whatever is in the workspace.
- Seed the generator explicitly (`rng(seed)`) wherever there is randomness — same
  rule as in Python, same reason.
- A Python port is welcome when someone wants to write one, but it is never a
  precondition for merging or publishing MATLAB code.

</details>

<details>
<summary><b>If your work is an experiment or a result</b></summary>

<br>

Research code carries one extra duty: a number nobody can reproduce is not a
result. Before merging an experiment, make sure:

- Seeds are fixed and documented
- Dependencies are pinned so the environment can be rebuilt
- Hardware and wall-clock runtime are reported for anything expensive
- Any comparison claim states the statistical test used (Wilcoxon,
  Friedman + post-hoc…), not just mean ± std over a few runs
- Raw results are committed, or archived somewhere permanent (a Zenodo DOI)
- `CITATION.cff` is updated if the author list changed

Negative results are results. A documented failed approach saves the next
student three months — open a Discussion about it instead of deleting the branch.

</details>

---

## Review, and credit

Every pull request gets one review. Reviewers check whether it runs, whether it
is understandable, and whether it belongs in that repository. Reviews critique
code, never people — see the [Code of Conduct](CODE_OF_CONDUCT.md).

Contributing code does not automatically grant paper authorship, and paper
authorship does not automatically grant repository ownership. Discuss both with
the PI early. Contributors are listed in each repository's `CITATION.cff`.

---

Stuck on anything? [Ask in Discussions](https://github.com/orgs/Evo-Cucei/discussions).
