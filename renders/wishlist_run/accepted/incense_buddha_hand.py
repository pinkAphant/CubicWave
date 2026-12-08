"""Sculpted ceramic palm-and-fingers backflow burner seated at z=0 cradling a ceramic pool basin."""
import sand3d as s3d

CERAMIC = ("ceramic", "#8C8A84")
POOL = ("ceramic", "#3888B8")


def build():
    parts = []
    with s3d.facets(12):
        # Sculpted palm base seated at z=0
        palm = s3d.at(
            s3d.material(s3d.cylinder("palm_base", 118, 42), *CERAMIC),
            z=0,
        )
        parts.append(palm)

        # Four curled finger ridges rising along the front edge
        for i in range(4):
            fx = -36 + i * 24
            finger = s3d.at(
                s3d.material(s3d.cylinder(f"finger_ridge_{i}", 22, 112), *CERAMIC),
                x=fx,
                y=-34,
                z=42,
            )
            parts.append(finger)

        # Thumb ridge rising on the side
        thumb = s3d.at(
            s3d.material(s3d.cylinder("thumb_ridge", 24, 96), *CERAMIC),
            x=42,
            y=18,
            z=42,
        )
        parts.append(thumb)

        # Cradled blue ceramic pool basin
        basin = s3d.at(
            s3d.material(s3d.cylinder("pool_basin", 76, 24), *POOL),
            x=-4,
            y=14,
            z=42,
        )
        parts.append(basin)

    return s3d.assembly("incense_buddha_hand", *parts)
