# Teoría: Machine Learning & Análisis de Datos

- https://stefvanbuuren.name/fimd/sec-simplesolutions.html
- https://www.tylervigen.com/spurious-correlations
- https://jumpingrivers.github.io/datasauRus/ 
- https://en.wikipedia.org/wiki/Anscombe%27s_quartet 
- https://en.wikipedia.org/wiki/Correlation 

# regularization notes

#### motivation

higher values lead to higher $\beta_i$ (weights)

the main idea is to mantain weights **small**

- avoid overfitting 
- improve generalization

thus, we re-define our loss function

#### ridge or L2
sum of squared coefs
$L_{reg}(\mathbf{w})=||\vec{\mathbf{w}}||_2^2=\sum_{i=1}^{M}|w_i|^2$

shrinks all coefficients towards zero , particularly punishing the largest ones 
#### lasso or l1
sum of absolut values of coefs
$L_{reg}(\mathbf{w})=||\vec{\mathbf{w}}||_1=\sum_{i=1}^{M}|w_i|$

performs *feature selection* by zeroing out the least important variables

---
1. **standard notation**
$$J(\vec{\mathbf{w}}) = \text{MSE} + \lambda \cdot L_{reg}(\vec{\mathbf{w}})$$

2. **scikit-learn notation**
$$J(\vec{\mathbf{w}}) = C \cdot \text{MSE} + L_{reg}(\vec{\mathbf{w}})$$

*higher lambda* means *higher regularization* and *smaller C*

#### lambda vs C
The relationship is inverse: $$C = \frac{1}{\lambda}$$

| **Higher $\lambda$ and Lower $C$** |  $\uparrow$ | **Stronger** | Simpler | Underfitting | Rigid | Bias Risk |  Less Representative | Better Accuracy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Higher $C$ and Lower $\lambda$** | $\uparrow$ | **Weaker** | **Complex** | **Overfitting risk** | **Flexible** | **Variance Risk** | **More Representative** | **Worse Accuracy** |

**little reminder**: its important to standarize first because of the different scales between coefficients!

 #### types of error
- bias error (model chosen, hyperparameter)
- noise error
- variance error: consequence of overfitting

as *model complexity* (e.g, + tree depth, - k, + polynomial grade) increases (and so does flexibility), bias decreases and variance gets higher 

# regression metrics notes

**mse (mean squared error)**: 
$$MSE = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$
* **basic idea:** average of squared residuals
* **nerd note:** punishes outliers

**rmse (root mean squared error)**: 
$$RMSE = \sqrt{MSE}$$
* **basic idea:** same scale as original data

we could ask: between two models, which has lower MSE/RMSE and to which percentage? (take into account sample size too)

**r2 (coefficient of determination)**: 
$$R^2 = 1 - \frac{SS_{res}}{SS_{tot}}$$
* **basic idea:** how good is my model compared to one that only uses the mean?
* **translation:** shows how much the model explains data variation

--

### model stability (cross-validation meta-metrics)

When evaluating multiple folds (e.g., K-Fold), we don't just look at one result, but at the distribution of the metric (like $R^2$):

**representative value (mean - $\bar{x}$)**: the "degree of agreement".
$$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$$
* **basic idea:** the expected average performance. It summarizes how well the model "agrees" with the reality across different data subsets.

**uncertainty (standard deviation - $\sigma$)**: the "risk" or instability.
$$\sigma = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n-1}}$$
* **basic idea:** measures how much the performance fluctuates. 
* **interpretation:** * **Low $\sigma$:** the model is stable and robust (reliable).
    * **High $\sigma$:** the model is "lucky" or "unlucky" depending on the data (high variance/instability).

**final report format**: 
$$\text{Performance} = \text{Mean} \pm \text{Std}$$
* **nerd note:** if $\sigma$ is very high compared to the mean, your model might be overfitting to specific folds or the dataset is too small/noisy.

