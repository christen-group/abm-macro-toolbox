# data-pipeline

**Category:** Data

**Question:** How is the model's starting economy built from data?

**You will learn:** the package `macro_data`, the raw data sources, the synthetic country, synthetic ("spoofed") data.

## The economics

The starting economy combines public statistics (national accounts, input-output tables, interest rates, trade) with microdata from surveys and firm databases. Some microdata are confidential; for teaching and testing, the model's developers made synthetic copies with the same statistical properties.

## The notebook

[data-pipeline.ipynb](data-pipeline.ipynb), step by step:

1. List the raw data sources in the sample data.
2. Which are confidential, and what the synthetic copies are.
3. The synthetic country: its parts and its base year.

## Reading the result

The data step is separate from the simulation: the starting data are built once, and the model can run many times from them. Results can only be as good as the starting data.

## Try it

1. Open one CSV file of the sample data and find which statistic it contains.
2. Read the model's documentation on `macro_data` and list the sources needed for a country outside the EU.

## See also

- [run-baseline](../run-baseline/)
- [inside-the-model](../inside-the-model/)
