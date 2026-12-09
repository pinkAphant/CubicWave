"""interior_racing_bucket_seat — 560x620x880 mm bolstered racing bucket seat seated at z=0.

`plastic` (#242628) fiberglass shell padded in `velvet` (#c82824) and (#222428) bolsters with
harness pass-through slots on `steel` (#383c42) sliders (`s3d.facets(12)`).
"""
import sand3d as s3d

W, D, H = 560, 620, 880
SHELL = ("plastic", "#242628")
VELVET = ("velvet", "#c82824")
BOLSTER = ("velvet", "#222428")
STEEL = ("steel", "#383c42")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "seat_body",
    "mass_kg": {"seat_body": 18.0},
    "root_extras": {"propRole": "racing_bucket_seat", "socketType": "seat", "contactDots": []},
}


def build():
    parts = []
    # steel slider rails at z=0..24
    for sx in (-200, 200):
        parts.append(s3d.at(s3d.material(s3d.box(f"slider_rail_{sx}", 40, 520, 24), *STEEL), x=sx, z=0))
    # seat pan shell z=24..120
    parts.append(s3d.at(s3d.material(s3d.box("seat_pan", 520, 560, 96), *SHELL), z=24))
    # velvet seat cushion z=120..170
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 440, 480, 50), *VELVET), z=120))
    # reclined backrest shell z=120..880 (top at H)
    parts.append(s3d.at(s3d.material(s3d.box("backrest_shell", 520, 90, 760), *SHELL), y=235, z=120, rx=-8))
    # velvet backrest pad
    parts.append(s3d.at(s3d.material(s3d.box("backrest_pad", 420, 40, 620), *VELVET), y=180, z=180, rx=-8))
    # side bolsters z=120..420
    for sx in (-240, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_bolster_{sx}", 80, 520, 300), *BOLSTER), x=sx, z=120))
    # headrest wings z=620..880
    for sx in (-200, 200):
        parts.append(s3d.at(s3d.material(s3d.box(f"headrest_wing_{sx}", 120, 120, 260), *BOLSTER), x=sx, y=200, z=620))
    # harness pass-through slot cutters (through the backrest shell)
    for sx in (-120, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"harness_slot_{sx}", 60, 140, 120), *BOLSTER), x=sx, y=235, z=560))
    return s3d.assembly("interior_racing_bucket_seat", *parts)
