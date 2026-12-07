"""Half-length 1500mm portable concrete Jersey roadblock barrier at z=0 (1500x610x820mm), smashable heavy dynamic prop (PIECE_META dynamic_root=True, dynamic mass 420 kg).

Stepped-slope Jersey concrete profile extruded 1500mm with base forklift slots, steel end-link loop pins, and weathered yellow painted_metal hazard end chevrons. Materials: concrete, steel, painted_metal.
"""
import sand3d as s3d

W, D, H = 1500, 610, 820
BODY_L = 1460
CONCRETE = ("concrete", "#8f8b80")
STEEL = ("steel", "#7a8088")
YELLOW = ("painted_metal", "#f2b71c")
BLACK = ("painted_metal", "#26282c")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "jersey_body",
    "mass_kg": {"jersey_body": 420.0},
    "colliderMode": "box",
    "root_extras": {"propRole": "barrier_jersey_concrete_1500", "contactDots": []},
}

# Symmetric Jersey section as (u, v) = (-z, y); ry=90 maps (u, v, w) -> (w, v, -u).
SECTION = [
    (0, -305), (0, 305), (-75, 305), (-330, 110),
    (-H, 75), (-H, -75), (-330, -110), (-75, -305),
]


def build():
    body = s3d.at(s3d.extrude("jersey_body", s3d.poly(SECTION), BODY_L), ry=90, x=-BODY_L / 2)
    # Base forklift slots through the 75mm toe.
    for tag, xp in (("l", -400), ("r", 400)):
        body = s3d.cut(body, s3d.at(s3d.box(f"fork_slot_{tag}", 240, D + 40, 100), x=xp, z=45))
    body = s3d.material(body, *CONCRETE)

    # Steel end-link loop pins socketed through the end faces of the crown.
    pins = []
    for tag, xp in (("l", -BODY_L / 2 - 2.5), ("r", BODY_L / 2 + 2.5)):
        pin = s3d.at(s3d.box(f"end_link_pin_{tag}", 25, 60, 118), x=xp, z=700)
        pins.append(s3d.material(pin, *STEEL))

    # Bolted hazard end plates with black chevron stripes, stepped proud of each end face.
    ends = []
    for tag, sx in (("l", -1), ("r", 1)):
        plate = s3d.at(s3d.box(f"hazard_plate_{tag}", 12, 400, 500), x=sx * (BODY_L / 2 + 6), z=140)
        ends.append(s3d.material(plate, *YELLOW))
        for i, zp in enumerate((240, 400, 560)):
            stripe = s3d.at(s3d.box(f"chevron_stripe_{tag}_{i}", 8, 300, 70), x=sx * (BODY_L / 2 + 16), z=zp)
            ends.append(s3d.material(stripe, *BLACK))

    return s3d.assembly("barrier_jersey_concrete_1500", body, *pins, *ends)
