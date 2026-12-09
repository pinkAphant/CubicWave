"""Pair of geometric folded-paper origami cranes on a walnut display plinth."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
CRANE_A = ("fabric", "#F4F4F0")
CRANE_B = ("fabric", "#FF5983")


def build():
    parts = []
    # Walnut display plinth (180 x 140 x 24 mm at z=0)
    plinth = s3d.at(
        s3d.material(s3d.box("walnut_plinth", 180, 140, 24), *WALNUT),
        z=0,
    )
    parts.append(plinth)

    with s3d.facets(8):
        for idx, (cx, cy, mat, h_body, h_stem) in enumerate([
            (-42, 0, CRANE_A, 68, 56),
            (42, 0, CRANE_B, 58, 48),
        ]):
            # Brass wire rod connecting plinth to crane body
            rod = s3d.at(
                s3d.material(s3d.cylinder(f"brass_rod_{idx}", 10, h_stem), *BRASS),
                x=cx,
                y=cy,
                z=24,
            )
            # Folded-paper origami crane body + wings + head + beak
            body = s3d.at(
                s3d.material(s3d.box(f"crane_body_{idx}", 44, 36, h_body), *mat),
                x=cx,
                y=cy,
                z=24 + h_stem,
            )
            wing_l = s3d.at(
                s3d.material(s3d.wedge(f"crane_wing_l_{idx}", 48, 32, 24), *mat),
                x=cx - 34,
                y=cy,
                z=24 + h_stem + 18,
            )
            wing_r = s3d.at(
                s3d.material(s3d.wedge(f"crane_wing_r_{idx}", 48, 32, 24), *mat),
                x=cx + 34,
                y=cy,
                z=24 + h_stem + 18,
            )
            head = s3d.at(
                s3d.material(s3d.box(f"crane_head_{idx}", 18, 18, 22), *mat),
                x=cx,
                y=cy - 26,
                z=24 + h_stem + h_body - 14,
            )
            parts.extend([rod, body, wing_l, wing_r, head])

    return s3d.assembly("hobby_origami_crane_display", *parts)
