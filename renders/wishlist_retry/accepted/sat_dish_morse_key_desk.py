"""Brass straight-key Morse telegraph & sounder pad on walnut base."""
import sand3d as s3d

WALNUT = ("walnut", "#6E462A")
BRASS = ("brass", "#C49A42")
KNOB = ("plastic", "#1E2022")


def build():
    parts = []
    # Walnut bevelled base (180 x 240 x 24 mm at z=0)
    base = s3d.at(s3d.material(s3d.box("walnut_base", 180, 240, 24), *WALNUT), z=0)
    parts.append(base)

    # Twin brass binding posts (>=10 mm thick, z=24..44)
    with s3d.facets(12):
        post_l = s3d.at(s3d.material(s3d.cylinder("binding_post_l", 16, 20), *BRASS), x=-60, y=-80, z=24)
        post_r = s3d.at(s3d.material(s3d.cylinder("binding_post_r", 16, 20), *BRASS), x=60, y=-80, z=24)
        parts.extend([post_l, post_r])

    # Brass pivoted lever bar (z=24..44)
    lever_bar = s3d.at(s3d.material(s3d.box("brass_lever_bar", 140, 24, 20), *BRASS), x=0, y=20, z=24)
    parts.append(lever_bar)

    # Black plastic finger knob (z=44..95)
    with s3d.facets(12):
        knob = s3d.at(s3d.material(s3d.cylinder("finger_knob", 36, 51), *KNOB), x=0, y=20, z=44)
        parts.append(knob)

    return s3d.assembly("sat_dish_morse_key_desk", *parts)
