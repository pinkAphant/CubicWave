"""Collapsible street market ofrenda stand with turquoise trestle shelves."""
import sand3d as s3d

TEAL = ("painted_metal", "#228A84")
MAGENTA = ("fabric", "#E0287A")
COPPER = ("copper", "#C0723C")
BRASS = ("brass", "#D8A84E")

WIDTH = 1100
DEPTH = 580
HEIGHT = 1220


def build():
    parts = []
    # 4 trestle legs at z=0..1120
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"trestle_leg_{sx}_{sy}", 48, 48, 1120), *TEAL),
                x=sx * 500,
                y=sy * 240,
                z=0,
            )
            parts.append(leg)

    # 3 tiered shelves (z=220, 620, 1020)
    for idx, sz in enumerate((220, 620, 1020)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"trestle_shelf_{idx}", WIDTH, DEPTH, 36), *TEAL),
            z=sz,
        )
        parts.append(shelf)

    # Magenta fabric runner draped across shelves
    runner = s3d.at(
        s3d.material(s3d.box("magenta_runner", 360, DEPTH + 20, 14), *MAGENTA),
        z=1056,
    )
    parts.append(runner)

    # Copper copal censer on top shelf
    with s3d.facets(8):
        censer = s3d.at(
            s3d.material(s3d.cylinder("copal_censer", 140, 110), *COPPER),
            x=-280,
            z=1056,
        )
        lid = s3d.at(
            s3d.material(s3d.cone("censer_lid", 140, 54, d2=24), *BRASS),
            x=-280,
            z=1166,
        )
        parts.extend([censer, lid])

    return s3d.assembly("wf_ddlm_ofrenda_market_folding", *parts)
