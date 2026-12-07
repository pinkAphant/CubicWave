"""road_hill_slope_6x6 — 6000 x 6000 x 1600 Constant-Grade C12 Hill Road.

Climbs an exact C12 half-storey (1500 mm rise over 6000 mm Y run, 25% grade = arctan(1/4) ~ 14.036 deg).
The 100 mm asphalt road slab rises linearly from z in [0, 100] at y = -3000 to z in [1500, 1600]
at y = +3000 across width X = 6000 mm (asphalt #2b2e33), flanked by concrete edge retaining skirts
descending to z = 0 and four sloped yellow dashed center lane lines (no_collider) so tiled
R_HillSlope_6x6 segments climb 1.5 m, 3.0 m, 4.5 m, 6.0 m with zero seam step.
"""
import sand3d as s3d

W, L, H = 6000, 6000, 1600
RISE = 1500
SLAB = 100
SKIRT_W = 240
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


def _z_surf(y):
    return SLAB + (y + 3000.0) * (RISE / L)


def build():
    # Sloped 100 mm asphalt road slab rising from z in [0, 100] at y=-3000 to z in [1500, 1600] at y=+3000
    deck_prof = s3d.poly([(-3000, 0), (3000, RISE), (3000, RISE + SLAB), (-3000, SLAB)])
    deck = s3d.at(s3d.extrude("asphalt_deck", deck_prof, W - 2 * SKIRT_W),
                  rx=90, rz=90, x=-(W - 2 * SKIRT_W) / 2)
    s3d.material(deck, *ASPHALT)

    # Concrete edge retaining skirts at X in [-3000, -2760] and [+2760, +3000] descending to z = 0
    skirt_prof = s3d.poly([(-3000, 0), (3000, 0), (3000, RISE + SLAB), (-3000, SLAB)])
    skirt_l = s3d.at(s3d.extrude("retaining_skirt_l", skirt_prof, SKIRT_W),
                     rx=90, rz=90, x=-W / 2)
    skirt_r = s3d.at(s3d.extrude("retaining_skirt_r", skirt_prof, SKIRT_W),
                     rx=90, rz=90, x=W / 2 - SKIRT_W)
    skirts = s3d.join(skirt_l, skirt_r)
    s3d.material(skirts, *SKIRT)

    # Four sloped yellow dashed center lane lines (no_collider)
    dashes = []
    for i, y0 in enumerate(DASH_Y):
        y1 = y0 + DASH_LEN
        z0 = _z_surf(y0)
        z1 = _z_surf(y1)
        d_prof = s3d.poly([(y0, z0 - 2), (y1, z1 - 2), (y1, z1 + PAINT), (y0, z0 + PAINT)])
        dash = s3d.at(s3d.extrude(f"lane_dash_{i + 1}", d_prof, DASH_W),
                      rx=90, rz=90, x=-DASH_W / 2)
        s3d.material(dash, *LANE)
        dashes.append(dash)

    return s3d.group("road_hill_slope_6x6", deck, skirts, *dashes)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_HillSlope_6x6.glb")
