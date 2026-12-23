# inside-the-model

**Category:** Reading results

**Question:** Who are the agents behind the aggregate numbers?

**You will learn:** the time series of each agent type (`.ts`, `current`, `get_keys`), distributions, a simple inequality measure.

## The economics

Aggregates such as consumption are sums over many households with very different incomes and wealth. An agent-based model keeps these differences, so distributional questions (who gains, who loses) can be answered directly.

## The notebook

[inside-the-model.ipynb](inside-the-model.ipynb), step by step:

1. Run 8 steps and look at the households and firms of the model.
2. List the quantities stored for households.
3. Distributions of household income and net wealth (on logarithmic axes), and employees per firm.
4. The share of net wealth held by the richest 10 % of households.

## Reading the result

Income and wealth span several orders of magnitude and are very unequal, as in the (here synthetic) household survey. The sample economy is small: 2,880 households and 18 firms.

## Try it

1. Compare the wealth distribution at the first and the last step.
2. Plot firm prices against firm size.

## See also

- [model-output](../model-output/)
- [data-pipeline](../data-pipeline/)
