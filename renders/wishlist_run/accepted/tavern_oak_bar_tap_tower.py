"""Oak & brass bar tap tower with three pull handles and drip tray."""
import sand3d as s3d

COPPER = ("copper", "#C46E38")
OAK = ("oak", "#6E482C")
BRASS = ("brass", "#D8A84E")
PORCELAIN = ("ceramic", "#F2EFE6")

TRAY_W = 460
TRAY_D = 340
TRAY_H = 44
POST_H = 380
BRIDGE_H = 136


def build():
    parts = []
    # Copper drip tray base seated at z=0
    tray_outer = s3d.at(
        s3d.material(s3d.box("copper_drip_tray", TRAY_W, TRAY_D, TRAY_H), *COPPER),
        z=0,
    )
    tray_cav = s3d.at(
        s3d.box("drip_tray_cavity", TRAY_W - 24, TRAY_D - 24, TRAY_H - 12),
        z=12,
    )
    drip_tray = s3d.cut(tray_outer, tray_cav)
    parts.append(drip_tray)

    # Oak tap bridge posts and arched top beam (z = 44 .. 560)
    for side, px in (("left", -180), ("right", 180)):
        post = s3d.at(
            s3d.material(s3d.box(f"oak_bridge_post_{side}", 44, 60, POST_H), *OAK),
            x=px,
            z=TRAY_H,
        )
        parts.append(post)

    bridge_beam = s3d.at(
        s3d.material(s3d.box("oak_bridge_beam", TRAY_W, 64, BRIDGE_H), *OAK),
        z=TRAY_H + POST_H,
    )
    parts.append(bridge_beam)

    # Three brass pull handles with porcelain medallions
    with s3d.facets(10):
        for idx, tx in enumerate((-120, 0, 120), start=1):
            tap_stem = s3d.at(
                s3d.material(s3d.cylinder(f"brass_tap_stem_{idx}", 28, 110), *BRASS),
                x=tx,
                y=-10,
                z=TRAY_H + 180,
            )
            tap_handle = s3d.at(
                s3d.material(s3d.cylinder(f"brass_pull_handle_{idx}", 24, 96), *BRASS),
                x=tx,
                y=-10,
                z=TRAY_H + 290,
            )
            medallion = s3d.at(
                s3d.material(s3d.cylinder(f"porcelain_medallion_{idx}", 44, 16), *PORCELAIN),
                x=tx,
                y=-32,
                z=TRAY_H + 220,
                rx=90,
            )
            parts.extend([tap_stem, tap_handle, medallion])

    return s3d.assembly("tavern_oak_bar_tap_tower", *parts)
