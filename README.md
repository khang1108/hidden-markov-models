# Hidden Markov Models — Inference & Live Demos

## What this is

Interactive Python demos, reproducible visualizations, and Vietnamese Beamer slides explaining inference in Hidden Markov Models (HMMs) and Dynamic Bayesian Networks (DBNs). Built for students and instructors studying *Fundamentals of Artificial Intelligence* (Ho Chi Minh University of Science), adapted from UC Berkeley CS188 (Lectures 18–19). It walks from exact filtering on a two-state weather example and a 4×5 grid robot up to the Forward algorithm and 2D Particle Filtering.

## Running it

Prerequisites:
- Python 3.10+ (tested on Python 3.14) with `numpy`, `matplotlib`, `jupyterlab`, and `ipykernel`
- TeX Live (`pdflatex` with `beamer` and `vntex` for T5 Vietnamese encoding) if compiling slides from source

Clone the repository and install Python dependencies:

```bash
git clone https://github.com/khang1108/hidden-markov-models.git
cd hidden-markov-models
pip install numpy matplotlib jupyterlab ipykernel
```

Run the standalone exact filtering CLI demo:

```bash
python3 demo.py
```

Open the interactive 4-part live presentation notebook (Weather HMM, Forward DP vs. naive benchmark, 2D Robot Particle Filter animation, and DBN multi-sensor step):

```bash
jupyter lab demo_presenter2.ipynb
```

Regenerate all 300-DPI slide figures into `slide/img/generated/`:

```bash
python3 generate_figures.py
```

Compile the presentation PDF (`slide/main.pdf`) or speaker-notes-only PDF (`slide/notes.pdf`):

```bash
cd slide
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## Verifying the build

This repository has no automated unit-test suite; verify behavior by running the scripts, executing the notebook headlessly, and compiling the slides:

```bash
python3 demo.py
python3 generate_figures.py
jupyter nbconvert --to notebook --execute --inplace demo_presenter2.ipynb
cd slide && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```

Healthy output:
- `demo.py` prints `Day 1`–`Day 3` posteriors (`0.81818182`, `0.88335704`, `0.19066794`) and `Sequence likelihood: 0.120445`.
- `generate_figures.py` writes five PNG files into `slide/img/generated/`.
- `nbconvert --execute` finishes with exit code `0` and no cell errors.
- `pdflatex` writes `slide/main.pdf` (11 pages) with no undefined references or `Overfull` errors.

## How it's built

```text
.
├── demo.py                  # Minimal exact filtering CLI example (Weather HMM)
├── demo_presenter2.ipynb    # 4-part interactive notebook with live plots and animation
├── generate_figures.py      # Deterministic 300-DPI matplotlib figure generator
├── README.md
├── .vscode/settings.json    # LaTeX Workshop config (manual build, auto-clean on success)
└── slide/
    ├── main.tex             # Beamer entry point (16:9 CambridgeUS Vietnamese deck)
    ├── main.pdf             # Pre-built presentation slides (11 pages)
    ├── notes.tex            # Wrapper to compile speaker notes only
    ├── theme.tex            # Custom CambridgeUS colors, macros, and TikZ styles
    ├── sections/
    │   └── presenter2.tex   # Presenter 2 slides (Inference, Visualization & Live Demo)
    └── img/
        ├── general/         # Slide background image
        └── generated/       # Output directory for generate_figures.py
```

## Decisions

- **Code- and visual-first slides:** Instead of heavy algebraic derivations, every core step is paired with runnable NumPy code and deterministic plots (`seed=42`) matching the `slide/theme.tex` color palette.
- **No `ipywidgets` dependency:** The 2D Particle Filter interactive player in `demo_presenter2.ipynb` uses `matplotlib.animation.FuncAnimation` rendered via `HTML(anim.to_jshtml())` so it works in JupyterLab without extra widget extensions.
- **Manual LaTeX builds with auto-clean:** `.vscode/settings.json` disables build-on-save (`autoBuild.run: "never"`) and removes intermediate TeX files after successful compilation (`autoClean.run: "onSucceeded"`), matching `.gitignore`.
- **Known gaps:** Only Presenter 2's inference section (`slide/sections/presenter2.tex`) is included; Presenter 1's modeling slides are not part of this repository. There is also no `requirements.txt` or automated test suite.
