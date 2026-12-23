# change-a-parameter

**Category:** Policy experiments

**Question:** What changes when social benefits stay constant instead of growing with the economy?

**You will learn:** configurations: nested settings for each part of the model; comparing two runs with the same seed.

## The economics

Social benefits (for example unemployment benefits) support household income and so consumption. If they grow with the economy, their real value is kept; if they stay constant while prices rise, their real value falls. The model has both rules.

## The notebook

[change-a-parameter.ipynb](change-a-parameter.ipynb), step by step:

1. Two configurations that differ only in `central_government.functions.social_benefits`: `GrowthSocialBenefitsSetter` (default) and `ConstantSocialBenefitsSetter`.
2. Both runs with seed 0.
3. Real household consumption, CPI, and unemployment for both.

## Reading the result

With constant benefits, real consumption is lower and unemployment slightly higher. Both runs use the same seed, so the difference is due to the setting; whether it is robust needs several seeds.

## Try it

1. Print `CountryConfiguration()` to see all settings and change another one.
2. Compare the central bank's Taylor-type rule with the default constant rate (instructions in the notebook). With the sample data the policy rate changes but prices and unemployment do not: find out why in the model's code.

## See also

- [shock](../shock/)
- [seeds-and-uncertainty](../seeds-and-uncertainty/)
