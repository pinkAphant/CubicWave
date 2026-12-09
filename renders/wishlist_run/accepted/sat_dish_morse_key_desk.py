"""Brass straight-key Morse telegraph and sounder pad seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#6E462A")
BRASS = ("brass", "#C49A42")
KNOB = ("plastic", "#1E2022")


def build():
    parts = []
    # Walnut bevelled base (180 x 240 x 24 mm at z=0)
    base = s3d.at(s3d.material(s3d.box("walnut_base", 180, 240, 24), *WALNUT), z=0)
    parts.append(base)

    # Twin binding posts (s3d.facets(12))
    with s3d.facets(12):
        for side, px in [("left", -64), ("right", 64)]:
            post = s3d.at(s3d.material(s3d.cylinder(f"binding_post_{side}", 18, 28), *BRASS), x=px, y=-84, z=24)
            parts.append(post)

    # Brass sounder coil block & yoke
    sounder = s3d.at(s3d.material(s3d.box("sounder_block", 110, 72, 42), *BRASS), y=56, z=24)
    parts.append(sounder)

    # Pivoted brass lever bar + plastic finger knob (top at z=95)
    lever = s3d.at(s3d.material(s3d.box("brass_lever_bar", 28, 148, 14), *BRASS), y=-24, z=62)
    pivot = s3d.at(s3d.material(s3d.box("lever_pivot", 36, 36, 38), *BRASS), y=42, z=24)
    knob = s3d.at(s3d.material(s3d.cylinder("finger_knob", 32, 24), *KNOB), y=-84, z=71)
    parts.extend([lever, pivot, knob])

    return s3d.assembly("sat_dish_morse_key_desk", *parts)
