"""Ceremonial painted courtyard elephant statue seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#CFC8BC")
RED = ("fabric", "#D62424")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # Four seated elephant legs
        for sx in (-180, 180):
            for sy in (-220, 220):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"elephant_leg_{sx}_{sy}", 130, 320), *MARBLE), x=sx, y=sy, z=0))

        # Plump elephant body
        parts.append(s3d.at(s3d.material(s3d.sphere("elephant_body", 520), *MARBLE), z=260))

        # Head & ears
        parts.append(s3d.at(s3d.material(s3d.sphere("elephant_head", 340), *MARBLE), y=-280, z=480))
        parts.append(s3d.at(s3d.material(s3d.box("elephant_ear_l", 40, 220, 260), *MARBLE), x=-180, y=-240, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("elephant_ear_r", 40, 220, 260), *MARBLE), x=180, y=-240, z=520))

        # Raised trunk
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_trunk", 90, 380), *MARBLE), y=-420, z=420, rx=25))

        # Red & gold howdah saddle blanket
        parts.append(s3d.at(s3d.material(s3d.box("howdah_blanket", 480, 460, 40), *RED), z=520))
        parts.append(s3d.at(s3d.material(s3d.box("howdah_trim", 500, 480, 20), *GOLD), z=540))

    return s3d.assembly("wf_diwali_temple_elephant_statue", *parts)
