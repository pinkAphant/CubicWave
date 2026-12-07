"""Ceiling-suspended brass pub stemware hanging rack with 10 inverted wine glasses."""
import sand3d as s3d

BRASS = ("brass", "#D4A446")
WALNUT = ("walnut", "#5B3822")
GLASS = ("glass", "#E6F4F8")

WIDTH = 1200
DEPTH = 440
HEIGHT = 560


def build():
    parts = []
    # Four vertical brass downrods (z=260..560)
    with s3d.facets(8):
        for dx in (-540, 540):
            for dy in (-180, 180):
                rod = s3d.at(
                    s3d.material(s3d.cylinder(f"rack_downrod_{dx}_{dy}", 20, 300), *BRASS),
                    x=dx,
                    y=dy,
                    z=260,
                )
                parts.append(rod)

    # Rectangular walnut-and-brass overhead shelf frame at z=220..260
    left_bar = s3d.at(s3d.material(s3d.box("rack_frame_left", 40, DEPTH, 40), *WALNUT), x=-580, z=220)
    right_bar = s3d.at(s3d.material(s3d.box("rack_frame_right", 40, DEPTH, 40), *WALNUT), x=580, z=220)
    front_bar = s3d.at(s3d.material(s3d.box("rack_frame_front", WIDTH - 80, 40, 40), *WALNUT), y=-200, z=220)
    back_bar = s3d.at(s3d.material(s3d.box("rack_frame_back", WIDTH - 80, 40, 40), *WALNUT), y=200, z=220)
    parts.extend([left_bar, right_bar, front_bar, back_bar])

    # 5 slotted brass wine-glass channels (z=190..220) suspending 10 inverted wine glasses (z=0..190)
    for c_idx in range(5):
        cx = -420 + c_idx * 210
        channel = s3d.at(
            s3d.material(s3d.box(f"rack_brass_channel_{c_idx + 1}", 30, 360, 30), *BRASS),
            x=cx,
            z=190,
        )
        parts.append(channel)

        with s3d.facets(6):
            for g_idx, gy in enumerate([-95, 95]):
                foot = s3d.at(
                    s3d.material(s3d.cylinder(f"glass_foot_{c_idx}_{g_idx}", 64, 14), *GLASS),
                    x=cx,
                    y=gy,
                    z=176,
                )
                stem = s3d.at(
                    s3d.material(s3d.cylinder(f"glass_stem_{c_idx}_{g_idx}", 14, 86), *GLASS),
                    x=cx,
                    y=gy,
                    z=90,
                )
                bowl = s3d.at(
                    s3d.material(s3d.cone(f"glass_bowl_{c_idx}_{g_idx}", 72, 90, d2=18), *GLASS),
                    x=cx,
                    y=gy,
                    z=0,
                )
                parts.extend([foot, stem, bowl])

    return s3d.assembly("bar_overhead_glass_rack", *parts)
