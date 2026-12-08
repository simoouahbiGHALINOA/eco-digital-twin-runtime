import unittest

from eco_digital_twin_runtime import TwinState, advance


class AdvanceTests(unittest.TestCase):
    def test_advances_kinematics_and_temperature(self) -> None:
        result = advance(
            TwinState(0, 2, 20),
            acceleration_m_s2=2,
            ambient_temperature_c=30,
            seconds=1,
            thermal_response_per_second=0.5,
        )
        self.assertEqual(result.position_m, 3)
        self.assertEqual(result.velocity_m_s, 4)
        self.assertEqual(result.temperature_c, 25)

    def test_rejects_invalid_step(self) -> None:
        with self.assertRaises(ValueError):
            advance(TwinState(0, 0, 20), acceleration_m_s2=0, ambient_temperature_c=20, seconds=0)


if __name__ == "__main__":
    unittest.main()
