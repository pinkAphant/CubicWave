"""Countertop 4-faucet chrome T-bar draft beer tap tower."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
CHROME = ("chrome", "#DCE2E8")
TAP_MATS = [
    ("red", ("glossy_plastic", "#D93829")),
    ("gold", ("glossy_plastic", "#E6B422")),
    ("green", ("glossy_plastic", "#2A7B4F")),
    ("blue", ("glossy_plastic", "#1E4B8A")),
]


def build():
    parts = []
    # Recessed brushed_steel drip-tray base (460 x 180 x 26) at z=0..26, y=-40..+140?
    # Wait: total Y=260 -> drip tray at y=-40 (y=-130..+50), column at y=+40..+130!
    tray_outer = s3d.at(
        s3d.material(s3d.box("tower_drip_tray", 460, 180, 26), *STEEL),
        y=-40,
        z=0,
    )
    tray_cav = s3d.at(
        s3d.box("tower_tray_cavity", 436, 156, 12),
        y=-40,
        z=14,
    )
    tray = s3d.cut(tray_outer, tray_cav)
    grate = s3d.at(
        s3d.material(s3d.box("tower_drip_grate", 430, 150, 10), *STEEL),
        y=-40,
        z=14,
    )
    parts.extend([tray, grate])

    # Vertical chrome riser column (d=88, h=300, facets(12)) at y=+86 (spanning y=+42..+130 -> total Y=260!)
    with s3d.facets(12):
        column = s3d.at(
            s3d.material(s3d.cylinder("tower_chrome_column", 88, 300), *CHROME),
            y=86,
            z=16,
        )
        # Horizontal chrome T-header cylinder (d=84, l=420) centered at z=320
        header = s3d.at(
            s3d.material(s3d.cylinder("tower_t_header", 84, 420), *CHROME),
            x=-210,
            y=86,
            z=320,
            ry=90,
        )
        parts.extend([column, header])

    # 4 chrome pouring spouts + colored tap handles reaching z=440
    with s3d.facets(8):
        for idx, (tname, mat) in enumerate(TAP_MATS):
            tx = -150 + idx * 100
            faucet = s3d.at(
                s3d.material(s3d.cylinder(f"tower_faucet_{tname}", 22, 60), *CHROME),
                x=tx,
                y=54,
                z=320,
                rx=90,
            )
            spout = s3d.at(
                s3d.material(s3d.cylinder(f"tower_spout_{tname}", 16, 40), *CHROME),
                x=tx,
                y=2,
                z=280,
            )
            handle = s3d.at(
                s3d.material(s3d.cone(f"tower_tap_handle_{tname}", 20, 110, d2=32), *mat),
                x=tx,
                y=10,
                z=330,
            )
            parts.extend([faucet, spout, handle])

    return s3d.assembly("bar_beer_tap_tower_4", *parts)
