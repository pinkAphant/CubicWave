"""Hinged triptych Dia de los Muertos portrait shrine with marigold shelf and candles (640x360x720mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1E")
BRASS = ("brass", "#D6A84A")
MARIGOLD = ("light", "#FF9A18")
CANDLE = ("plastic", "#F2EAD8")
FLAME = ("light", "#FFBE3B")
FRAME = ("painted_metal", "#282C34")


def build():
    # Base plinth and hollow center shrine box (open -Y front)
    base = s3d.at(s3d.material(s3d.box("shrine_base_plinth", 640, 360, 48), *WALNUT), z=0)
    back = s3d.at(s3d.material(s3d.box("shrine_back_wall", 420, 24, 610), *WALNUT), y=120, z=48)
    side_l = s3d.at(s3d.material(s3d.box("shrine_side_l", 24, 216, 610), *WALNUT), x=-198, y=0, z=48)
    side_r = s3d.at(s3d.material(s3d.box("shrine_side_r", 24, 216, 610), *WALNUT), x=198, y=0, z=48)
    roof = s3d.at(s3d.material(s3d.wedge("shrine_gable_roof", 440, 260, 62, top=160), *WALNUT), y=12, z=658)

    # Interior marigold shelf, portrait frame, and glowing candle pair
    shelf = s3d.at(s3d.material(s3d.box("marigold_shelf", 372, 160, 24), *WALNUT), y=32, z=180)
    portrait = s3d.at(s3d.material(s3d.box("ofrenda_portrait_frame", 180, 20, 240), *FRAME), y=100, z=280)
    with s3d.facets(8):
        for sx in (-120, 120):
            pass
        mari_l = s3d.at(s3d.material(s3d.sphere("marigold_l", 64), *MARIGOLD), x=-130, y=-10, z=204)
        mari_r = s3d.at(s3d.material(s3d.sphere("marigold_r", 64), *MARIGOLD), x=130, y=-10, z=204)
        cand_l = s3d.at(s3d.material(s3d.cylinder("candle_l", 34, 110), *CANDLE), x=-130, y=-110, z=48)
        cand_r = s3d.at(s3d.material(s3d.cylinder("candle_r", 34, 110), *CANDLE), x=130, y=-110, z=48)
        flm_l = s3d.at(s3d.material(s3d.cone("flame_l", 20, 32), *FLAME), x=-130, y=-110, z=158)
        flm_r = s3d.at(s3d.material(s3d.cone("flame_r", 20, 32), *FLAME), x=130, y=-110, z=158)

    # Hinged folding door wing + brass latch
    door_panel = s3d.at(s3d.material(s3d.box("shrine_door_panel", 372, 22, 580), *WALNUT), y=-108, z=58)
    door_latch = s3d.at(s3d.material(s3d.box("shrine_brass_latch", 36, 16, 64), *BRASS), x=-156, y=-124, z=320)
    door_grp = s3d.group("shrine_door_group", door_panel, door_latch)
    s3d.joint("shrine_door_hinge", door_grp, on=s3d.bbox(side_r, "-X-Y"), kind="revolute", axis="Z", range=(0, 120))

    return s3d.assembly(
        "wf_ddlm_ofrenda_photo_shrine",
        base, back, side_l, side_r, roof,
        shelf, portrait, mari_l, mari_r, cand_l, cand_r, flm_l, flm_r, door_grp,
    )
