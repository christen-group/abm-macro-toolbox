# seeds-and-uncertainty

**Category:** Running the model

**Question:** How much of a result is due to chance?

**You will learn:** random seeds, reproducibility, ensembles of runs, percentile bands.

## The economics

Agent-based models contain random decisions, so one run is one possible history. Running the model with many seeds gives a distribution of histories; its spread shows how much a single run can be trusted, and differences between policies should be judged against it.

## The notebook

[seeds-and-uncertainty.ipynb](seeds-and-uncertainty.ipynb), step by step:

1. Ten runs with seeds 0 to 9 (about a minute).
2. Unemployment of each run, their mean, and the band from the 10th to the 90th percentile.
3. A check that running seed 0 again gives identical numbers.

## Reading the result

The runs agree on the broad path but spread out over time. Comparisons between policies should use the same seeds and look at the distribution of differences.

## Try it

1. Plot the spread of the CPI.
2. Combine with change-a-parameter: the mean difference between the two settings across seeds.

## See also

- [run-baseline](../run-baseline/)
- [shock](../shock/)
