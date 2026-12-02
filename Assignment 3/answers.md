# Assignment 3

## Part A

### A1

$$\begin{aligned}
P(X=1, Y=0) &= 0.04 + 0.12 \\
&= 0.16
\end{aligned}$$

### A2

$$\begin{aligned}
P(Z=1) &= 0.06 + 0.12 + 0.12 + 0.24 \\
&= 0.54
\end{aligned}$$

### A3

$$\begin{aligned}
P(Y=0 \mid Z=1) &= \frac{P(Y=0,Z=1)}{P(Z=1)} \\
&= \frac{0.06 + 0.12}{0.54} \\
&= \frac{0.18}{0.54} \\
&= \frac{1}{3}
\end{aligned}$$

### A4

$$\begin{aligned}
P(X=1 \mid Y=1, Z=0) &= \frac{P(X=1,Y=1,Z=0)}{P(Y=1,Z=0)} \\
&= \frac{0.15}{0.09 + 0.15} \\
&= \frac{0.15}{0.24} \\
&= \frac{5}{8}
\end{aligned}$$

### A5

$$\begin{aligned}
P(X=1, Y=1) &= P(X=1)P(Y=1) \\
0.15 + 0.24 &= (0.04 + 0.12 + 0.15 + 0.24)(0.09 + 0.12 + 0.15 + 0.24) \\
0.39 &= (0.55)(0.60) \\
0.39 &\neq 0.33
\end{aligned}$$

Therefore, X and Y are not independent.

## Part B

### B1

$$P(F, H, A, S, D) = P(F)P(H)P(A \mid F, H)P(S \mid F)P(D \mid A)$$

$$\begin{aligned}
P(F=1, H=0, A=1, S=1, D=0) &= P(F=1)P(H=0)P(A=1 \mid F=1, H=0)P(S=1 \mid F=1)P(D=0 \mid A=1) \\
&= (0.20)(1 - 0.30)(0.80)(0.75)(1 - 0.85) \\
&= (0.20)(0.70)(0.80)(0.75)(0.15) \\
&= 0.0126
\end{aligned}$$

### B2

$$\begin{aligned}
P(A=1) &= \sum_{F, H, S, D} P(F, H, A=1, S, D)
\end{aligned}$$

Both $S$ and $D$ have normalized conditional probability tables. Therefore:

$$\begin{aligned}
\sum_S P(S \mid F) = 1
\end{aligned}$$

$$\begin{aligned}
\sum_D P(D \mid A=1) = 1
\end{aligned}$$

Leaving:

$$\begin{aligned}
P(A=1) &= \sum_{F, H} P(F)P(H)P(A=1 \mid F, H) \\
&= (1 - 0.20)(1 - 0.30)(0.05) + (1 - 0.20)(0.30)(0.40) + (0.20)(1 - 0.30)(0.80) + (0.20)(0.30)(0.95) \\
&= (0.80)(0.70)(0.05) + (0.80)(0.30)(0.40) + (0.20)(0.70)(0.80) + (0.20)(0.30)(0.95) \\
&= 0.028 + 0.096 + 0.112 + 0.057 \\
&= 0.293
\end{aligned}$$

### B3

$$\begin{aligned}
P(F=1 \mid A=1, S=1) &= \frac{P(F=1, A=1, S=1)}{P(A=1, S=1)} \\
&= \frac{P(F=1)P(S=1 \mid F=1) \times \sum_H P(H)P(A=1 \mid F=1, H)}{P(F=0, A=1, S=1) + P(F=1, A=1, S=1)} \\
&= \frac{(0.20)(0.75)[(0.70)(0.80) + (0.30)(0.95)]}{[(0.80)(0.10)([0.70][0.05] + [0.30][0.40])] + P(F=1, A=1, S=1)} \\
&= \frac{(0.15)(0.845)}{[(0.08)(0.155)] + P(F=1, A=1, S=1)} \\
&= \frac{0.12675}{0.0124 + 0.12675} \\
&= \frac{0.12675}{0.13915} \\
&\approx 0.9109
\end{aligned}$$

