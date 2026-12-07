"""Classic pyramidal walnut clockwork metronome with oscillating brass pendulum."""
import sand3d as s3d

WALNUT = ("walnut", "#633D22")
BRASS = ("brass", "#DBAE4E")
STEEL = ("steel", "#5A6068")
CHROME = ("chrome", "#DFE4EA")


def build():
    base_sec = s3d.at(s3d.rect(116, 116, r=4), z=0)
    top_sec = s3d.at(s3d.rect(54, 54, r=4), z=210)
    raw_shell = s3d.loft("metronome_body", base_sec, top_sec)
    raw_shell = s3d.material(raw_shell, *WALNUT)

    recess_cut = s3d.at(s3d.box("face_recess", 46, 22, 162), x=0, y=-42, z=28)
    body = s3d.cut(raw_shell, recess_cut)

    cap = s3d.at(s3d.material(s3d.box("top_cap", 58, 58, 14), *WALNUT), z=210)

    face_plate = s3d.at(
        s3d.material(s3d.box("tempo_face_plate", 42, 10, 154), *BRASS),
        x=0,
        y=-34,
        z=30,
    )

    with s3d.facets(8):
        key_shaft = s3d.at(
            s3d.material(s3d.cylinder("winding_shaft", 10, 16), *CHROME),
            x=42,
            y=0,
            z=64,
            ry=90,
        )
    key_wing = s3d.at(
        s3d.material(s3d.box("winding_key", 10, 24, 14), *CHROME),
        x=53,
        y=0,
        z=64,
    )

    rod = s3d.at(
        s3d.material(s3d.box("pendulum_rod", 8, 8, 142), *STEEL),
        x=0,
        y=-42,
        z=34,
    )
    weight_pts = [(-14, 0), (14, 0), (10, 26), (-10, 26)]
    weight = s3d.at(
        s3d.material(s3d.extrude("pendulum_weight", s3d.poly(weight_pts), 12), *BRASS),
        x=0,
        y=-36,
        z=108,
        rx=90,
    )
    pendulum_group = s3d.group("pendulum_assembly", rod, weight)

    pivot = s3d.joint(
        "pendulum_pivot",
        pendulum_group,
        on=s3d.bbox(body, "-Y-Z"),
        kind="revolute",
        axis="Y",
        range=(-28, 28),
    )

    return s3d.assembly(
        "inst_metronome_pyramid",
        body,
        cap,
        face_plate,
        key_shaft,
        key_wing,
        pivot,
    )
