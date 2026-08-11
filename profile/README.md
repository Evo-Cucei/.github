<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/banner-light.svg">
  <img alt="Evo-Cucei — Evolutionary Computation & Artificial Intelligence Research Group, CUCEI, Universidad de Guadalajara" src="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/banner-dark.svg" width="100%">
</picture>

<br>

**We design algorithms that search, learn, and explain themselves.**

Research code, reference implementations and reproducible experiments from the
Evolutionary Computation & Artificial Intelligence group at
[CUCEI](https://www.cucei.udg.mx/), [Universidad de Guadalajara](https://www.udg.mx/).

<br>

[![Python](https://img.shields.io/badge/Python-3.10%2B-2563EB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![MATLAB](https://img.shields.io/badge/MATLAB-0EA5E9?style=flat-square)](https://www.mathworks.com/)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-10B981?style=flat-square)](#-licensing)
[![Discussions](https://img.shields.io/badge/Ask_us-Discussions-A855F7?style=flat-square&logo=github&logoColor=white)](https://github.com/orgs/Evo-Cucei/discussions)

</div>

---

## 🧭 Research lines

<table>
<tr>
<td width="33%" valign="top">

### 🧬 Evolutionary Computation
Metaheuristics, swarm intelligence, multi-objective and large-scale
optimization. Design, benchmarking and honest empirical comparison.

</td>
<td width="33%" valign="top">

### 🧠 Deep Learning
Architectures, training dynamics and neuro-evolutionary hybrids —
optimizers that learn and learners that optimize.

</td>
<td width="33%" valign="top">

### 💬 Large Language Models
Prompting, fine-tuning, evaluation and agentic pipelines applied to
scientific and engineering problems.

</td>
</tr>
<tr>
<td valign="top">

### 🔍 Explainability
Post-hoc and intrinsic interpretability, attribution methods, and
trustworthy AI for high-stakes decisions.

</td>
<td valign="top">

### 🖼️ Image Processing
Segmentation, thresholding, restoration and enhancement — classic
formulations solved with modern search.

</td>
<td valign="top">

### 👁️ Computer Vision
Detection, recognition and analysis pipelines, from feature engineering
to end-to-end models.

</td>
</tr>
<tr>
<td colspan="3" valign="top">

### ✨ EVOXAI — *Evolutionary Explainable AI*
Our flagship crossroad: using evolutionary search to **produce**
explanations, and using explanations to **steer** the search. Where
optimization stops being a black box about black boxes.

</td>
</tr>
</table>

<div align="center">

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'-apple-system,Segoe UI,Helvetica,Arial,sans-serif','fontSize':'15px','lineColor':'#7C8AA5','textColor':'#7C8AA5','clusterBkg':'transparent','clusterBorder':'#7C8AA5'}}}%%
flowchart LR
    EC["🧬 Evolutionary<br/>Computation"]
    DL["🧠 Deep<br/>Learning"]
    LLM["💬 LLMs"]
    IP["🖼️ Image<br/>Processing"]
    CV["👁️ Computer<br/>Vision"]
    XAI["🔍 Explainability"]
    EVOXAI["✨ EVOXAI"]

    EC -- "tunes / searches" --> DL
    EC -- "solves" --> IP
    DL --> CV
    IP --> CV
    LLM -- "reasons over" --> XAI
    DL --> XAI
    CV --> XAI
    EC ==> EVOXAI
    XAI ==> EVOXAI

    style EC fill:#A855F7,stroke:none,color:#fff
    style DL fill:#6366F1,stroke:none,color:#fff
    style LLM fill:#2563EB,stroke:none,color:#fff
    style IP fill:#0EA5E9,stroke:none,color:#fff
    style CV fill:#06B6D4,stroke:none,color:#fff
    style XAI fill:#14B8A6,stroke:none,color:#fff
    style EVOXAI fill:#10B981,stroke:#10B981,stroke-width:3px,color:#fff
```

</div>

---

## 📦 What lives in this organization

This is the group's long-term home for code: the place a paper's *"code is
available at…"* footnote should point to, and still resolve five years later.

| Prefix | What it holds | Example |
| :-- | :-- | :-- |
| `lib-` | Reusable, installable packages | `lib-metaheuristics` |
| `paper-` | Code & data for one publication | `paper-2026-evoxai-segmentation` |
| `tool-` | CLIs, benchmarks, experiment runners | `tool-benchmark-suite` |
| `demo-` | Notebooks, tutorials, teaching material | `demo-intro-swarm` |

**Python and MATLAB both count.** Plenty of the group's methods are written in
MATLAB, and a working implementation is worth more than the language it happens
to be in. Repositories declare their language with a topic; MATLAB code just
needs its version and required toolboxes written down in the README.

**Repository status** is declared with a topic and a README badge:

![Active](https://img.shields.io/badge/status-active-10B981?style=flat-square)
![Experimental](https://img.shields.io/badge/status-experimental-A855F7?style=flat-square)
![Maintenance](https://img.shields.io/badge/status-maintenance-0EA5E9?style=flat-square)
![Archived](https://img.shields.io/badge/status-archived-6B7280?style=flat-square)

---

## 🔬 Our standard for research code

Reproducibility is not a nice-to-have — it is the claim. This is what we work
toward in every repository, roughly in order of how much it matters:

<table>
<tr><td>

✅ **README** with the problem, the method, and the paper it belongs to

✅ **`CITATION.cff`** so GitHub renders a ready-to-paste BibTeX

✅ **Pinned environment** — `pyproject.toml` / `requirements.txt` / `environment.yml`

✅ **Seeded experiments** — same seed, same numbers, any machine

</td><td>

✅ **One-command reproduction** — `make reproduce` or a documented script

✅ **Explicit license** on both code and data

✅ **Reported hardware & runtime** for anything expensive

✅ **Raw results committed**, or a permanent DOI link if too large

</td></tr>
</table>

> [!TIP]
> Starting a new project? The templates in
> [`Evo-Cucei/.github`](https://github.com/Evo-Cucei/.github) — issue forms, PR
> checklist, CI workflow and `CITATION.cff` skeleton — apply organization-wide,
> so you inherit most of this for free. Work in progress is welcome long before
> a repository ticks every box.

---

## 📖 Citing our work

Every repository carries a `CITATION.cff`. On any repo page use
**“Cite this repository”** in the right sidebar, or:

```bibtex
@software{evocucei_<repo>,
  author  = {Evo-Cucei Research Group},
  title   = {<Repository Title>},
  year    = {<YYYY>},
  url     = {https://github.com/Evo-Cucei/<repo>},
  note    = {CUCEI, Universidad de Guadalajara}
}
```

If a repository accompanies a paper, **cite the paper** — the software entry is
for the implementation itself.

---

## 🤝 Getting involved

<table>
<tr>
<td width="50%" valign="top">

**Students & new members**
First time with git? The
[contributing guide](https://github.com/Evo-Cucei/.github/blob/main/CONTRIBUTING.md)
starts with the six commands you need and nothing else. Pick a
[`good first issue`](https://github.com/search?q=org%3AEvo-Cucei+label%3A%22good+first+issue%22+state%3Aopen&type=issues),
open a draft PR early, and ask questions in it — reviewing half-finished work is
the job, not a favour.

</td>
<td width="50%" valign="top">

**Everyone else**
Found a bug, want a feature, or cannot reproduce a result?
Open an issue on the repository, or start a thread in
[Discussions](https://github.com/orgs/Evo-Cucei/discussions).
Reproduction reports are especially welcome.

</td>
</tr>
</table>

### 🪪 Licensing

Code is released under **MIT** or **Apache-2.0** unless a repository states
otherwise; datasets and figures usually under **CC BY 4.0**. Always check the
`LICENSE` file of the repository you are using.

---

## 👥 The group

**Principal Investigator — Dr. Diego Alberto Oliva Navarro**
DIVTIC — División de Tecnologías para la Integración Ciber-Humana,
CUCEI, Universidad de Guadalajara.

<!-- Add profile links (Scholar, ORCID, personal site) and the member list here as the org grows. -->

<details>
<summary><b>🇲🇽 Resumen en español</b></summary>

<br>

**Evo-Cucei** es el grupo de investigación en Cómputo Evolutivo e Inteligencia
Artificial del CUCEI, Universidad de Guadalajara, dirigido por el
**Dr. Diego Alberto Oliva Navarro**.

Esta organización es el hogar a largo plazo del código del grupo: algoritmos,
herramientas y experimentos reproducibles. Es el lugar al que debe apuntar la
nota *"el código está disponible en…"* de un artículo, y seguir funcionando
años después.

**Líneas de investigación:** cómputo evolutivo y metaheurísticas · aprendizaje
profundo · modelos de lenguaje · explicabilidad · procesamiento de imágenes ·
visión por computadora · **EVOXAI** (IA explicable evolutiva).

**Lenguajes:** Python y MATLAB, en igualdad de condiciones. Una implementación
que funciona vale más que el lenguaje en el que está escrita; al código en
MATLAB solo le pedimos que diga en su README qué versión y qué toolboxes
necesita.

¿Quieres colaborar? Lee la
[guía de contribución](https://github.com/Evo-Cucei/.github/blob/main/CONTRIBUTING.md)
o abre un tema en [Discussions](https://github.com/orgs/Evo-Cucei/discussions).

</details>

<br>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/udg-cucei-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/udg-cucei-light.png">
  <img alt="Universidad de Guadalajara — CUCEI" src="https://raw.githubusercontent.com/Evo-Cucei/.github/main/assets/udg-cucei-light.png" width="330">
</picture>

<br><br>

<sub>Centro Universitario de Ciencias Exactas e Ingenierías · Universidad de Guadalajara · Guadalajara, Jalisco, México</sub>

<sub>*Piensa y Trabaja*</sub>

</div>