### B4

**Initial factors after restricting the evidence $S=1$:**

$$\begin{aligned}
\phi_F(F) &= P(F) \\
\phi_H(H) &= P(H) \\
\phi_A(F,H,A) &= P(A\mid F,H) \\
\phi_S(F) &= P(S=1\mid F) \\
\phi_D(A,D) &= P(D\mid A)
\end{aligned}$$

**Eliminate H**

Multiply $\phi_H(H)$ and $\phi_A(F,H,A)$.

- Temporary product scope: $(F,H,A)$
- Variable summed out: $H$
- Resulting factor scope: $(F,A)$

$$\begin{aligned}
g(F,A) &= \sum_H P(H)P(A\mid F,H)
\end{aligned}$$

$$\begin{aligned}
g(0,0) &= (0.70)(0.95)+(0.30)(0.60)=0.845 \\
g(0,1) &= (0.70)(0.05)+(0.30)(0.40)=0.155 \\
g(1,0) &= (0.70)(0.20)+(0.30)(0.05)=0.155 \\
g(1,1) &= (0.70)(0.80)+(0.30)(0.95)=0.845
\end{aligned}$$

**Eliminate F**

Multiply $\phi_F(F)$, $\phi_S(F)$, and $g(F,A)$.

- Temporary product scope: $(F,A)$
- Variable summed out: $F$
- Resulting factor scope: $(A)$

$$\begin{aligned}
h(A) &= \sum_F P(F)P(S=1\mid F)g(F,A)
\end{aligned}$$

$$\begin{aligned}
h(0) &= (0.80)(0.10)(0.845)+(0.20)(0.75)(0.155) \\
&= 0.0676+0.02325 \\
&= 0.09085 \\
h(1) &= (0.80)(0.10)(0.155)+(0.20)(0.75)(0.845) \\
&= 0.0124+0.12675 \\
&= 0.13915
\end{aligned}$$

**Eliminate A**

Multiply $h(A)$ and $\phi_D(A,D)$.

- Temporary product scope: $(A,D)$
- Variable summed out: $A$
- Resulting factor scope: $(D)$

$$\begin{aligned}
q(D) &= \sum_A h(A)P(D\mid A)
\end{aligned}$$

$$\begin{aligned}
q(0) &= (0.09085)(0.95)+(0.13915)(0.15) \\
&= 0.0863075+0.0208725 \\
&= 0.10718 \\
q(1) &= (0.09085)(0.05)+(0.13915)(0.85) \\
&= 0.0045425+0.1182775 \\
&= 0.12282
\end{aligned}$$

**Normalize the final entries**

$$\begin{aligned}
Z &= q(0)+q(1) \\
&= 0.10718+0.12282 \\
&= 0.23
\end{aligned}$$

$$\begin{aligned}
P(D=0\mid S=1) &= \frac{0.10718}{0.23}=0.466 \\
P(D=1\mid S=1) &= \frac{0.12282}{0.23}=0.534
\end{aligned}$$

Therefore:

$$P(D\mid S=1)=
\begin{cases}
P(D=0\mid S=1)=0.466 \\
P(D=1\mid S=1)=0.534
\end{cases}$$

**Compare elimination orders**

For a dense binary table with $n$ variables, the number of entries is $2^n$. The temporary scope includes the variable
being eliminated.

**Order H, F, A:**

| Elimination | Temporary product scope | Number of entries |
|-------------|-------------------------|------------------:|
| H           | $(F,H,A)$               |           $2^3=8$ |
| F           | $(F,A)$                 |           $2^2=4$ |
| A           | $(A,D)$                 |           $2^2=4$ |

Largest temporary scope: $(F,H,A)$, with 8 entries.

**Order A, F, H:**

| Elimination | Temporary product scope | Number of entries |
|-------------|-------------------------|------------------:|
| A           | $(F,H,A,D)$             |          $2^4=16$ |
| F           | $(F,H,D)$               |           $2^3=8$ |
| H           | $(H,D)$                 |           $2^2=4$ |

