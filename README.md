# AOSF Paper Standard Format (`aosf-paper-template`)

[![Build AOSF Paper PDF](https://github.com/pacific-enso-open/aosf-paper-template/actions/workflows/build-pdf.yml/badge.svg)](https://github.com/pacific-enso-open/aosf-paper-template/actions/workflows/build-pdf.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/pacific-enso-open/aosf-paper-template)](https://github.com/pacific-enso-open/aosf-paper-template/releases)
[![AOSF Inaugural Issue DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25065716-184E59.svg)](https://doi.org/10.5281/zenodo.25065716)

Official LaTeX template for **Atmospheric and Oceanic Science Frontiers (AOSF)** — a Zero-APC Diamond Open Access journal. The AOSF Standard Paper & Research Monograph format is a high-density, two-column academic layout pairing Palatino serif typography with a Deep Teal-Slate (`#184E59`) and Warm Terracotta (`#B8522E`) visual system.

官方 **Atmospheric and Oceanic Science Frontiers (AOSF)**（《大气与海洋科学前沿》）LaTeX 模板：面向长篇研究论文与专著的零 APC 钻石开放获取出版级版式，采用 Palatino 衬线体搭配深青灰与陶土红克制配色，开箱支持 Overleaf、本地 TeX Live 与 GitHub Actions 自动编译。

## About the Journal / 期刊信息

| Item | Details |
| :--- | :--- |
| Journal / 期刊全称 | *Atmospheric and Oceanic Science Frontiers (AOSF)* |
| Publishing model / 出版模式 | Zero-APC Diamond Open Access（钻石开放获取，零文章处理费） |
| Hosted by / 主办研究组 | Oceanography and Atmospheric Dynamics Research Group (OAD / 海洋学与大气动力学研究组) |
| Official portal / 官方门户 | <https://earth.1973911.xyz> |
| Official contact / 官方联系邮箱 | <oceanographyoaad@126.com> |
| Inaugural issue DOI / 创刊号 DOI | [`10.5281/zenodo.25065716`](https://doi.org/10.5281/zenodo.25065716) |
| Zenodo Community | [`pacific-enso-open`](https://zenodo.org/communities/pacific-enso-open) |
| Template repository / 模板仓库 | <https://github.com/pacific-enso-open/aosf-paper-template> |

---

## Repository Structure / 目录结构

```text
aosf-paper-template/
├── aosf.sty                        # AOSF style package (typography, masthead, tables, theorems)
├── main.tex                        # Starter manuscript template
├── references.bib                  # BibTeX bibliography (Author-Year)
├── preview.pdf                     # Pre-compiled PDF preview
├── Makefile                        # Local one-command build (`make`, `make figs`, `make clean`)
├── .gitignore                      # Standard LaTeX / Python / OS ignore rules
├── LICENSE                         # MIT License
├── .github/workflows/build-pdf.yml # Automated PDF build via GitHub Actions
├── figures/
│   ├── fig_bespoke_wide.pdf        # Full-width vector figure example
│   └── fig_bespoke_col.pdf         # Single-column vector figure example
└── scripts/
    └── plot_style.py               # Coordinated Matplotlib palette & figure generator
```

## Quick Start / 快速上手

### 0. Get the Template / 获取模板
Click **Use this template** on GitHub, or clone the repository:

```bash
git clone https://github.com/pacific-enso-open/aosf-paper-template.git
cd aosf-paper-template
```

### 1. Overleaf
Upload the template `.zip` via **New Project → Upload Project**, set Compiler to **`pdfLaTeX`**, and compile `main.tex`.

### 2. Local TeX Live / 本地编译
```bash
make
```
(Runs `pdflatex -> bibtex -> pdflatex -> pdflatex`.)

### 3. Metadata Configuration / 元数据配置
Edit only the top lines of `main.tex` without modifying `aosf.sty`:

| Macro | Purpose |
| :--- | :--- |
| `\aosftype{...}` | Top-left article badge (e.g., `AOSF RESEARCH PAPER`, `AOSF MONOGRAPH`) |
| `\aosfseries{...}` | Series title & issue number |
| `\aosfjournal{...}` | Even-page running header title |
| `\aosfshortauthor{...}` | Running author surnames |
| `\aosfshorttitle{...}` | Odd-page running short title |
| `\aosffooter{...}` | Footer edition / imprint text |
| `\aosfdoi{...}` | Archival DOI (Zenodo / MPRA / SSRN) |

The starter manuscript keeps illustrative placeholder authors and a placeholder DOI (`10.5281/zenodo.0000000`) purely to demonstrate macro usage; replace them with your own metadata before submission.

## Continuous Integration / 自动构建
Every push and pull request to `main` triggers `.github/workflows/build-pdf.yml`, which compiles `main.tex` with `xu-cheng/latex-action@v3` (pdfLaTeX + BibTeX) and uploads the resulting `main.pdf` as a workflow artifact. Tagged releases attach a pre-built `preview.pdf`.

## Submission / 投稿
Formal submissions to AOSF are handled through the author center on the official portal: <https://earth.1973911.xyz>. For questions, contact the editorial office at <oceanographyoaad@126.com>.

## License
Released under the [MIT License](LICENSE).
