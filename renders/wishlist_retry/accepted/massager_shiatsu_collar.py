"""U-shaped Shiatsu neck and shoulder massager with four kneading nodes."""
import sand3d as s3d

LEATHER = ("leather", "#363A42")
FABRIC = ("fabric", "#545962")
NODE = ("plastic", "#E0E4EA")


def build():
    parts = []
    # Curved leather bolster arms seated at z=0
    for side in (-1, 1):
        arm = s3d.at(
            s3d.material(s3d.box(f"leather_bolster_{side}", 110, 210, 115), *LEATHER),
            x=side * 125,
            y=40,
            z=0,
        )
        parts.append(arm)

    # Breathable fabric inner mesh bridge
    mesh = s3d.at(
        s3d.material(s3d.box("fabric_inner_mesh", 140, 150, 24), *FABRIC),
        y=35,
        z=18,
    )
    parts.append(mesh)

    # Four plastic kneading nodes (two outer, two inner)
    with s3d.facets(8):
        for side in (-1, 1):
            outer_node = s3d.at(
                s3d.material(s3d.sphere(f"kneading_node_{side}", 56), *NODE),
                x=side * 125,
                y=-10,
                z=100,
            )
            inner_node = s3d.at(
                s3d.material(s3d.sphere(f"inner_node_{side}", 48), *NODE),
                x=side * 58,
                y=20,
                z=28,
            )
            parts.extend([outer_node, inner_node])

    # Twin arm-loop straps extending to y=-145
    for side in (-1, 1):
        strap = s3d.at(
            s3d.material(s3d.box(f"arm_loop_strap_{side}", 24, 105, 14), *LEATHER),
            x=side * 125,
            y=-92,
            z=8,
        )
        parts.append(strap)

    return s3d.assembly("massager_shiatsu_collar", *parts)
