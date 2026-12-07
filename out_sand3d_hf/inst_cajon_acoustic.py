"""Seated acoustic percussion box cajon on 4 rubber feet with rear sound port."""
import sand3d as s3d

BOX_W = 310
BOX_D = 298
BOX_H = 462
WALL_T = 18

RUBBER = ("rubber", "#23262A")
BIRCH = ("birch", "#D8B480")
WALNUT = ("walnut", "#664024")
FOAM = ("foam", "#32363D")


def build():
    parts = []
    with s3d.facets(8):
        for name, fx, fy in [
            ("foot_fl", -118, -118),
            ("foot_fr", 118, -118),
            ("foot_bl", -118, 118),
            ("foot_br", 118, 118),
        ]:
            parts.append(
                s3d.at(s3d.material(s3d.cylinder(name, 36, 16), *RUBBER), x=fx, y=fy, z=0)
            )

    # Build 5-panel birch enclosure cleanly so hollow interior has zero boolean island artifacts
    bottom_panel = s3d.at(
        s3d.material(s3d.box("birch_bottom_panel", BOX_W, BOX_D, WALL_T), *BIRCH),
        y=6, z=16,
    )
    top_panel = s3d.at(
        s3d.material(s3d.box("birch_top_panel", BOX_W, BOX_D, WALL_T), *BIRCH),
        y=6, z=16 + BOX_H - WALL_T,
    )
    side_h = BOX_H - 2 * WALL_T
    left_panel = s3d.at(
        s3d.material(s3d.box("birch_left_panel", WALL_T, BOX_D, side_h), *BIRCH),
        x=-(BOX_W - WALL_T) // 2, y=6, z=16 + WALL_T,
    )
    right_panel = s3d.at(
        s3d.material(s3d.box("birch_right_panel", WALL_T, BOX_D, side_h), *BIRCH),
        x=(BOX_W - WALL_T) // 2, y=6, z=16 + WALL_T,
    )
    back_w = BOX_W - 2 * WALL_T
    back_raw = s3d.at(
        s3d.material(s3d.box("birch_back_panel", back_w, WALL_T, side_h), *BIRCH),
        y=6 + (BOX_D - WALL_T) // 2, z=16 + WALL_T,
    )
    with s3d.facets(12):
        port_rot = s3d.at(s3d.cylinder("rear_sound_port", 120, 40), rx=90)
        sound_port = s3d.at(port_rot, y=6 + (BOX_D - WALL_T) // 2, z=180)
    back_panel = s3d.cut(back_raw, sound_port)

    tapa = s3d.at(
        s3d.material(s3d.box("walnut_tapa_faceplate", BOX_W, 12, BOX_H), *WALNUT),
        y=-149, z=16,
    )
    seat_pad = s3d.at(
        s3d.material(s3d.box("foam_seat_pad", 270, 270, 12), *FOAM),
        z=478,
    )
    parts.extend([
        bottom_panel, top_panel, left_panel, right_panel, back_panel,
        tapa, seat_pad,
    ])
    return s3d.assembly("inst_cajon_acoustic", *parts)
