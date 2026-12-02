"""CS3346A Fall 2026 A3. Implement only these two functions.

Use Python's standard library. Keep these names and signatures.
Do not replace the algorithms with a prebuilt classifier or hardcoded results.
"""
import math
from a3_support import (NBModel, validate_training, validate_query,
                        probability_one_from_log_scores)

def fit_nb(X, y, alpha=1.0):
    """Return NBModel using empirical priors and Bernoulli Laplace smoothing.

    X: list of n binary rows, each with d >= 1 features.
    y: n binary class labels, containing both classes.
    priors[c] = N_c / n; p_one[c][j] = (N_cj+alpha)/(N_c+2*alpha).
    Support any positive feature count and positive alpha; do not mutate inputs.
    """
    n, d = validate_training(X, y, alpha)

    # Count examples and feature-one occurrences for each class.
    class_counts = [0, 0]
    feature_counts = [[0] * d for _ in range(2)]

    for i in range(n):
        c = y[i]
        class_counts[c] += 1

        for j in range(d):
            if X[i][j] == 1:
                feature_counts[c][j] += 1

    # Calculate class priors and smoothed feature probabilities.
    priors = [0.0, 0.0]
    p_one = [[0.0] * d for _ in range(2)]

    for c in range(2):
        priors[c] = class_counts[c] / n

        for j in range(d):
            p_one[c][j] = (
                (feature_counts[c][j] + alpha)
                / (class_counts[c] + 2 * alpha)
            )

    return NBModel(priors, p_one)


def posterior_one(model, x):
    """Return P(class=1 | x) under the fitted Bernoulli naive Bayes model.

    Include BOTH present and absent feature likelihoods. Compute two log scores
    with math.log, then use probability_one_from_log_scores(log0, log1).
    """
    validate_query(model, x)

    # Calculate the log score for each class.
    log_scores = []

    for c in range(2):
        score = math.log(model.priors[c])

        for j in range(len(x)):
            p = model.p_one[c][j]

            if x[j] == 1:
                score += math.log(p)
            else:
                score += math.log(1 - p)

        log_scores.append(score)

    return probability_one_from_log_scores(
        log_scores[0], log_scores[1]
    )
