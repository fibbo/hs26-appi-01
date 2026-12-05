import json

from scene_base import SceneBase
from vector import Vector


class Material(SceneBase):
    """
    Material which is used to calculate the color of a ray or the refraction
    has to be calculated.
    """

    def __init__(self, *args):
        if len(args) == 5:
            self.name = args[0]
            self.refractive_index = args[1]
            self.albedo = args[2]
            self.diffuse_color = args[3]
            self.specular_exponent = args[4]
            return

        if len(args) == 1 and isinstance(args[0], str):
            material_dict = json.loads(args[0])
        elif len(args) == 1 and isinstance(args[0], dict):
            material_dict = args[0]
        else:
            raise TypeError(
                "Material needs (name, refractive_index, albedo, diffuse_color, "
                "specular_exponent), a JSON string or a dict"
            )

        self.name = material_dict["name"]
        self.refractive_index = material_dict["refractive_index"]
        self.albedo = Vector(*material_dict["albedo"])
        self.diffuse_color = Vector(*material_dict["diffuse_color"])
        self.specular_exponent = material_dict["specular_exponent"]

    def __str__(self):
        return (
            f"{self.name} - refractive index: {self.refractive_index}, "
            f"albedo: {self.albedo}, diffuse color: {self.diffuse_color}, "
            f"specular exponent: {self.specular_exponent}"
        )

    def __eq__(self, other):
        return (
            self.name == other.name
            and self.specular_exponent == other.specular_exponent
            and self.albedo == other.albedo
            and self.refractive_index == other.refractive_index
            and self.diffuse_color == other.diffuse_color
        )

    def to_json(self):
        material_dict = {
            "name": self.name,
            "refractive_index": self.refractive_index,
            "albedo": self.albedo.components,
            "diffuse_color": self.diffuse_color.components,
            "specular_exponent": self.specular_exponent,
        }
        return json.dumps(material_dict)