Largest temporary scope: $(F,H,A,D)$, with 16 entries.

Therefore, the order H, F, A is more memory-efficient because its largest temporary product contains 8 entries, compared
with 16 entries for the order A, F, H.

### B5

$$\begin{aligned}
P(H=1 \mid A=1) &= \frac{P(H=1,A=1)}{P(A=1)} \\
&= \frac{\sum_F P(F)P(H=1)P(A=1 \mid F,H=1)}{0.293} \\
&= \frac{(0.80)(0.30)(0.40)+(0.20)(0.30)(0.95)}{0.293} \\
&= \frac{0.096+0.057}{0.293} \\
&= \frac{0.153}{0.293} \\
&\approx 0.5222
\end{aligned}$$

$$\begin{aligned}
P(H=1 \mid A=1,F=1) &= \frac{P(H=1,A=1,F=1)}{P(A=1,F=1)} \\
&= \frac{P(F=1)P(H=1)P(A=1 \mid F=1,H=1)}{P(F=1)P(H=0)P(A=1 \mid F=1,H=0) + P(F=1)P(H=1)P(A=1 \mid F=1,H=1)} \\
&= \frac{(0.20)(0.30)(0.95)}{(0.20)(0.70)(0.80)+(0.20)(0.30)(0.95)} \\
&= \frac{0.057}{0.112+0.057} \\
&= \frac{0.057}{0.169} \\
&\approx 0.3373
\end{aligned}$$

The probability of $H=1$ decreases from approximately $0.5222$ to $0.3373$ when $F=1$ is also observed. This is an
example of explaining away: since both $F$ and $H$ influence the common effect $A$, observing $F=1$ provides another
explanation for the alert and makes $H=1$ less likely.

Before observing $A$, $F$ and $H$ are independent because they are independent roots in the graph:

$$\begin{aligned}
P(F=1,H=1) &= P(F=1)P(H=1) \\
0.06 &= (0.20)(0.30) \\
0.06 &= 0.06
\end{aligned}$$

After observing $A=1$, they are no longer independent because:

$$\begin{aligned}
P(H=1 \mid A=1,F=1) &\neq P(H=1 \mid A=1) \\
0.3373 &\neq 0.5222
\end{aligned}$$

Therefore, $F$ and $H$ are independent before observing $A$, but become dependent after conditioning on $A=1$.

### B6

One plausible modification would be to add an edge from $H$ to $S$. This would mean that whether a patient seeks
follow-up could influence whether their symptoms are observed or recorded.

In the original graph, $S$ depends only on $F$. Adding this edge would change the conditional probability table
to $P(S \mid F,H)$ instead of $P(S \mid F)$.

This could affect the probabilities produced by the network because the model would now account for differences in
symptom reporting between patients who seek follow-up and those who do not. For example, patients who seek follow-up may
be more likely to have their symptoms identified and recorded. As a result, observing $S=1$ could provide different
evidence about $F$, depending on the value of $H$.

In practice, an inaccurate graph could produce misleading probability estimates. If the model underestimates the effect
of follow-up on symptom reporting, it could overestimate or underestimate the probability of an underlying condition.
This could lead to unnecessary medical attention for some patients or cause patients who need attention to be
overlooked.

Therefore, the structure of the Bayesian network is important because incorrect dependencies can affect its probability
estimates and potentially lead to inappropriate medical decisions.

## Part C

### C1

$$\begin{aligned}
Score(A) &= (1)(2) + (-1)(-1) + (0)(1) \\
&= 3
\end{aligned}$$

$$\begin{aligned}
Score(B) &= (0)(2) + (1)(-1) + (-1)(1) \\
&= -2
\end{aligned}$$

$$\begin{aligned}
Score(C) &= (-1)(2) + (0)(-1) + (1)(1) \\
&= -1
\end{aligned}$$

The highest score is for class A, so the prediction is A. Since the true class is B, an update is required.

