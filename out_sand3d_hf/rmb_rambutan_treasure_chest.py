"""Crimson-spined rambutan treasure chest with brass banding, hinged domed lid, and pearly aril orb inside."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#B81D3A")
LIME_GOLD = ("brass", "#C9A838")
WALNUT = ("walnut", "#5A3620")
PEARL = ("ceramic", "#F4EFE6")

W, D, BASE_H = 640, 420, 280
WALL_T = 24
LID_H = 140


def build():
    base_raw = s3d.at(s3d.box("chest_base", W, D, BASE_H), z=0)
    base_box = s3d.material(s3d.shell(base_raw, WALL_T, open="+Z"), *WALNUT)

    # Brass corner bands (4 vertical corner straps flush on outer faces)
    bands = []
    for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        bx = sx * (W // 2 + 12)
        by = sy * (D // 2 + 12)
        bands.append(
            s3d.at(
                s3d.material(s3d.box(f"corner_band_{i}", 24, 24, BASE_H), *LIME_GOLD),
                x=bx,
                y=by,
                z=0,
            )
        )

    # Pearly aril orb resting inside the chest floor (z = WALL_T)
    with s3d.facets(12):
        aril_orb = s3d.at(
            s3d.material(s3d.sphere("pearly_aril_orb", 140), *PEARL),
            x=0,
            y=0,
            z=WALL_T,
        )

    # Hinged lid group: arched crimson shell + brass front latch + rambutan spikes on top
    lid_shell_raw = s3d.at(s3d.box("lid_shell", W, D, LID_H), z=BASE_H)
    lid_shell = s3d.material(s3d.shell(lid_shell_raw, WALL_T, open="-Z"), *CRIMSON)
    front_latch = s3d.at(
        s3d.material(s3d.box("front_latch", 64, 18, 48), *LIME_GOLD),
        x=0,
        y=-(D // 2) - 9,
        z=BASE_H - 24,
    )

    lid_parts = [lid_shell, front_latch]
    with s3d.facets(8):
        for idx, sx in enumerate([-200, -100, 0, 100, 200]):
            for jdx, sy in enumerate([-100, 0, 100]):
                spike = s3d.at(
                    s3d.material(s3d.cone(f"lid_spike_{idx}_{jdx}", 32, 52, d2=12), *LIME_GOLD),
                    x=sx,
                    y=sy,
                    z=BASE_H + LID_H,
                )
                lid_parts.append(spike)

    lid_group = s3d.group("chest_lid_group", *lid_parts)
    s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(base_box, "+Z+Y"),
        kind="revolute",
        axis="-X",
        range=(0, 105),
    )

    return s3d.assembly("rmb_rambutan_treasure_chest", base_box, *bands, aril_orb, lid_group)
