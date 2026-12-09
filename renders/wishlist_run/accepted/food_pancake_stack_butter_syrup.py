"""Ceramic breakfast plate with 5 pancakes, butter pat, and syrup pitcher."""
import sand3d as s3d

PLATE = ("ceramic", "#F6F4EC")
OAK = ("oak", "#C68642")
BUTTER = ("plastic", "#FFDF5A")
SYRUP = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(12):
        # Ceramic breakfast plate (220 mm dia, z=0..22)
        plate = s3d.at(s3d.material(s3d.cylinder("ceramic_plate", 220, 22), *PLATE), z=0)
        parts.append(plate)

        # Tall stack of 5 oak pancakes (z=22..92)
        for i in range(5):
            pancake = s3d.at(
                s3d.material(s3d.cylinder(f"pancake_{i}", 150, 14), *OAK),
                x=-25,
                y=0,
                z=22 + i * 14,
            )
            parts.append(pancake)

        # Melting butter pat on top of stack (z=92..104)
        butter = s3d.at(
            s3d.material(s3d.box("butter_pat", 28, 28, 12), *BUTTER),
            x=-25,
            y=0,
            z=92,
        )
        parts.append(butter)

        # Glass syrup pitcher seated beside plate (z=0..115)
        pitcher = s3d.at(
            s3d.material(s3d.cylinder("syrup_pitcher", 68, 100), *SYRUP),
            x=76,
            y=0,
            z=0,
        )
        spout = s3d.at(
            s3d.material(s3d.cone("syrup_spout", 36, 15, d2=14), *SYRUP),
            x=76,
            y=0,
            z=100,
        )
        parts.extend([pitcher, spout])

    return s3d.assembly("food_pancake_stack_butter_syrup", *parts)