**model comparison (cv)**:
$$\text{Score} = \text{mean}(MSE) \pm \text{std}(MSE)$$
* **lower std:** more robust model.
* **gap (val_mse >> train_mse):** sign of overfitting. 

# outlier detection notes

**motivation:** outliers can disproportionately influence model parameters (especially in OLS) and skew statistical summaries.

**z-score method (standard deviation)** -> assumes the data follows a **normal distribution**.
$$z = \frac{x - \mu}{\sigma}$$
an observation is flagged as an outlier if $|z| > \text{threshold}$ (standard threshold is $3$).



**iqr method (interquartile range)** -> a robust method that does not assume normality, using quartiles instead.
$$IQR = Q_3 - Q_1$$

**fences**: observations outside these bounds are considered outliers:
* **lower bound**: $Q_1 - 1.5 \cdot IQR$
* **upper bound**: $Q_3 + 1.5 \cdot IQR$



**impact on models**:
* **sensitive**: Linear/Logistic Regression, K-Means (centroids are pulled by extreme values).
* **robust**: Tree-based models (Random Forest, XGBoost) and Median-based statistics.

**handling**: 
1. **Trimming**: removing the observations.
2. **Winsorizing**: capping values at the fences.
3. **Transformation**: applying $\log(x)$ to reduce variance.

# notes: missing values handling & ad-hoc imputation

#### missing data mechanisms (the basics)
- **mcar (missing completely at random):** the missingness is totally random. it doesn't depend on any data (observed or missing). e.g., someone accidentally spilled coffee on the survey.
- **mar (missing at random):** missingness depends on *observed* data, but not on the missing value itself. e.g., older people are less likely to fill out a tech survey (depends on age, which we know).
- **mnar (missing not at random):** missingness depends on the *unobserved* value itself. e.g., people with very high incomes refusing to report their income. worst case scenario.

---

#### 1. listwise deletion (complete-case)
- what it is: drop the entire row if it has at least one NA (like `na.omit()`).
- pros: super convenient. if data is mcar, it gives unbiased estimates for means, variances, and reg weights.
- cons: incredibly wasteful. you can easily lose >50% of your sample, killing statistical power. if not mcar, it heavily biases estimates. also ruins time-series data.
- verdict: only use if you are losing a very tiny fraction of data.

#### 2. pairwise deletion (available-case)
- what it is: calculates stats using whatever data is available for that specific operation. e.g., mean of X uses all X; correlation of X & Y uses only rows where both are present.
- pros: uses more info than listwise.
- cons: the resulting covariance/correlation matrix might not be positive definite (which makes multivariate models crash). calculating standard errors (SE) is complicated.
- verdict: only okay if data is mcar, roughly normal, and correlations are low.

#### 3. mean imputation

- what it is: fill NAs with the column's mean (or mode for categorical).
- pros: fast and easy.
- cons: distorts the distribution (creates an artificial spike at the mean). artificially shrinks variance/standard deviation and ruins correlations between variables.
- verdict: avoid. only acceptable as a quick fix if literally a handful of values are missing.

#### 4. regression imputation
- what it is: build a linear model using complete cases to predict and fill the NAs.
- pros: gives "smart" imputations. unbiased means under mcar/mar.
- cons: too perfect. imputed points fall exactly on the regression line, which underestimates variability and overestimates correlations. 
- verdict: dangerous. it artificially strengthens relationships and leads to false positives.

#### 5. stochastic regression imputation

- what it is: regression imputation + random noise (drawn from residuals) added to the prediction.
- pros: fixes the variability issue of normal regression imputation. preserves correlations and regression weights. conceptually a huge step forward.
- cons: might predict impossible values (like negative concentrations). assumes equal dispersion (homoscedasticity) which might not fit the real data.

