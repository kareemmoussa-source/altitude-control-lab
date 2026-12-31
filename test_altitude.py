import unittest
from altitude import simulate, metrics


class AltitudeTests(unittest.TestCase):
    def test_hover(self):
        for row in simulate(target=0, duration=3):
            self.assertEqual(row.height, 0)
            self.assertEqual(row.thrust, 9.81)

    def test_limits_and_load(self):
        for mode in (False, True):
            rows = list(simulate(mode))
            self.assertTrue(all(0 <= r.thrust <= 13 for r in rows))
            self.assertEqual([r.time for r in rows if r.disturbance],
                             [i * 0.01 for i in range(800, 1000)])

    def test_integrator_during_initial_saturation(self):
        self.assertEqual(list(simulate(True, duration=.1))[-1].integral, 0)
        self.assertGreater(list(simulate(False, duration=.1))[-1].integral, 0)

    def test_step_size_sensitivity(self):
        for mode in (False, True):
            coarse = metrics(list(simulate(mode)))
            fine = metrics(list(simulate(mode, dt=.005)))
            for x, y in zip(coarse, fine):
                self.assertAlmostEqual(x, y, delta=.05)

    def test_overshoot(self):
        self.assertLess(metrics(list(simulate(True)))[0],
                        metrics(list(simulate(False)))[0])


if __name__ == "__main__":
    unittest.main()
