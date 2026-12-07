import numpy as np

A = np.array([[0.7, 0.3], [0.3, 0.7]])
B = np.array([[0.9, 0.1], [0.2, 0.8]])


def filtering(observations):
    """Return posterior beliefs for sequence of 0 (umbrella), 1 (no umbrella)."""
    b = np.array([0.5, 0.5])
    results = []
    likelihood = 1.0
    for t, o in enumerate(observations):
        if o not in (0, 1):
            raise ValueError("Observation must be 0 or 1")
        if t > 0:
            b = b @ A
        prior = b.copy()
        b *= B[:, o]
        z = b.sum()
        if z == 0:
            raise ValueError("Impossible observation")
        likelihood *= z
        b /= z
        results.append((prior, b.copy()))
    return results, likelihood


if __name__ == "__main__":
    history, likelihood = filtering([0, 0, 1])
    for t, (prior, posterior) in enumerate(history, start=1):
        print(f"Day {t}: predict={prior}, posterior={posterior}")
    print(f"Sequence likelihood: {likelihood:.6f}")
