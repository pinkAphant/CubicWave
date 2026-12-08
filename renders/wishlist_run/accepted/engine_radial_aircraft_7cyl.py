"""Seven-cylinder radial aircraft engine on floor stand seated at z=0."""
import math
import sand3d as s3d

ALU = ("aluminium", "#B8C0C8")
STEEL = ("steel", "#464A50")
COPPER = ("copper", "#B87333")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    with s3d.facets(12):
        # Floor stand seated at z=0
        base = s3d.at(s3d.material(s3d.box("stand_base", 420, 420, 40), *DARK), z=0)
        post = s3d.at(s3d.material(s3d.box("stand_post", 120, 120, 320), *DARK), z=40)
        parts.extend([base, post])

        # Central crankcase ring (z=360..620)
        crankcase = s3d.at(s3d.material(s3d.cylinder("crankcase", 340, 260), *ALU), z=360)
        parts.append(crankcase)

        # Seven finned steel cylinders radiating outward
        for i in range(7):
            ang = i * (2 * math.pi / 7)
            cx = int(round(320 * math.cos(ang)))
            cy = int(round(320 * math.sin(ang)))
            cyl = s3d.at(s3d.material(s3d.cylinder(f"cylinder_{i}", 140, 340), *STEEL), x=cx, y=cy, z=420)
            parts.append(cyl)
            # Copper pushrod tubes connecting crankcase to cylinders
            rod = s3d.at(s3d.material(s3d.cylinder(f"pushrod_{i}", 24, 220), *COPPER), x=int(round(220 * math.cos(ang))), y=int(round(220 * math.sin(ang))), z=480)
            parts.append(rod)

        # Propeller hub and spinner nose cone
        hub = s3d.at(s3d.material(s3d.cylinder("prop_hub", 220, 120), *DARK), z=620)
        spinner = s3d.at(s3d.material(s3d.cone("prop_spinner", 220, 240, d2=40), *ALU), z=740)
        parts.extend([hub, spinner])

    return s3d.assembly("engine_radial_aircraft_7cyl", *parts)