#### 6. locf & bocf (for longitudinal data)
- what it is: last/baseline observation carried forward. fill the gap with the previous known value.
- pros: convenient to get a complete dataset (historically used in clinical trials).
- cons: assumes the value didn't change over time, which is highly unlikely for outcomes. can bias estimates even under mcar.
- verdict: do not use for outcomes unless scientifically justified (like a variable you know for a fact doesn't change).

#### 7. indicator method
- what it is: replace NA with 0 and add a dummy column (1 if missing, 0 if observed). throw everything into the model.
- pros: keeps the full dataset.
- cons: can severely bias regression estimates, even under mcar and with low missing rates. usually fails in observational data.
- verdict: not a valid generic solution.

**summary on standard errors (SE):**
single imputation methods (like the ones above) almost always produce SEs that are *too small* because the software treats the imputed, fake data as 100% real and certain. proper fix for this requires multiple imputation.

---

#### multiple imputation (the gold standard)
ad-hoc methods (like mean or single regression imputation) suck because they pretend the fake imputed data is 100% real. this makes standard errors artificially small. multiple imputation (MI) fixes this by actually measuring our *uncertainty* about the missing values.

**the 3-step procedure (rubin's rules)**
1. **imputation:** create $m$ complete versions of the dataset (e.g., $m=5$ or $m=20$). the observed data stays exactly the same in all of them, but the missing spots are filled with different plausible values drawn from a distribution.
2. **analysis:** run your standard statistical model (like linear regression) on EACH of the $m$ datasets separately. you will get $m$ different sets of results because the inputs vary slightly.
3. **pooling:** combine the $m$ results into one final point estimate and standard error using rubin's rules.

*random note on time series:* if your data is longitudinal (like daily weather), standard OLS regression standard errors become inefficient (too large) if there is positive serial correlation in the *residuals*. always check the autocorrelation of the residuals, not just the raw variable. 

# logistic regression notes

**motivation:** we need to establish a linear frontier between our data.


**sigmoid function** -> squashes probability between 0 and 1.
$$\sigma(z) = \frac{1}{1+e^-z}$$

![sigmoid function](https://hvidberrrg.github.io/deep_learning/activation_functions/sigmoid_function_and_derivative.html)

**z** is a linear function defined as $$ \sum_{i=0}^{n} w_i*x_i $$. 

x1,x2...xn are the predictor variables.

**decision boundary**: for a certain attribute $$x_i$$ and a certain treshold of probability, the decision boundary its defined as 

$$x_i=\frac{\ln(\text{treshold}^{-1} -1)- w_0}{w_i}$$

this is a **discriminative model** as it models the conditional probability $$p(y|X)$$.

the reason between the probability of both classes is called **odds**:
$$odds=\frac{p}{(1-p)}$$
its logarithm is called log odds or **logit**:
$$logit(p)=\ln(\frac{p}{(1-p)})$$

this models counts with an **optimizer** and a **cost function**.

#### extra: optimizers

**optimizer: gradient descent** -> an iterative optimization algorithm used to minimize the cost function $J(w,b)$ by updating parameters in the opposite direction of the gradient. the only thing that influences on this calculation are the parameters, since the X and y are given data and thou treated as numeric constants.

**generic steps:**
1. **initialization**: start with arbitrary values for weights $w$ and bias $b$.
2. **forward pass**: compute the prediction $\hat{y} = \sigma(w \cdot x + b)$ for the training set.
3. **compute loss**: calculate the average error using the Log-Loss function:
$$J(w,b) = -\frac{1}{n} \sum_{i=1}^{n} [y^{(i)} \ln(\hat{y}^{(i)}) + (1 - y^{(i)}) \ln(1 - \hat{y}^{(i)})]$$
4. **backpropagation (gradients)**: compute the partial derivatives of the cost function with respect to each parameter:
$$\frac{\partial J}{\partial w} = \frac{1}{n} \sum_{i=1}^{n} (\hat{y}^{(i)} - y^{(i)})x^{(i)}$$
5. **update**: adjust the parameters using the learning rate $\alpha$:
$$w := w - \alpha \frac{\partial J}{\partial w}$$
$$b := b - \alpha \frac{\partial J}{\partial b}$$
6. **iteration**: repeat steps 2-5 until convergence (gradient $\approx 0$).

**variants:**

* **batch gradient descent**: uses the **entire dataset** to compute the gradient at each step. It provides a stable convergence but is slow and memory-intensive for large data.
* **stochastic gradient descent (sgd)**: uses only **one random sample** to update parameters at each step. It is very fast and can escape local minima, but the convergence path is "noisy".
* **mini-batch gradient descent**: uses a **small subset (batch)** of the data. It is the industry standard as it balances the stability of Batch GD with the computational efficiency of SGD.

# knn notes

 #### algorithm

**steps**
1. define hyperparameter k
2. calculate distance $$d(y,xi)$$ for each x in the train set 
3. select k nearest neighbours
4. 
- classification: $$\hat{y}=mode(x1,x2..)$$
- regression: $$\hat{y}=avg(x1,x2..)$$

hyperparameters: 
- distance metric
- k
- weights (in order to weigh points by distance)

*lower k*: rough boundary, risk of overfitting 
*higher k*: soft boundary, could loose the relationship between data but tends to generalize better

 #### standarization

as scales matter, its essential to standarize:
- **min-max**:
 $$\frac{x_i-min(\Omega)}{max(\Omega)-min(\Omega)}$$
$$range:\space[0,1]$$
- **z-score**:
how many standard desviations is from the mean?
 $$\frac{x_i-\mu}{\sigma}$$

#### dimensionality

 it is important to **reduce the dimensionality** because at higher dimensionality, the distance between points tend to homogeneize and lose information

 #### pros and cons
 - good interpretability
 - fast training
 - slow predicting
 - high use of memory (stores all the training set)
 - scales poorly on inference

the **optimal** point of complexity is where locates the *minimum of the prediction error on the test sample* 

voronoi & thiessen notes

#### extra: voronoi & thiessen 
**motivation**: partitioning space based on proximity. "who owns what" based on distance.

**steps**
1. pick **seeds** (sites) in a $d$-dimensional space.
2. for each seed, find the region where any point is closer to it than to any other.
3. draw the **boundaries** (edges) exactly halfway between neighbors (perpendicular bisectors).
4. the intersection of these boundaries forms the **vertices** of the polygons.

**math constraint**:
$$V_i = \{ x \mid d(x, s_i) \leq d(x, s_j) \}$$



**key components**
- **seeds**: the original points that generate the cells.
- **edges**: boundaries where you are equidistant to 2 seeds.
- **vertices**: points where 3 or more cells meet (equidistant to 3+ seeds).

**application** **hydrology**: the **thiessen** method uses these polygons to calculate weighted average rainfall across a basin.
- **urbanism**: finding the "coverage area" of a hospital, school, or cell tower.
- **nature**: cell structures, giraffe spots, and dried mud patterns.

the **decision boundary** of a **1-NN** model is exactly a voronoi diagram.

**delaunay triangulation**: the "dual" of voronoi. if you connect the seeds that share an edge, you get a mesh of triangles. 

# encoding notes

**one-hot encoding**: dummies. for n categories, n-1 boolean columns (belongs to that class or not).
its useful for nominal variables (without inherent order).

**label enconding**: assigns an integer to each class. its useful if the classes imply an order (and if we want to transform this classification problem into a regression one, much more!).

**binary encoding**: for higher cardinality, converts the label integer to a binary number. 

**cost function: from likelihood to cross-entropy**

the cost function used in logistic regression isn't arbitrary; it's derived from the principle of **Maximum Likelihood Estimation (MLE)**.

### 1. the likelihood function
since logistic regression predicts the probability of a binary outcome, we assume each observation follows a **Bernoulli distribution**:
$$P(y|x) = \hat{y}^y (1-\hat{y})^{1-y}$$



To find the best parameters ($w, b$), we want to maximize the probability of observing our entire dataset. This is the **Likelihood Function** $L(w,b)$:
$$L(w,b) = \prod_{i=1}^{n} P(y^{(i)}|x^{(i)}) = \prod_{i=1}^{n} \hat{y}^{(i)y^{(i)}} (1-\hat{y}^{(i)})^{1-y^{(i)}}$$

### 2. log-likelihood transformation
Maximizing a product is computationally difficult and prone to numerical underflow. To simplify, we apply the **natural logarithm** ($\ln$). Since $\ln$ is a monotonic increasing function, maximizing $L$ is equivalent to maximizing $\ln(L)$:
$$\ln L(w,b) = \sum_{i=1}^{n} [y^{(i)} \ln(\hat{y}^{(i)}) + (1 - y^{(i)}) \ln(1 - \hat{y}^{(i)})]$$

### 3. negative log-likelihood (the cost function)
in optimization, algorithms like Gradient Descent are designed to **minimize** functions. therefore, instead of maximizing the log-likelihood, we **minimize the negative log-likelihood (NLL)**. 

dividing by $n$ to get the average error, we obtain the **Cross-Entropy Loss** (also known as Log-Loss):
$$J(w,b) = -\frac{1}{n} \sum_{i=1}^{n} [y^{(i)} \ln(\hat{y}^{(i)}) + (1 - y^{(i)}) \ln(1 - \hat{y}^{(i)})]$$

**why this calculation?**
this derivation ensures that the cost function is **convex** for logistic regression. this is critical because it guarantees that Gradient Descent will eventually find the global minimum, as there are no local minima to get stuck in.  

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

# classification metrics

### accuracy, recall, precision...

**accuracy** $$acc = \frac{TP+TN}{TP+TN+FP+FN}$$

problems:
- if unbalanced classes, high accuracy for trivial classifiers
- doesnt provide info on the root of the errors
- sometimes, we care more about one class than another

compromise:
- **test screening** minimize FN (e.g., medical test)
- **diagnosis certainty** minimize FP (e.g., investment indicator)

**recall** $$rec=\frac{TP}{TP+FN}$$
how many positive cases were correctly predicted?

**specificity = recall for negative class** $$spef=\frac{TN}{TN+FP}$$
how many negative cases were correctly predicted?

**precision** $$PPV=\frac{TP}{TP+FP}$$
among the predicted positives, which ones were truly positive?

**predictive negative value = precision for negative class** $$NPV=\frac{TN}{TN+FN}$$
among the predicted negatives, which ones were truly negative?

cons:
- none of them is useful on its own
- precision and recall compete between them

**F1 - SCORE** $$f-score=2*\frac{precision*recall}{precision+recall}$$



### confussion matrix

|                      | Predicted Positive | Predicted Negative |
|----------------------|-------------------|-------------------|
| **Actual Positive**  | True Positive (TP) | False Negative (FN) |
| **Actual Negative**  | False Positive (FP)| True Negative (TN) |


### AUC-ROC

**auc roc**: power of discrimination.
* **tpr (true positive rate)**: same as recall.
$$TPR = \frac{TP}{TP + FN}$$
* **fpr (false positive rate)**: probability of false alarm.
$$FPR = \frac{FP}{FP + TN}$$
* **the curve (roc)**: a plot of **TPR vs FPR**. Each point on the curve represents a different **probability threshold** (e.g., if $p > 0.3 \rightarrow 1$, else $0$).
* **auc (area under the curve)**: the total area under the ROC plot (ranges from 0 to 1).
* **basic idea**: probability that the model ranks a random positive higher than a random negative.
* **interpretation**: $0.5$ is a random guess (diagonal), $1.0$ is the perfect classifier
* higher the *treshold*, lower the FPR (negatives classified as positive)
