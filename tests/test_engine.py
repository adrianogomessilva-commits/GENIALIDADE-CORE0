import unittest

from core.engine import GenialidadeCore


class TestGenialidadeCore(unittest.TestCase):

    def test_initialization(self):
        core = GenialidadeCore()

        result = core.initialize()

        self.assertEqual(
            result["system"],
            "GENIALIDADE CORE0"
        )

        self.assertEqual(
            result["version"],
            "0.1.0"
        )

        self.assertEqual(
            result["status"],
            "READY"
        )


if __name__ == "__main__":
    unittest.main()