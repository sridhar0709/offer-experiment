from pathlib import Path
import json
import numpy as np
from scipy.stats import binomtest, norm


def experiment(seed=710):
    rng = np.random.default_rng(seed)
    assignment = rng.integers(2, size=40000)
    purchase = rng.random(len(assignment)) < 0.12 + 0.014 * assignment
    n = np.bincount(assignment)
    rates = np.bincount(assignment, weights=purchase) / n
    mismatch = binomtest(int(n[1]), len(assignment), 0.5).pvalue
    lift = rates[1] - rates[0]
    se = np.sqrt(np.sum(rates * (1 - rates) / n))
    lo, hi = lift + np.array([-1, 1]) * norm.ppf(0.975) * se
    return dict(users=n.tolist(), conversion=rates.tolist(), split_p=mismatch, lift=lift, interval=[lo, hi], net_per_user=25 * lift - 0.15, decision='Investigate allocation' if mismatch < 0.01 else 'Roll out' if lo * 25 > 0.15 else 'Hold')


if __name__ == "__main__":
    result = experiment()
    print(result["decision"])
    Path(__file__).with_name("results.json").write_text(json.dumps(result, indent=2) + "\n")
