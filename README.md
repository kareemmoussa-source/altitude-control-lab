# Drone altitude control

## [Simulink coursework · 1 m climb](simulink/)

The recorded climb settled within ±2% in **1.14 s** with **1.09% overshoot**. The centre panel shows how a negative disturbance at 4 s affected the final centimetre of tracking. The [model review](simulink/README.md) explains why the archived command trace cannot certify total thrust limits.

![Archived MATLAB altitude and command traces](simulink/traces.png)

[Model](simulink/Finalmodel.slx) · [Parameters](simulink/params_drone.m) · [Measurements](simulink/metrics.py)

---

## Independent Python experiment · 5 m climb

The following experiment uses different controller gains, a different plant and a 13 N thrust ceiling.

What happens when a PID controller asks for more thrust than the motors can provide? This one-axis simulation compares two controllers with the same gains. One keeps accumulating position error during saturation. The other pauses integration when that error would push the command farther beyond the limit.

![Altitude response with and without conditional integration. The dashed curve overshoots more on ascent. Both fall during the load.](response.svg)

### Results

The target is 5 m above the initial hover. An extra downward force acts from 8 to 10 seconds.

| Controller | Overshoot before 8 s | Largest absolute error from 10 to 20 s |
| --- | ---: | ---: |
| PID | 2.179 m | 6.863 m |
| PID with conditional integration | 0.567 m | 6.774 m |

**Initial overshoot fell by 74%.** The peak error after load release changed by only 9 cm. While the load acts, holding altitude requires 14.81 N and the actuator can supply only 13 N. Both controllers lose height. The vehicle still has downward velocity when the load ends.

### Reproduce the experiment

Python 3.9+ with no third-party packages. Run from the repository root.

```sh
python altitude.py --csv trajectory.csv
python -m unittest -v
python plot.py
```

[Simulation](altitude.py) · [Five tests](test_altitude.py) · [Chart generator](plot.py)

The CSV records time (s), relative height (m), applied thrust (N), integrated error (m·s) and external force (N). Negative height means below the initial hover. The model has no ground plane.

### Model and scope

The 1 kg point mass obeys `a = (thrust + disturbance) / mass − gravity`. The controller adds gravity compensation to proportional, integral and velocity feedback with gains 5, 2 and 3.5. Thrust is clipped to 0–13 N. Semi-implicit Euler updates velocity before position every 10 ms. The tests compare the reported metrics with a 5 ms run.

This AI-assisted Python example revisits the topic of my Simulink coursework. The parameters and results belong to this simulation only. It omits attitude, drag, sensor noise and motor dynamics and is unsuitable for flight.

