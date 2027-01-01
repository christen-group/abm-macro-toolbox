# abm-macro-toolbox

Short, standalone examples of working with the INET Oxford macroeconomic agent-based model ([macro-main](https://github.com/INET-Complexity/macro-main)), written for students of economics and finance. Each entry is one Jupyter notebook that answers one question, such as "what happens when the income tax rises?", in a few cells of Python, with a README that explains the economics and the code.

The notebooks use the sample data that come with the model. Its household survey and firm data are synthetic copies of confidential data, so the results show how the model works, not what will happen in a real economy.

Entries are added as they come up and are listed alphabetically; the categories below group them by topic. An entry can appear under more than one category.

## Getting started

You need [git](https://git-scm.com) and [uv](https://docs.astral.sh/uv/) (a Python installer); uv fetches Python 3.12 itself. Then, once:

```
git clone https://github.com/christen-group/abm-macro-toolbox
cd abm-macro-toolbox
scripts/setup.sh
```

This downloads the model into `macro-main/` at the version the notebooks were tested with and installs it (a few minutes). Start the notebooks with

```
uv run --project macro-main --with jupyterlab jupyter lab
```

and open an entry, for example `run-baseline/run-baseline.ipynb`. Start with run-baseline; the others build on it. The first notebook you run builds the model's starting data (about 10 seconds) and stores it in `cache/`. On Windows, use WSL (Ubuntu) or run the commands in `scripts/setup.sh` by hand.

The notebooks share a few helper functions in [toolbox.py](toolbox.py): `load_data` builds the starting data, `run` runs the model. Each is a few lines of the model's own interface.

## Entries by category

### Running the model

- [run-baseline](run-baseline/): build the starting data, run the model once, plot production, prices, and unemployment
- [seeds-and-uncertainty](seeds-and-uncertainty/): random seeds, reproducibility, and the spread of many runs

### Reading results

- [inside-the-model](inside-the-model/): households and firms behind the aggregates; income and wealth distributions
- [model-output](model-output/): what each output column means and where the code computes it; nominal and real

### Policy experiments

- [change-a-parameter](change-a-parameter/): a configuration setting (how social benefits are set), compared with the default
- [shock](shock/): an income-tax increase in the middle of a run; impulse response with a pre-hook

### Data

- [data-pipeline](data-pipeline/): from raw statistics and surveys to the synthetic country; what synthetic ("spoofed") data are

## Adding an entry

1. Create a folder named after the question, in lower case with hyphens.
2. Copy [ENTRY_TEMPLATE.md](ENTRY_TEMPLATE.md) to the folder as `README.md` and fill in every section; add `name.ipynb` (start from an existing entry: the first cell imports `toolbox`).
3. Add a line under each fitting category above, keeping each list alphabetical.
4. Run `scripts/check_index.sh`, and `scripts/run_all.sh` to check that every notebook still runs.

## The model

The macromodel is developed at the Institute for New Economic Thinking (INET) at the Oxford Martin School, University of Oxford, and is licensed under Apache 2.0 (see its repository). Its documentation is published by INET and Macrocosm and also covers the packages for data and calibration: [macrodocs.macrocosm.group](https://macrodocs.macrocosm.group). This toolbox contains no code of the model; `scripts/setup.sh` downloads it.

Two known issues of the model version used here, both reported to INET, matter when you read the results:

- **Government spending** ([issue 135](https://github.com/INET-Complexity/macro-main/issues/135)): prices are counted again in every step. This probably causes a large part of the rise in unemployment that you see in the notebooks. Do not interpret the rise as an economic result.
- **Housing market** ([issue 134](https://github.com/INET-Complexity/macro-main/issues/134)): there are almost no house sales and no new mortgages.

## See also

- [prog-cpp-toolbox](https://github.com/christen-group/prog-cpp-toolbox): fast and reproducible C++
- [math-lean-toolbox](https://github.com/christen-group/math-lean-toolbox): basic programming elements in Lean and C++, side by side

## Licence

The notebooks and helpers in this repository: MIT, see [LICENSE](LICENSE).
