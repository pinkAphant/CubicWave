"""Full-size hexagonal vampire coffin with crimson velvet lining and hinged lid."""
import sand3d as s3d

WALNUT = ("walnut", "#341E16")
VELVET = ("velvet", "#801622")
BRASS = ("brass", "#D4A23E")

WIDTH = 780
LENGTH = 2050
HEIGHT = 620


def build():
    parts = []
    # Hexagonal coffin body (z=0..420)
    with s3d.facets(6):
        outer = s3d.at(
            s3d.material(s3d.cylinder("coffin_body", 780, 420), *WALNUT),
            z=0,
        )
        inner_cut = s3d.at(
            s3d.cylinder("coffin_cavity", 680, 360),
            z=80,
        )
        body = s3d.cut(outer, inner_cut)
        parts.append(body)

    # Plush crimson velvet interior lining & pillow (z=80..160)
    with s3d.facets(6):
        lining = s3d.at(
            s3d.material(s3d.cylinder("velvet_lining", 670, 80), *VELVET),
            z=80,
        )
        pillow = s3d.at(
            s3d.material(s3d.cylinder("velvet_pillow", 420, 60), *VELVET),
            y=620,
            z=160,
        )
        parts.extend([lining, pillow])

    # Brass side handles (4 handles, 2 per side)
    with s3d.facets(6):
        for side, hx in [("left", -370), ("right", 370)]:
            for idx, hy in enumerate([-420, 420]):
                handle = s3d.at(
                    s3d.material(s3d.cylinder(f"brass_handle_{side}_{idx}", 48, 140), *BRASS),
                    x=hx,
                    y=hy,
                    z=220,
                )
                parts.append(handle)

    # Hinged lid (z=420..620)
    with s3d.facets(6):
        lid_outer = s3d.at(
            s3d.material(s3d.cylinder("coffin_lid", 780, 200), *WALNUT),
            z=420,
        )
        lid_inset = s3d.at(
            s3d.material(s3d.cylinder("lid_velvet_inlay", 560, 20), *VELVET),
            z=600,
        )
        lid_group = s3d.group("coffin_lid_group", lid_outer, lid_inset)
        parts.append(s3d.joint("lid_hinge", lid_group, on=s3d.bbox(body, "+X+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("sd_vampire_coffin_open_velvet_lined", *parts)