$$\begin{aligned}
w_A' &= w_A - x \\
&= (1, -1, 0) - (2, -1, 1) \\
&= (-1, 0, -1)
\end{aligned}$$

$$\begin{aligned}
w_B' &= w_B + x \\
&= (0, 1, -1) + (2, -1, 1) \\
&= (2, 0, 0)
\end{aligned}$$

$$w_C' = (-1, 0, 1)$$

### C2

$$\begin{aligned}
Score(A) &= (-1)(1) + (0)(2) + (-1)(1) \\
&= -2
\end{aligned}$$

$$\begin{aligned}
Score(B) &= (2)(1) + (0)(2) + (0)(1) \\
&= 2
\end{aligned}$$

$$\begin{aligned}
Score(C) &= (-1)(1) + (0)(2) + (1)(1) \\
&= 0
\end{aligned}$$

The highest score is for class B, so the prediction is B. Since the true class is C, an update is required.

$$w_A' = (-1,0,-1)$$

$$\begin{aligned}
w_B' &= w_B - x \\
&= (2, 0, 0) - (1, 2, 1) \\
&= (1, -2, -1)
\end{aligned}$$

$$\begin{aligned}
w_C' &= w_C + x \\
&= (-1, 0, 1) + (1, 2, 1) \\
&= (0, 2, 2)
\end{aligned}$$

### C3

$$\begin{aligned}
Score(A) &= (-1)(3) + (0)(0) + (-1)(1) \\
&= -4
\end{aligned}$$

$$\begin{aligned}
Score(B) &= (1)(3) + (-2)(0) + (-1)(1) \\
&= 2
\end{aligned}$$

$$\begin{aligned}
Score(C) &= (0)(3) + (2)(0) + (2)(1) \\
&= 2
\end{aligned}$$

The highest score is tied for classes B and C, so the prediction is B. Since the true class is C, an update is required.

$$w_A' = (-1,0,-1)$$

$$\begin{aligned}
w_B' &= w_B - x \\
&= (1, -2, -1) - (3, 0, 1) \\
&= (-2, -2, -2)
\end{aligned}$$

$$\begin{aligned}
w_C' &= w_C + x \\
&= (0, 2, 2) + (3, 0, 1) \\
&= (3, 2, 3)
\end{aligned}$$

Although classes B and C are tied for the highest score, the tie-breaking rule selects B because it has priority over C.
Since the predicted class B differs from the true class C, an update is required.

## Part D

### D1

$$\begin{aligned}
\pi_0 &= \frac{N_0}{N} \\
&= \frac{8}{12} \\
&= \frac{2}{3}
\end{aligned}$$

$$\begin{aligned}
\pi_1 &= \frac{N_1}{N} \\
&= \frac{4}{12} \\
&= \frac{1}{3}
\end{aligned}$$

---

For class 0 (Routine):

$$\begin{aligned}
p_{0,1} &= \frac{2+1}{8+2} \\
&= \frac{3}{10} \\
&= 0.3
\end{aligned}$$

$$\begin{aligned}
p_{0,2} &= \frac{1+1}{8+2} \\
&= \frac{2}{10} \\
&= 0.2
\end{aligned}$$

$$\begin{aligned}
p_{0,3} &= \frac{1+1}{8+2} \\
&= \frac{2}{10} \\
&= 0.2
\end{aligned}$$

$$p_0 = (0.3, 0.2, 0.2)$$

For class 1 (Review):

$$\begin{aligned}
p_{1,1} &= \frac{4+1}{4+2} \\
&= \frac{5}{6}
\end{aligned}$$

$$\begin{aligned}
p_{1,2} &= \frac{3+1}{4+2} \\
&= \frac{4}{6} \\
&= \frac{2}{3}
\end{aligned}$$

$$\begin{aligned}
p_{1,3} &= \frac{3+1}{4+2} \\
&= \frac{4}{6} \\
&= \frac{2}{3}
\end{aligned}$$

$$p_1 = \left(\frac{5}{6}, \frac{2}{3}, \frac{2}{3}\right)$$

---

For class 0:

