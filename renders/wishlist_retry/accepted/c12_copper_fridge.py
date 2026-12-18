"""Rust C12 copper skin fridge seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("painted_metal", "#3a8e7e")
DARK = ("steel", "#2b2f34")
CHROME = ("chrome", "#c6ccd2")
WARM = ("light", "#ffe0a8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 750, 750, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 750, 750, 1770), *COPPER), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 690, 30, 420), *OXIDE), y=-380, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("main_door", 690, 30, 1220), *OXIDE), y=-380, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 30, 50, 300), *CHROME), x=270, y=-400, z=850))
    parts.append(s3d.at(s3d.material(s3d.box("vent", 500, 20, 120), *DARK), y=380, z=180))
    return s3d.assembly("c12_copper_fridge", *parts)
