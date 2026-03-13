# notes: missing values handling & ad-hoc imputation

**missing data mechanisms (the basics)**
- **mcar (missing completely at random):** the missingness is totally random. it doesn't depend on any data (observed or missing). e.g., someone accidentally spilled coffee on the survey.
- **mar (missing at random):** missingness depends on *observed* data, but not on the missing value itself. e.g., older people are less likely to fill out a tech survey (depends on age, which we know).
- **mnar (missing not at random):** missingness depends on the *unobserved* value itself. e.g., people with very high incomes refusing to report their income. worst case scenario.

---

**1. listwise deletion (complete-case)**
- what it is: drop the entire row if it has at least one NA (like `na.omit()`).
- pros: super convenient. if data is mcar, it gives unbiased estimates for means, variances, and reg weights.
- cons: incredibly wasteful. you can easily lose >50% of your sample, killing statistical power. if not mcar, it heavily biases estimates. also ruins time-series data.
- verdict: only use if you are losing a very tiny fraction of data.

**2. pairwise deletion (available-case)**
- what it is: calculates stats using whatever data is available for that specific operation. e.g., mean of X uses all X; correlation of X & Y uses only rows where both are present.
- pros: uses more info than listwise.
- cons: the resulting covariance/correlation matrix might not be positive definite (which makes multivariate models crash). calculating standard errors (SE) is complicated.
- verdict: only okay if data is mcar, roughly normal, and correlations are low.

**3. mean imputation**

- what it is: fill NAs with the column's mean (or mode for categorical).
- pros: fast and easy.
- cons: distorts the distribution (creates an artificial spike at the mean). artificially shrinks variance/standard deviation and ruins correlations between variables.
- verdict: avoid. only acceptable as a quick fix if literally a handful of values are missing.

**4. regression imputation**
- what it is: build a linear model using complete cases to predict and fill the NAs.
- pros: gives "smart" imputations. unbiased means under mcar/mar.
- cons: too perfect. imputed points fall exactly on the regression line, which underestimates variability and overestimates correlations. 
- verdict: dangerous. it artificially strengthens relationships and leads to false positives.

**5. stochastic regression imputation**

- what it is: regression imputation + random noise (drawn from residuals) added to the prediction.
- pros: fixes the variability issue of normal regression imputation. preserves correlations and regression weights. conceptually a huge step forward.
- cons: might predict impossible values (like negative concentrations). assumes equal dispersion (homoscedasticity) which might not fit the real data.

**6. locf & bocf (for longitudinal data)**
- what it is: last/baseline observation carried forward. fill the gap with the previous known value.
- pros: convenient to get a complete dataset (historically used in clinical trials).
- cons: assumes the value didn't change over time, which is highly unlikely for outcomes. can bias estimates even under mcar.
- verdict: do not use for outcomes unless scientifically justified (like a variable you know for a fact doesn't change).

**7. indicator method**
- what it is: replace NA with 0 and add a dummy column (1 if missing, 0 if observed). throw everything into the model.
- pros: keeps the full dataset.
- cons: can severely bias regression estimates, even under mcar and with low missing rates. usually fails in observational data.
- verdict: not a valid generic solution.

**summary on standard errors (SE):**
single imputation methods (like the ones above) almost always produce SEs that are *too small* because the software treats the imputed, fake data as 100% real and certain. proper fix for this requires multiple imputation.

---

**multiple imputation (the gold standard)**
ad-hoc methods (like mean or single regression imputation) suck because they pretend the fake imputed data is 100% real. this makes standard errors artificially small. multiple imputation (MI) fixes this by actually measuring our *uncertainty* about the missing values.

**the 3-step procedure (rubin's rules)**
1. **imputation:** create $m$ complete versions of the dataset (e.g., $m=5$ or $m=20$). the observed data stays exactly the same in all of them, but the missing spots are filled with different plausible values drawn from a distribution.
2. **analysis:** run your standard statistical model (like linear regression) on EACH of the $m$ datasets separately. you will get $m$ different sets of results because the inputs vary slightly.
3. **pooling:** combine the $m$ results into one final point estimate and standard error using rubin's rules.

*random note on time series:* if your data is longitudinal (like daily weather), standard OLS regression standard errors become inefficient (too large) if there is positive serial correlation in the *residuals*. always check the autocorrelation of the residuals, not just the raw variable.