$$\begin{aligned}
\ell_0 &= \log\left(\frac{2}{3}\right) + \log(0.3) + \log(1 - 0.2) + \log(0.2) \\
&= \log\left(\frac{2}{3}\right) + \log(0.3) + \log(0.8) + \log(0.2) \\
&\approx -3.4420
\end{aligned}$$

For class 1:

$$\begin{aligned}
\ell_1 &= \log\left(\frac{1}{3}\right) + \log\left(\frac{5}{6}\right) + \log\left(1 - \frac{2}{3}\right) + \log\left(\frac{2}{3}\right) \\
&= \log\left(\frac{1}{3}\right) + \log\left(\frac{5}{6}\right) + \log\left(\frac{1}{3}\right) + \log\left(\frac{2}{3}\right) \\
&\approx -2.7850
\end{aligned}$$

---

$$\begin{aligned}
W_0 &= e^{\ell_0} \\
&= \left(\frac{2}{3}\right)(0.3)(0.8)(0.2) \\
&= 0.032
\end{aligned}$$

$$\begin{aligned}
W_1 &= e^{\ell_1} \\
&= \left(\frac{1}{3}\right)\left(\frac{5}{6}\right)\left(\frac{1}{3}\right)\left(\frac{2}{3}\right) \\
&= \frac{5}{81}
&\approx 0.06173
\end{aligned}$$

---

$$\begin{aligned}
P(class=1\mid x) &= \frac{W_1}{W_0 + W_1} \\
&= \frac{0.0617284}{0.032 + 0.0617284} \\
&\approx 0.6586
\end{aligned}$$

Therefore:

$$P(class=1 \mid x=(1,0,1)) \approx 0.6586$$

The probability of the case belonging to the Review class is approximately $65.86\%$.

### D3

The validation results for each threshold are:

| Threshold | TP | FP | TN | FN | Accuracy | Total Cost |
|:---------:|:--:|:--:|:--:|:--:|:--------:|:----------:|
|   0.15    | 4  | 4  | 3  | 0  |  0.6364  |     4      |
|   0.50    | 3  | 1  | 6  | 1  |  0.8182  |     5      |
|   0.75    | 1  | 0  | 7  | 3  |  0.7273  |     12     |

The selected threshold is $0.15$

This threshold has the lowest total validation cost of 4, calculated using $Total\ Cost = 4(FN) + FP$

Selecting a threshold based on accuracy could give a different result. For example, a threshold of $0.50$ has the
highest accuracy of approximately $81.82\%$, compared to $63.64\%$ for $0.15$. However, its total cost is higher (5
compared to 4). This is because false negatives are four times more costly than false positives, so minimizing total
cost prioritizes avoiding missed Review cases rather than maximizing the number of correct predictions.

### D4

The selected threshold from validation was $0.15$. Using this threshold, the test results are:

| Metric             | Result |
|--------------------|-------:|
| TP                 |      4 |
| FP                 |      3 |
| TN                 |      4 |
| FN                 |      1 |
| Accuracy           | 66.67% |
| Precision          | 57.14% |
| Recall             | 80.00% |
| Total Cost         |      7 |
| Mean Cost per Case | 0.5833 |

The total cost is calculated as:

$$\begin{aligned}
Total\ Cost &= 4(FN) + FP \\
&= 4(1) + 3 \\
&= 7
\end{aligned}$$

The mean cost per case is:

$$\begin{aligned}
Mean\ Cost &= \frac{7}{12} \\
&\approx 0.5833
\end{aligned}$$

Changing the threshold to $0.50$ after seeing the test labels would invalidate the held-out evaluation because the test
data would then be used to make a model decision. This introduces information from the test set into the evaluation
process, meaning it would no longer provide an independent assessment of the model. To properly assess a retuned model,
the threshold should be selected using a separate validation set or through cross-validation, and the retuned model
should then be evaluated on a new, untouched test set.

One limitation is that the dataset is very small and synthetic, so its results may not represent real support messages
or generalize to real-world support systems.
