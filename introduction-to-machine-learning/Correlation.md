# correlation & reg notes

- **correlation:** how much 2 variables relate LINEARLY.
- **association:** means they're connected somehow (variance in one explains the other).

**where does the math come from?**
it all starts w/ **Covariance** -> measures if X and Y move together.
$$Cov(X,Y) = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{n-1}$$

problem: covariance is tied to units (km vs cm changes the number completely). you never know if a number is actually "strong".
solution -> standardize it. divide by std devs ($S_X, S_Y$) so units cancel out. this forces the value between -1 and 1.
this is Pearson ($r$):
$$r = \frac{Cov(X,Y)}{S_X S_Y}$$

**link to the slope ($m$)**
for a simple linear reg ($y = mx + b$), OLS gives this slope formula:
$$m = \frac{Cov(X,Y)}{S_X^2}$$
if we rewrite it using $r$:
$$m = r \frac{S_Y}{S_X}$$
so basically: correlation IS the slope, assuming both variables were completely standardized (std dev = 1). since they usually aren't, $m$ just adjusts $r$ based on how spread out X and Y are.

**random stuff to remember:**
- correlation != causation.
- still useful for predictions though (e.g. predicting electricity demand based on weather correlations).
- independent = uncorrelated.
- uncorrelated != independent. pearson ONLY sees straight lines. if data is a perfect parabola ($Y = X^2$), $r$ can be 0 even though they are perfectly dependent.
- Pearson is the standard, but there's also **Spearman** (more robust, rank-based) or *mutual information* for weirder/broader associations.