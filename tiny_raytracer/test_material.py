import unittest

from material import Material
from vector import Vector


class MaterialTests(unittest.TestCase):
    def setUp(self):
        self.material = Material(
            "test", 1.2, Vector(1.0, 0.8, 0.0, 0.3), Vector(0.8, 0.7, 0.3), 100
        )
        self.material_string = (
            '{"name": "test", "refractive_index": 1.2, '
            '"albedo": [1.0, 0.8, 0.0, 0.3], "diffuse_color": [0.8, 0.7, 0.3], '
            '"specular_exponent": 100}'
        )
        self.material_dict = {
            "name": "test",
            "refractive_index": 1.2,
            "albedo": [1.0, 0.8, 0.0, 0.3],
            "diffuse_color": [0.8, 0.7, 0.3],
            "specular_exponent": 100,
        }

    def test_constructors_arguments(self):
        self.assertEqual(Material(self.material_dict), self.material)
        self.assertEqual(Material(self.material_string), self.material)

    def test_to_json(self):
        self.assertEqual(self.material.to_json(), self.material_string)


if __name__ == "__main__":
    unittest.main()
