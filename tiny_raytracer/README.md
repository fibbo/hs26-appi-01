# Minimal Raytracer

A basic Python version of [tinyraytracer](https://github.com/ssloy/tinyraytracer).

Physically based rendering is an approach that tries to render images by approximating/simulating the flow of light.

## Requirements

The raytracer only uses the Python standard library.
You only need [uv](https://docs.astral.sh/uv/), which uses the Python version and virtual environment of this repository.

Run all commands below from inside the `tiny_raytracer` folder.

## Running

```
uv run python tiny_raytracer.py
```

This prints the scene and renders it to `out.ppm` (400 x 200 pixels).
You can open the image with Preview on macOS or any image viewer that supports PPM.

The renderer only works once the `Vector` class is implemented.

## Tests

Run all tests:

```
uv run python -m unittest
```

Run the tests of a single file, for example the `Vector` tests:

```
uv run python test_vector.py
```

Run a single test:

```
uv run python -m unittest test_vector.VectorTests.test_addition
```

| Test file          | What it tests                                             |
| ------------------ | --------------------------------------------------------- |
| `test_vector.py`   | `Vector`                                                  |
| `test_light.py`    | `Light`                                                   |
| `test_material.py` | `Material`                                                |
| `test_scene.py`    | `Sphere`, `Scene` and `read_scene` in `tiny_raytracer.py` |

All tests depend on `Vector`, so they fail until it is implemented.

## Exercise

There are `TODO`s in `vector.py` and `tiny_raytracer.py`.

### Part 1: `Vector`

Implement the `Vector` class in `vector.py`.
Each `TODO` names a method you have to write.
Use `test_vector.py` to check your work.
If everything works correctly, all tests succeed.

`study_groups.md` shows how to split this work between study groups.

### Part 2: Render the scene

Once `Vector` works, run `tiny_raytracer.py` and look at `out.ppm`.
The scene is built in code by `build_scene()`.

### Part 3: Read the scene from a file

Implement `read_scene()` in `tiny_raytracer.py`.
It reads `scene.txt` and returns a `Scene`.
The docstring of `read_scene()` describes the file format.
Use `test_scene.py` to check your work.

Then replace `build_scene()` with `read_scene("scene.txt")` in `main()`.

## Classes

Here is an overview of the classes used in `tiny_raytracer.py`.

### `SceneBase`

Base class for all objects in the scene.
It defines `__str__`, `to_json` and `from_json`, which derived classes have to implement.

### `Scene`

A scene contains a list of `lights` and a list of `spheres`.
It can be converted to and from JSON with `to_json` and `from_json`.

### `Light`

A point light with a position (3D vector) and an intensity.

### `Sphere`

A sphere with a center (3D vector), a radius and a material.

### `Material`

A material has a name, a refractive index, an albedo (4D vector), a diffuse color (3D vector) and a specular exponent.
The four albedo values weigh the diffuse, specular, reflected and refracted light.

`Light`, `Sphere` and `Material` can be created either from their values, from a JSON string or from a dict.
