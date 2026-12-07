"""C12 3000x6000x3000 mm contemporary open-riser mono-stringer staircase at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2c3137")
OAK = ("oak", "#c4945a")
CABLE = ("brushed_steel", "#bcc3ca")
WALNUT = ("walnut", "#5E3A20")


def _sloped_bar(name, x_pos, y0, z0, y1, z1, w, thick, mat):
    pts = [(-z0, y0), (-z1, y1), (-z1 - thick, y1), (-z0 - thick, y0)]
    return s3d.at(s3d.material(s3d.extrude(name, s3d.poly(pts), w), *mat), x=x_pos - w // 2, ry=90)


def build():
    parts = []
    # Lower floor anchor plate (3000 x 600 x 30 at y=-2700, z=0) & upper landing deck (3000 x 1200 x 120 at y=2400, z=2880)
    lower_plate = s3d.at(s3d.material(s3d.box("lower_anchor_plate", 3000, 600, 30), *STEEL), y=-2700, z=0)
    upper_deck = s3d.at(s3d.material(s3d.box("upper_landing_deck", 3000, 1200, 120), *OAK), y=2400, z=2880)
    parts.extend([lower_plate, upper_deck])

    for sx in (-1, 1):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"landing_col_{sx}", 140, 140, 2880), *STEEL),
                x=sx * 1360,
                y=2860,
                z=0,
            )
        )

    # Central stepped steel spine + 15 saddle plates + 15 oak treads (tread 14 at z=2752..2817)
    for i in range(15):
        sy = -2260 + i * 280
        sz = i * 182
        sw = 240 - (i % 2) * 8
        seg_z = 26 if i == 0 else sz
        seg = s3d.at(s3d.material(s3d.box(f"spine_seg_{i}", sw, 360, 240), *STEEL), y=sy, z=seg_z)
        saddle = s3d.at(s3d.material(s3d.box(f"saddle_plate_{i}", 320, 200, 24), *STEEL), y=sy, z=sz + 180)
        tread = s3d.at(s3d.material(s3d.box(f"oak_tread_{i}", 1440, 300, 65), *OAK), y=sy, z=sz + 204)
        parts.extend([seg, saddle, tread])

        # Stanchions on lower 11 treads so handrail stays <= 3000 mm
        if i in (0, 3, 6, 9):
            for sx in (-1, 1):
                stanchion = s3d.at(
                    s3d.material(s3d.box(f"stanchion_{i}_{sx}", 30, 30, 820), *STEEL),
                    x=sx * 700,
                    y=sy,
                    z=sz + 269,
                )
                parts.append(stanchion)

    # Top spine bridge connecting spine_seg_14 to upper_landing_deck
    parts.append(s3d.at(s3d.material(s3d.box("spine_top_bridge", 224, 360, 340), *STEEL), y=1800, z=2560))

    # Four horizontal brushed_steel rail bars + walnut grip rail along both sides (<=3000 mm Z)
    for sx in (-1, 1):
        for iz, dz in enumerate((180, 340, 500, 660)):
            parts.append(
                _sloped_bar(
                    f"cable_rail_{sx}_{iz}",
                    sx * 700,
                    -2260 + iz * 4,
                    269 + dz,
                    260 - iz * 4,
                    9 * 182 + 269 + dz,
                    16 + iz * 2,
                    16,
                    CABLE,
                )
            )
        parts.append(_sloped_bar(f"walnut_grip_{sx}", sx * 700, -2260, 269 + 800, 260, 9 * 182 + 269 + 800, 48, 44, WALNUT))

    return s3d.assembly("c12_stair_open_riser_mono_3x6", *parts)
