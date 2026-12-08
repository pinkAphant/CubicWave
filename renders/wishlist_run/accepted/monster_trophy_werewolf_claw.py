"""Severed furred werewolf paw with five curved claws on a walnut plaque."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301E")
FUR = ("bark", "#4E4844")
CLAW = ("plastic", "#DFD8C8")


def build():
    plaque = s3d.at(s3d.material(s3d.box("walnut_plaque", 480, 320, 24), *WALNUT), z=0)
    parts = [plaque]
    with s3d.facets(8):
        for i, (x, y, h) in enumerate(((-120, -20, 300), (-40, 0, 360), (40, 0, 360), (120, -20, 300), (0, 80, 320))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"claw_{i}", 48, h, d2=8), *CLAW), x=x, y=y, z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("furred_paw", 220), *FUR), z=24))
    return s3d.assembly("monster_trophy_werewolf_claw", *parts)
