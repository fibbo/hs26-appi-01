import unittest
from pathlib import Path

from light import Light
from material import Material
from scene import Scene
from sphere import Sphere
from vector import Vector

from tiny_raytracer import read_scene

SCENE_FILE = Path(__file__).parent / "scene.txt"


class SceneTests(unittest.TestCase):
    def setUp(self):
        glass = Material(
            "glass", 1.5, Vector(0.0, 0.5, 0.1, 0.8), Vector(0.6, 0.7, 0.8), 125
        )
        self.sphere = Sphere(Vector(-1.0, -1.5, -12.0), 2, glass)
        self.scene = Scene(
            lights=[Light(Vector(-20, 20, 20), 1.5)], spheres=[self.sphere]
        )

    def test_sphere_round_trip(self):
        sphere = Sphere(self.sphere.to_json())
        self.assertEqual(sphere.center, self.sphere.center)
        self.assertEqual(sphere.radius, self.sphere.radius)
        self.assertEqual(sphere.material, self.sphere.material)

    def test_scene_round_trip(self):
        scene = Scene()
        scene.from_json(self.scene.to_json())
        self.assertEqual(scene.lights, self.scene.lights)
        self.assertEqual(scene.to_json(), self.scene.to_json())

    def test_read_scene(self):
        scene = read_scene(SCENE_FILE)
        self.assertEqual(len(scene.lights), 3)
        self.assertEqual(len(scene.spheres), 4)
        self.assertEqual(scene.lights[0], self.scene.lights[0])
        glass_sphere = scene.spheres[1]
        self.assertEqual(glass_sphere.center, self.sphere.center)
        self.assertEqual(glass_sphere.radius, self.sphere.radius)
        self.assertEqual(glass_sphere.material, self.sphere.material)

    def test_scenes_do_not_share_lists(self):
        self.assertIsNot(Scene().lights, Scene().lights)
        self.assertIsNot(Scene().spheres, Scene().spheres)


if __name__ == "__main__":
    unittest.main()
