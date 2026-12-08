"""Retro oak mechanical bar horse-race derby cabinet seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
RED = ("painted_metal", "#C43228")
BLUE = ("painted_metal", "#2E68A8")
GREEN = ("painted_metal", "#2E8C4E")
YELLOW = ("painted_metal", "#E0B832")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four oak legs at z=0..740
    with s3d.facets(6):
        for lx in (-540, 540):
            for ly in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 64, 740), *OAK), x=lx, y=ly, z=0))

    # Oak cabinet body (1200 x 640 x 220 at z=740..960)
    cab = s3d.at(s3d.material(s3d.box("cabinet_body", 1200, 640, 220), *OAK), z=740)
    parts.append(cab)

    # Slotted track deck (z=960..980)
    deck = s3d.at(s3d.material(s3d.box("track_deck", 1160, 600, 20), *OAK), z=960)
    parts.append(deck)

    # 4 painted_metal horse tokens (z=980..1120)
    horses = [
        (RED, -360, -140),
        (BLUE, -120, -140),
        (GREEN, 120, -140),
        (YELLOW, 360, -140),
    ]
    with s3d.facets(6):
        for i, (mat, hx, hy) in enumerate(horses):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"horse_base_{i}", 72, 24), *BRASS), x=hx, y=hy, z=980))
            parts.append(s3d.at(s3d.material(s3d.cone(f"horse_token_{i}", 56, 116, d2=24), *mat), x=hx, y=hy, z=1004))

    return s3d.assembly("game_horse_derby_mech", *parts)
