"""Crystal Vapor Infuser 640x520x840 mm seated at z=0: walnut plinth, brass bellows pump feeding a glass bell jar enclosing a glowing amethyst crystal."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
BRASS = ("brass", "#D4A448")
GLASS = ("glass", "#E4D8FF")
AMETHYST = ("light", "#C458FF")


def build():
    parts = []
    with s3d.facets(10):
        plinth = s3d.at(s3d.material(s3d.box("walnut_plinth", 640, 520, 90), *WALNUT), z=0)
        parts.append(plinth)
        # brass bellows pump on the left feeding the jar
        pump_base = s3d.at(s3d.material(s3d.cylinder("pump_base", 150, 60), *BRASS), x=-200, z=90)
        parts.append(pump_base)
        for i in range(4):
            rib = s3d.at(s3d.material(s3d.cylinder(f"bellows_rib_{i}", 130, 26), *BRASS), x=-200, z=150 + i * 40)
            parts.append(rib)
        pump_cap = s3d.at(s3d.material(s3d.cone("pump_cap", 130, 60, d2=60), *BRASS), x=-200, z=310)
        parts.append(pump_cap)
        # feed pipe from pump to jar
        pipe = s3d.at(s3d.material(s3d.cylinder("feed_pipe", 40, 220), *BRASS), x=-120, z=120, ry=90)
        parts.append(pipe)
        # glass bell jar on a brass collar
        collar = s3d.at(s3d.material(s3d.cylinder("jar_collar", 300, 50), *BRASS), x=60, z=90)
        parts.append(collar)
        jar = s3d.at(s3d.material(s3d.cylinder("bell_jar", 260, 560), *GLASS), x=60, z=140)
        parts.append(jar)
        jar_top = s3d.at(s3d.material(s3d.dome("jar_dome", 260, 140), *GLASS), x=60, z=700)
        parts.append(jar_top)
        # glowing amethyst crystal inside the jar
        with s3d.facets(6):
            crystal = s3d.at(s3d.material(s3d.cone("amethyst_crystal", 120, 300, d2=20), *AMETHYST), x=60, z=150)
            parts.append(crystal)
    return s3d.assembly("alchemy_crystal_vapor_infuser", *parts)
