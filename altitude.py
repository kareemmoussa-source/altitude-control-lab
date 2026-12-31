"""One-dimensional altitude experiment in SI units. Simulation only."""
import argparse
import csv
from typing import NamedTuple


class Sample(NamedTuple):
    time: float
    height: float
    thrust: float
    integral: float
    disturbance: float


def simulate(anti_windup=True, dt=0.01, duration=20.0, target=5.0):
    """Start in hover. Apply a downward force from 8 to 10 seconds."""
    if dt <= 0 or duration <= 0:
        raise ValueError("Time step and duration must be positive")
    mass, gravity, maximum = 1.0, 9.81, 13.0
    kp, ki, kd = 5.0, 2.0, 3.5
    height = velocity = integral = 0.0
    for step in range(round(duration / dt) + 1):
        time = step * dt
        load = -5.0 if 8 <= time < 10 else 0.0
        error = target - height
        request = mass * gravity + kp * error + ki * integral - kd * velocity
        thrust = min(maximum, max(0.0, request))
        yield Sample(time, height, thrust, integral, load)
        # Freeze the integrator only if the error drives saturation further.
        if not anti_windup or (request - thrust) * error <= 0:
            integral += error * dt
        velocity += dt * ((thrust + load) / mass - gravity)
        height += velocity * dt


def metrics(rows):
    """Default experiment: initial overshoot and peak error after load release."""
    return (max(0.0, max(r.height - 5 for r in rows if r.time < 8)),
            max(abs(r.height - 5) for r in rows if r.time >= 10))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", help="Write both trajectories to a CSV file")
    args = parser.parse_args()
    runs = {mode: list(simulate(mode)) for mode in (False, True)}
    for mode, data in runs.items():
        peak, deviation = metrics(data)
        print(f"Anti-windup {mode}: overshoot {peak:.3f} m, "
              f"max error from 10 s {deviation:.3f} m")
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["anti_windup", *Sample._fields])
            for mode, data in runs.items():
                writer.writerows((mode, *row) for row in data)
