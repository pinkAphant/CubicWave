"""20L stamped-steel red gasoline jerrycan with X-cross indents, triple-bar handle, and hinged cap."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#C42822")
STEEL = ("brushed_steel", "#B0B6BE")

W, D, H = 340, 170, 470


def build():
    parts = []
    # Main stamped-steel body (340 x 170 x 396) with X-cross stiffening indents on both broad faces
    body_raw = s3d.extrude("jerrycan_body", s3d.rect(340, 170, chamfer=16), 396)
    body_raw = s3d.at(s3d.material(body_raw, *CRIMSON), z=0)

    # Recessed X-cross indents on front (-Y) and back (+Y)
    indent_f1 = s3d.at(s3d.box("x_indent_f1", 22, 16, 250), x=0, y=-82, z=190, ry=38)
    indent_f2 = s3d.at(s3d.box("x_indent_f2", 22, 16, 250), x=0, y=-82, z=190, ry=-38)
    indent_b1 = s3d.at(s3d.box("x_indent_b1", 22, 16, 250), x=0, y=82, z=190, ry=38)
    indent_b2 = s3d.at(s3d.box("x_indent_b2", 22, 16, 250), x=0, y=82, z=190, ry=-38)
    body = s3d.cut(body_raw, indent_f1, indent_f2, indent_b1, indent_b2)
    parts.append(body)

    # Triple-bar top tubular carry handle bridge (z=394..470)
    with s3d.facets(8):
        for hy in (-46, 0, 46):
            bar = s3d.at(
                s3d.material(s3d.cylinder(f"handle_bar_{hy}", 20, 210), *CRIMSON),
                x=-45, y=hy, z=458, ry=90,
            )
            parts.append(bar)
    for hx in (-45, 145):
        riser = s3d.at(s3d.material(s3d.box(f"handle_riser_{hx}", 22, 120, 72), *CRIMSON), x=hx, y=0, z=392)
        parts.append(riser)

    # Angled filler neck collar (stationary parent for `spout_cap_hinge`)
    with s3d.facets(10):
        neck = s3d.at(
            s3d.material(s3d.cylinder("filler_neck_collar", 52, 48), *CRIMSON),
            x=-112, y=0, z=390, ry=-24,
        )
        parts.append(neck)

    # Real stamped-steel cam-lock spout cap hinged via `spout_cap_hinge` (axis='Y', range=(0, 110))
    cap_lid = s3d.at(s3d.material(s3d.box("cam_lock_spout_cap", 56, 56, 20), *STEEL), x=-126, y=0, z=434, ry=-24)
    cap_latch = s3d.at(s3d.material(s3d.box("cam_lock_latch_tab", 28, 20, 12), *CRIMSON), x=-148, y=0, z=420, ry=-24)
    cap_group = s3d.group("spout_cap_group", cap_lid, cap_latch)

    cap_hinge = s3d.joint(
        "spout_cap_hinge",
        cap_group,
        on=s3d.bbox(neck, "+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 110),
    )
    parts.append(cap_hinge)

    return s3d.assembly("garage_jerrycan_red", *parts)
