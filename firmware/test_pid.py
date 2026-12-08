import unittest
from pid import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_calculation(self):
        pid = PIDController(kp=1.0, ki=0.1, kd=0.01)

        output = pid.compute(
            setpoint=100,
            measurement=80,
            dt=0.1
        )

        self.assertAlmostEqual(output, 22.2)

    def test_output_saturation(self):
        pid = PIDController(kp=10.0, ki=0, kd=0)

        output = pid.compute(
            setpoint=100,
            measurement=0,
            dt=0.1
        )

        self.assertEqual(output, 100)

    def test_invalid_dt(self):
        pid = PIDController(kp=1.0, ki=0.1, kd=0.01)

        with self.assertRaises(ValueError):
            pid.compute(
                setpoint=100,
                measurement=80,
                dt=0
            )


if __name__ == "__main__":
    unittest.main()