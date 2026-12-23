# model-output

**Category:** Reading results

**Question:** What are the numbers the model reports, and how are they computed?

**You will learn:** the summary table, the GDP table, where the code computes each column, nominal and real values.

## The economics

National accounts describe an economy by flows (production, consumption, trade, wages, profits) and prices. The model reports the same kinds of quantities, computed by summing over its agents. Amounts are nominal (in euro at current prices); dividing by a price index gives real quantities.

## The notebook

[model-output.ipynb](model-output.ipynb), step by step:

1. Run 12 steps and list the 23 columns of the summary table.
2. A table of where each column comes from (`shallow_output` in `macromodel/country/country.py`).
3. A check: Gross Output equals Sales plus Taxes Paid on Production.
4. Nominal and real household consumption.
5. The more detailed GDP table, `get_country_gdp_components_df`.

## Reading the result

The price columns (PPI, CPI, CFPI) are indices that start at 1, not inflation rates. Compare real, not nominal, quantities over time.

## Try it

1. Compute and plot the trade balance (Exports minus Imports).
2. Read `shallow_output` in the model's code and follow one column to its source.

## See also

- [run-baseline](../run-baseline/)
- [inside-the-model](../inside-the-model/)
