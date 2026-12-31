"""Measure the archived 1 m step responses using linear interpolation."""
import csv
from pathlib import Path


def read(name):
    with Path(__file__).with_name(name + ".csv").open() as f:
        return list(zip(*(tuple(map(float, row.values())) for row in csv.DictReader(f))))


def crossing(t, y, level):
    for i in range(1, len(y)):
        if y[i - 1] < level <= y[i]:
            return t[i-1] + (t[i]-t[i-1]) * (level-y[i-1]) / (y[i]-y[i-1])
    raise ValueError("No crossing")


def measure(name):
    t, y, u = read(name)
    assert t[0] == 0 and t[-1] == 10 and list(t) == sorted(t)
    rise = crossing(t, y, .9) - crossing(t, y, .1)
    last = max(i for i, h in enumerate(y) if abs(h - 1) > .02)
    if last == len(t) - 1:
        settle = float("inf")
    else:
        edge = .98 if y[last] < 1 else 1.02
        settle = t[last] + (t[last+1]-t[last])*(edge-y[last])/(y[last+1]-y[last])
    print(f"{name} ({len(t)} samples) | rise {rise:.4f} s | settling {settle:.4f} s")
    print(f"overshoot {100*(max(y)-1):.4f}% | final {y[-1]:.6f} m")
    print(f"max error from 4 s {max(abs(h-1) for s,h in zip(t,y) if s>=4):.6f} m")
    print(f"scope U range {min(u):.4f} to {max(u):.4f} N")


if __name__ == "__main__":
    for case in ("nominal", "negative"):
        measure(case)
