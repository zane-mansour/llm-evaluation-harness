import math
import re


def normalize_text(text):
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9\s]', ' ', str(text).lower())).strip()


def exact_match(prediction, expected, normalize=True):
    if normalize:
        return normalize_text(prediction) == normalize_text(expected)
    return str(prediction) == str(expected)


def numeric_match(prediction, expected, tolerance=1e-6):
    try:
        return abs(float(prediction) - float(expected)) <= tolerance
    except (TypeError, ValueError):
        return False


def pass_at_k(n, c, k):
    """Unbiased pass@k estimator from n samples with c successes."""
    if n < 1 or not 0 <= c <= n or not 1 <= k <= n:
        raise ValueError('require n >= 1, 0 <= c <= n, and 1 <= k <= n')
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)
