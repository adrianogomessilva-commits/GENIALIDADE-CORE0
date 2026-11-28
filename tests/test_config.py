
import unittest

from core.config import SystemConfig


class TestSystemConfig(unittest.TestCase):

    def test_default_configuration(self):
        config = SystemConfig()

        self.assertEqual(
            config.system_name,
            "GENIALIDADE CORE0"
        )
        self.assertEqual(config.version, "0.2.0")
        self.assertEqual(config.environment, "development")
        self.assertFalse(config.debug)

    def test_valid_configuration(self):
        config = SystemConfig(
            environment="testing",
            debug=True
        )

        self.assertTrue(config.validate())

    def test_invalid_environment(self):
        with self.assertRaises(ValueError):
            SystemConfig(environment="unknown")

    def test_invalid_debug(self):
        with self.assertRaises(ValueError):
            SystemConfig(debug="yes")

    def test_configuration_dictionary(self):
        config = SystemConfig()
        data = config.to_dict()

        self.assertEqual(data["system_name"], "GENIALIDADE CORE0")
        self.assertEqual(data["version"], "0.2.0")


if __name__ == "__main__":
    unittest.main()
