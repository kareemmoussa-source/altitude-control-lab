# Drone altitude control in Simulink

**Kareem Moussa · University of Padua · Control Systems**

The archived response to a 1 m command reached 90% of the target about 0.70 s after crossing 10%. The negative gust trace stayed within 9 mm of the target at every recorded sample from 4 s onward.

![The curves overlap during the climb. After four seconds the negative gust trace falls slightly below the target.](traces.png)

## Measurements from MATLAB figures

| Metric | [Nominal](nominal.csv) | [Negative gust](negative.csv) |
| --- | ---: | ---: |
| Samples over 10 s | 68 | 69 |
| Rise time, 10–90% | 0.70 s | 0.70 s |
| Settling time, ±2% | 1.14 s | 1.14 s |
| Sampled overshoot | 1.09% | 1.09% |
| Height at 10 s | 1.00758 m | 0.99854 m |
| Recorded U range | −1.54 to 10 N | −1.54 to 10 N |

Each CSV pairs height and command at matching timestamps extracted from the original MATLAB figures. Times use linear interpolation between samples. Settling means the last entry into the band through the end of the record. The final sample does not establish steady-state accuracy. Both traces meet the rise, overshoot and settling targets at the resolution shown. Positive gust and mass variation results are unavailable.

## Model and signal checks

The [saved model](Finalmodel.slx) uses a continuous parallel PID with P = 8, I = 2, D = 3, filter coefficient 30 and back-calculation gain 1. The parameter script specifies 1 kg, gravity of 9.81 m/s² and nominal damping of 2 N·s/m.

- **Thrust limit.** The PID clips its correction to ±10 N before adding 9.81 N of gravity compensation. The saved scope taps the sum. The plotted U instead settles close to zero in the nominal case, consistent with a correction signal. The diagram permits a total command up to 19.81 N. These figures cannot verify the 10 N total thrust requirement.
- **Drag.** The saved force sum subtracts velocity directly. The output of the damping gain is disconnected. The specified damping coefficient therefore does not enter the force balance through that block.
- **Disturbance.** The saved step ends at 0 N. The negative trace comes from a separately labelled figure. Its exact run configuration is unavailable.

For a new validation run, connect the damping gain output to the force sum, apply limits to the total thrust with corresponding anti-windup feedback, and log both the correction and total thrust. With a 10 N ceiling, a 1.2 kg vehicle requires 11.77 N just to hover. That test cannot maintain altitude under the stated limit.

## Reproduce the analysis

From this directory, run `python metrics.py` with Python 3. Run `python chart.py` with Matplotlib 3.6+ to regenerate the chart.

To inspect the saved design in MATLAB and Simulink R2024b, run the following from this folder.

```matlab
run('params_drone.m')
open_system('Finalmodel')
sim('Finalmodel')
```

The published copy removes local user metadata and retains the original block wiring. The Python analysis was run on the archived signals. Simulink was not rerun during portfolio preparation. The analysis scripts and documentation were prepared with AI assistance.
