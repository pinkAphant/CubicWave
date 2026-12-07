"""Dreamcast tower civic pilaster wall: fluted limestone piers and glazed bronze bay.

3000 x 280 x 3000 wall module (Y in [-180, +100], Y_max = +100 interior flush).
Central limestone wall with cut window bay, recessed bronze spandrel, tall glazed
window, top limestone cornice, and twin corner pilasters inlaid with bronze flutes.
"""
import sand3d as s3d

W, H = 3000, 3000
PIL_W, PIL_D = 360, 280
CORNICE_H = 240
LIME_MAT = ("concrete", "#ebe6da")
CORNICE_MAT = ("concrete", "#dcd5c5")
BRONZE_MAT = ("brass", "#8a6c40")
GLASS_MAT = ("glass", "#78c5f0")

PIECE_META = {"no_collider": ["flute_trim"]}


def _pilaster(name, cx):
    pil = s3d.material(
        s3d.at(s3d.box(name, PIL_W, PIL_D, H), x=cx, y=-40, z=0),
        *LIME_MAT,
    )
    flutes = [
        s3d.at(s3d.box("flute_cut", 32, 20, 2760), x=cx + dx, y=-172, z=120)
        for dx in (-90, 0, 90)
    ]
    return s3d.cut(pil, *flutes)


def build():
    mid_w = W - 2 * PIL_W
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", mid_w, 200, H - CORNICE_H), y=0, z=0),
        *LIME_MAT,
    )
    core_wall = s3d.cut(
        core_wall,
        s3d.at(s3d.box("win_cut", 1400, 220, 1800), y=0, z=650),
    )

    spandrel_bronze = s3d.material(
        s3d.at(s3d.box("spandrel_bronze", 1400, 140, 450), y=30, z=650),
        *BRONZE_MAT,
    )
    win_glass = s3d.material(
        s3d.at(s3d.box("win_glass", 1400, 20, 1350), y=20, z=1100),
        *GLASS_MAT, opacity=0.55,
    )

    pil_cx = W / 2 - PIL_W / 2
    pilaster_l = _pilaster("pilaster_l", -pil_cx)
    pilaster_r = _pilaster("pilaster_r", +pil_cx)

    strips = []
    for side_idx, pcx in enumerate((-pil_cx, +pil_cx)):
        for j, dx in enumerate((-90, 0, 90)):
            name = "flute_trim" if (side_idx == 0 and j == 0) else f"trim_{side_idx}_{j}"
            strip = s3d.material(
                s3d.at(s3d.box(name, 24, 18, 2756), x=pcx + dx, y=-169, z=122),
                *BRONZE_MAT,
            )
            strips.append(strip)
    flute_trim = s3d.join(strips[0], *strips[1:])

    cornice = s3d.material(
        s3d.at(s3d.box("cornice", mid_w, 240, CORNICE_H), y=-20, z=H - CORNICE_H),
        *CORNICE_MAT,
    )

    return s3d.assembly("wall_tower_pilaster", core_wall, spandrel_bronze, win_glass,
                        pilaster_l, pilaster_r, flute_trim, cornice)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_tower_pilaster_3x3.glb")
