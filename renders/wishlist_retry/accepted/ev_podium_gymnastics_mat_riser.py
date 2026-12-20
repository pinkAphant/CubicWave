"""2200x1600x420 mm stylized low-poly podium (gymnastics mat riser) seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
FABRIC = ("fabric", "#285898")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Thick beveled pine competition springboard base (2200 x 1600 x 140)
    base = s3d.at(
        s3d.material(s3d.box("pine_springboard_base", 2200, 1600, 140), *PINE),
        z=0,
    )
    parts.append(base)

    # Thick beveled fabric landing mat block (2120 x 1520 x 280 at z=140..420)
    mat = s3d.at(
        s3d.material(s3d.box("fabric_landing_mat", 2120, 1520, 280), *FABRIC),
        z=140,
    )
    parts.append(mat)

    # Front rubber grip strip flush on -Y front face
    grip = s3d.at(
        s3d.material(s3d.box("front_grip_strip", 2080, 16, 60), *RUBBER),
        x=0,
        y=-762,
        z=260,
    )
    parts.append(grip)

    return s3d.assembly("ev_podium_gymnastics_mat_riser", *parts)
