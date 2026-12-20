"""Ribbed enameled cast-iron pumpkin cocotte with twin loop handles and brass stem knob."""
import sand3d as s3d

ENAMEL = ("painted_metal", "#ea580c")
BRASS = ("brass", "#d4a843")


def build():
    with s3d.facets(8):
        # 8-ribbed pumpkin cocotte body (220 dia x 110 tall)
        pot = s3d.at(s3d.material(s3d.cylinder("pumpkin_cocotte_body", 220, 110), *ENAMEL), z=0)
        ribs = []
        for i in range(8):
            rx = int(round(104 * (i % 4 - 1.5)))
            ry = int(round(104 * (i // 4 - 0.5)))
            ribs.append(s3d.at(s3d.material(s3d.cylinder(f"pot_rib_{i}", 24, 106), *ENAMEL), x=rx, y=ry, z=2))
        pot = s3d.join(pot, *ribs)

        # Twin loop side handles (spanning exact 270 mm width)
        h_left = s3d.at(s3d.material(s3d.box("loop_handle_left", 26, 64, 24), *ENAMEL), x=-122, z=68)
        h_right = s3d.at(s3d.material(s3d.box("loop_handle_right", 26, 64, 24), *ENAMEL), x=122, z=68)

        # Domed lid + brass twisted stem knob (total height 175 mm)
        lid_dome = s3d.at(s3d.material(s3d.dome("pumpkin_lid_dome", 224, 36), *ENAMEL), z=110)
        with s3d.facets(6):
            knob_stem = s3d.at(s3d.material(s3d.cylinder("brass_knob_stem", 22, 22), *BRASS), z=146)
            knob_top = s3d.at(s3d.material(s3d.sphere("brass_knob_top", 22), *BRASS), z=153)
        lid_grp = s3d.group("pumpkin_lid_group", lid_dome, knob_stem, knob_top)
        s3d.joint("lid_lift", lid_grp, on=s3d.bbox(pot, "+Z"), kind="prismatic", axis="Z", range=(0, 120))

    return s3d.assembly("thx_dutch_oven_pumpkin_pot", pot, h_left, h_right, lid_grp)
