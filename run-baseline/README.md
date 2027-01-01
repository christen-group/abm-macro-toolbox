# run-baseline

**Category:** Running the model

**Question:** What does the model produce when it runs with its default settings?

**You will learn:** building the starting data (`load_data`), running the model (`run`), the summary output table.

## The economics

A macroeconomic agent-based model starts from a synthetic copy of an economy: households, firms, banks, and government, with incomes, balance sheets, and trade relations taken from data. It then lets these agents decide, step by step, what to buy, produce, and borrow, and adds up their decisions to the familiar aggregates: production, prices, and unemployment. Nothing forces the result to follow the real economy; how close it gets is the model's test.

## The notebook

[run-baseline.ipynb](run-baseline.ipynb), step by step:

1. `tb.load_data("FRA")` builds the starting data for France (once; then read from `cache/`). One time step is 4 months in the default configuration.
2. `tb.run(data, seed=0, steps=20)` runs 20 steps, about seven years.
3. `sim.get_country_shallow_output("FRA")` returns the summary table: one row per step, one column per quantity.
4. Three plots: production relative to its start, the consumer price index, and the unemployment rate.

## Reading the result

With the sample data, production falls and unemployment rises steadily over the run. This is not a forecast. A large part of the rise in unemployment probably comes from a known issue in how the model computes government spending ([issue 135](https://github.com/INET-Complexity/macro-main/issues/135)); the synthetic sample data and the default settings play a role too: calibrating the model to real data is a research task of its own.

## Try it

1. Run 40 steps instead of 20.
2. Run with another seed and compare (see seeds-and-uncertainty).

## See also

- [model-output](../model-output/)
- [seeds-and-uncertainty](../seeds-and-uncertainty/)
