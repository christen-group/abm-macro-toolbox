# shock

**Category:** Policy experiments

**Question:** How does the economy respond when the income tax rate rises in the middle of a run?

**You will learn:** pre-hooks: functions the model calls at the start of every step; changing the model's state; impulse responses.

## The economics

A shock is an unexpected change at one point in time. Its effect over the following periods, measured against the same economy without the shock, is the impulse response. Here: a higher income tax lowers disposable income, so households consume less, firms sell and produce less, and employ fewer people.

## The notebook

[shock.ipynb](shock.ipynb), step by step:

1. Print the model's tax rates (they come from the data).
2. `tax_increase`, a pre-hook that adds 10 percentage points to the income tax rate in January 2016 (step 6).
3. Two runs with seed 0, with and without the pre-hook.
4. The differences: real household consumption, CPI, and unemployment.

## Reading the result

Consumption falls by several per cent right after the shock, and unemployment rises by about one percentage point. One pair of runs shows one possible response; the average and its uncertainty need many seeds.

## Try it

1. Raise the value-added tax instead and compare the effect on prices.
2. Make the shock temporary.
3. Repeat with 10 seeds and plot the average response.

## See also

- [change-a-parameter](../change-a-parameter/)
- [seeds-and-uncertainty](../seeds-and-uncertainty/)
