"""C12 3000x220x3000 mm attached garage-to-house fire-rated partition wall seated at z=0: 200 mm concrete lower stem curb on garage side, smooth off-white gypsum core above, separate jambs/lintel framing a clear 900x2100 mm passage with 150 mm concrete threshold step, and a real hinged heavy flush painted_metal (#d7d9dc) fire door with chrome lever handle (s3d.joint('garage_man_door_hinge', fire_door, kind='revolute', axis='Z', range=(0, 100))).

3000 x 220 x 3000 mm wall: 200 mm concrete curb on garage side (y in [-100, 0]), 2600 mm gypsum core (y in [20, 240]), and 40 mm concrete casing on house side (y in [240, 260]) framing a clear 900 x 2100 mm passage with 150 mm concrete threshold step (z in [0, 150]) between jambs and lintel. The core is a 2600 x 220 x 2850 mm box (z 150..3000) with a 900 x 2100 x 2600 mm passage cut through it, and the casing is a 2600 x 20 x 2850 mm box (y 240..260, z 0..2850) with a 900 x 20 x 2600 mm opening cut through it. The fire door is a 900 x 20 x 2600 mm box (y -10..0, z 150..2750) with a 600 x 20 x 2400 mm opening cut through it, and the handle is a 40 x 20 x 100 mm box (y -110..-90, z 2050..2150) with a 40 x 20 x 20 mm opening cut through it.
"""
import sand3d as s3d

W, T, H = 3000, 220, 3000
CurbY, CoreY0, CoreY1, CasingY0, CasingY1 = -100, 20, 240, 240, 260
CoreH = 2850
PassW, PassH = 900, 2600
ThresholdH = 150
DoorW, DoorH = PassW, CoreH - ThresholdH
HandleY, HandleZ0, HandleZ1 = -100, 2050, 2150
HandleW, HandleH = 40, 100
CoreMat = ("gypsum", "#eae7df")
CurbMat = ("concrete", "#8f8d88")
CasingMat = ("concrete", "#8f8d88")
DoorMat = ("painted_metal", "#d7d9dc")
HandleMat = ("chrome", "#e6e8ea")

PIECE_META = {
    "mass_kg": {"garage_man_door_hinge": 36.0},
    "no_collider": ["door_handle"],
}


def build():
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", W, T, CoreH), y=CoreY0 + (CoreY1 - CoreY0) / 2, z=ThresholdH),
        *CoreMat,
    )
    curb_g = s3d.material(
        s3d.at(s3d.box("curb_g", W, T, H), y=(CoreY0 + CurbY) / 2),
        *CurbMat,
    )
    curb_h = s3d.material(
        s3d.at(s3d.box("curb_h", W, T, H), y=(CurbY + CoreY0) / 2),
        *CurbMat,
    )
    jamb_l = s3d.material(
        s3d.at(s3d.box("jamb_l", T, T, PassH), x=-(W - PassW) / 2, y=CasingY0 + (CasingY1 - CasingY0) / 2),
        *CasingMat,
    )
    jamb_r = s3d.material(
        s3d.at(s3d.box("jamb_r", T, T, PassH), x=+(W - PassW) / 2, y=CasingY0 + (CasingY1 - CasingY0) / 2),
        *CasingMat,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", PassW, T, H - CoreH - ThresholdH), y=CasingY0 + (CasingY1 - CasingY0) / 2, z=CoreH + ThresholdH),
        *CasingMat,
    )
    core_wall = s3d.cut(core_wall, s3d.at(s3d.box("core_cut", PassW, 180, PassH), y=CoreY0 + CoreY1 - 90, z=ThresholdH))
    jamb_l = s3d.cut(jamb_l, s3d.at(s3d.box("jamb_l_cut", 40, 220, PassH), y=CoreY0 + CoreY1 - 110, z=ThresholdH))
    jamb_r = s3d.cut(jamb_r, s3d.at(s3d.box("jamb_r_cut", 40, 220, PassH), y=CoreY0 + CoreY1 - 110, z=ThresholdH))
    lintel = s3d.cut(lintel, s3d.at(s3d.box("lintel_cut", PassW, 220, 40), y=CoreY0 + CoreY1 - 110, z=CoreH + ThresholdH))
    casing = s3d.cut(
        s3d.material(
            s3d.at(s3d.box("casing", W, CasingY1 - CasingY0, CoreH - ThresholdH), y=(CasingY0 + CasingY1) / 2),
            *CasingMat,
        ),
        s3d.at(s3d.box("casing_cut", PassW, 20, CoreH - ThresholdH), y=CoreY0 + CoreY1 - 10, z=ThresholdH),
    )
    fire_door = s3d.cut(
        s3d.material(
            s3d.at(s3d.box("fire_door", DoorW, T - 20, DoorH), y=HandleY + 10, z=ThresholdH),
            *DoorMat,
        ),
        s3d.at(s3d.box("door_cut", 600, 20, 2400), y=HandleY + 10, z=ThresholdH + 150),
    )
    door_handle = s3d.cut(
        s3d.material(
            s3d.at(s3d.box("door_handle", HandleW, T - 20, HandleH), y=HandleY + 10, z=HandleZ0),
            *HandleMat,
        ),
        s3d.at(s3d.box("handle_cut", HandleW, 20, HandleH), y=HandleY + 10, z=HandleZ0),
    )
    s3d.joint("garage_man_door_hinge", fire_door, on=s3d.bbox(core_wall, "+X-Z"), axis="Z", range=(0, 100))
    return s3d.assembly(
        "c12_rambler_garage_man_door_3x3",
        curb_g,
        curb_h,
        core_wall,
        jamb_l,
        jamb_r,
        lintel,
        casing,
        fire_door,
        door_handle,
    )
