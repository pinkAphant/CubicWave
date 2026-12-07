"""Stacked column of 4 plastic dairy milk crates with 4 milk jugs in top crate."""
import sand3d as s3d

CRATE_MATS = [
    ("blue", ("plastic", "#1F66A8")),
    ("red", ("plastic", "#C8322C")),
    ("yellow", ("plastic", "#E6B422")),
    ("green", ("plastic", "#2E7D46")),
]
MILK_WHITE = ("glossy_plastic", "#F2F4F0")
CAP_RED = ("glossy_plastic", "#C82824")

SIZE = 340
CRATE_H = 266


def build():
    parts = []
    # Four interlocking crates stacked at z=0..1064
    for idx, (cname, mat) in enumerate(CRATE_MATS):
        cz = idx * CRATE_H
        crate_outer = s3d.at(
            s3d.material(s3d.box(f"milk_crate_{cname}", SIZE, SIZE, CRATE_H), *mat),
            z=cz,
        )
        crate_cav = s3d.at(
            s3d.box(f"crate_cav_{cname}", SIZE - 32, SIZE - 32, CRATE_H - 16),
            z=cz + 16,
        )
        crate = s3d.cut(crate_outer, crate_cav)
        parts.append(crate)

    # Top crate holds four chunky white 1-gallon milk jugs with red caps reaching z=1120
    top_floor_z = 3 * CRATE_H + 16
    with s3d.facets(6):
        for jx in (-72, 72):
            for jy in (-72, 72):
                jug = s3d.at(
                    s3d.material(s3d.box(f"milk_jug_{jx}_{jy}", 124, 124, 240), *MILK_WHITE),
                    x=jx,
                    y=jy,
                    z=top_floor_z,
                )
                neck = s3d.at(
                    s3d.material(s3d.cylinder(f"milk_neck_{jx}_{jy}", 42, 32), *MILK_WHITE),
                    x=jx,
                    y=jy,
                    z=top_floor_z + 240,
                )
                cap = s3d.at(
                    s3d.material(s3d.cylinder(f"milk_cap_{jx}_{jy}", 46, 34), *CAP_RED),
                    x=jx,
                    y=jy,
                    z=top_floor_z + 272,
                )
                parts.extend([jug, neck, cap])

    return s3d.assembly("bodega_milk_crate_stack", *parts)
