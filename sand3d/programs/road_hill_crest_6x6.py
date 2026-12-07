"""road_hill_crest_6x6 — 6000 x 6000 x 1600 Upper Hill Crest Transition Road.

Smooth 12-segment parabolic/cubic vertical curve transitioning from the 1500 mm sloped hill
grade at y = -3000 (z in [0, 100]) to a horizontal flat road tangent at the top crest y = +3000
(z in [1500, 1600]), with a solid retaining base apron underneath (z = 0) and four sloped yellow
center lane dashes (no_collider) so it mates flush with an elevated flat road or
derby_start_ramp_3x6 at z = 1500.
"""
import sand3d as s3d

W, L, H = 6000, 6000, 1600
RISE = 1500
SLAB = 100
SKIRT_W = 240
SEGS = 12
PAINT = 4
DASH_W = 150
DASH_Y = (-2450, -1150, 150, 1450)
DASH_LEN = 800

ASPHALT = ("concrete", "#2b2e33", 0.9)
SKIRT = ("concrete", "#7d8085", 0.85)
LANE = ("plastic", "#f2c428", 0.55)

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": [f"lane_dash_{i + 1}" for i in range(4)],
}


def _z_bot(y):
    # Parabolic crest transition: z(-3000)=0, z(3000)=1500, dz/dy(-3000)=0.5, dz/dy(3000)=0.0
    t = (y + 3000.0) / L
    return round(RISE * (2.0 * t - t * t), 3)


def _crest_slab_profile():
    ys = [-3000 + i * (L // SEGS) for i in range(SEGS + 1)]
    bot = [(y, _z_bot(y)) for y in ys]
    top = [(y, _z_bot(y) + SLAB) for y in reversed(ys)]
    return bot + top


def _crest_apron_profile():
    ys = [-3000 + i * (L // SEGS) for i in range(SEGS + 1)]
    top = [(y, _z_bot(y) + SLAB) for y in reversed(ys)]
    return [(-3000, 0), (3000, 0)] + top


def build():
    # 12-segment curved asphalt crest deck (z in [0, 100] at y=-3000 -> horizontal tangent z in [1500, 1600] at y=+3000)
    deck_prof = s3d.poly(_crest_slab_profile())
    deck = s3d.at(s3d.extrude("asphalt_crest_deck", deck_prof, W - 2 * SKIRT_W),
                  rx=90, rz=90, x=-(W - 2 * SKIRT_W) / 2)
    s3d.material(deck, *ASPHALT)

    # Solid retaining base apron under the crest and side edge retaining walls down to z = 0
    apron_prof = s3d.poly(_crest_apron_profile())
    skirt_l = s3d.at(s3d.extrude("crest_skirt_l", apron_prof, SKIRT_W),
                     rx=90, rz=90, x=-W / 2)
    skirt_r = s3d.at(s3d.extrude("crest_skirt_r", apron_prof, SKIRT_W),
                     rx=90, rz=90, x=W / 2 - SKIRT_W)
    apron_core = s3d.at(s3d.box("crest_base_apron", W - 2 * SKIRT_W, 4200, 900),
                        x=0, y=900, z=0)
    skirts = s3d.join(skirt_l, skirt_r, apron_core)
    s3d.material(skirts, *SKIRT)

    # Four yellow dashed center lane lines following the crest curve (no_collider)
    dashes = []
    for i, y0 in enumerate(DASH_Y):
        ym = y0 + DASH_LEN // 2
        y1 = y0 + DASH_LEN
        z0 = _z_bot(y0) + SLAB
        zm = _z_bot(ym) + SLAB
        z1 = _z_bot(y1) + SLAB
        d_prof = s3d.poly([
            (y0, z0 - 4), (ym, zm - 4), (y1, z1 - 4),
            (y1, z1 + PAINT), (ym, zm + PAINT), (y0, z0 + PAINT),
        ])
        dash = s3d.at(s3d.extrude(f"lane_dash_{i + 1}", d_prof, DASH_W),
                      rx=90, rz=90, x=-DASH_W / 2)
        s3d.material(dash, *LANE)
        dashes.append(dash)

    return s3d.group("road_hill_crest_6x6", deck, skirts, *dashes)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_HillCrest_6x6.glb")
