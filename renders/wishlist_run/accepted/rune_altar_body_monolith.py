"""Body Rune Altar: 1280x1180x1420 mm sarcophagus-style altar block on two stone lion-paw blocks."""
import sand3d as s3d

ROCK = ("rock", "#706D68")
ROCK_DARK = ("rock", "#585550")
SIGIL = ("light", "#48A8FF")
BRONZE = ("copper", "#B87333")


def build():
    parts = []
    # Two stone lion-paw blocks at z=0..180
    for side, sx in (("left", -420), ("right", 420)):
        paw = s3d.at(s3d.material(s3d.box(f"lion_paw_{side}", 260, 320, 180), *ROCK_DARK), x=sx, y=-320, z=0)
        parts.append(paw)

    # Heavy beveled sarcophagus-style altar block (z=180..1180)
    body = s3d.at(s3d.material(s3d.box("altar_sarcophagus_body", 1280, 1180, 1000), *ROCK), z=180)
    body = s3d.chamfer(body, 40)
    parts.append(body)

    # Recessed light torso sigil plate on front (-Y)
    sigil_frame = s3d.at(s3d.material(s3d.box("sigil_recess_frame", 420, 24, 420), *ROCK_DARK), x=0, y=-592, z=480)
    sigil_glow = s3d.at(s3d.material(s3d.box("sigil_torso_glow", 260, 16, 260), *SIGIL), x=0, y=-602, z=560)
    parts.extend([sigil_frame, sigil_glow])

    # Bronze corner rings (s3d.facets(8))
    with s3d.facets(8):
        for corner, (cx, cy) in enumerate(((-560, -510), (560, -510), (-560, 510), (560, 510))):
            ring = s3d.at(s3d.material(s3d.torus(f"bronze_corner_ring_{corner}", 140, 24), *BRONZE), x=cx, y=cy, z=1180)
            parts.append(ring)

    # Crown slab on top (z=1180..1420)
    crown = s3d.at(s3d.material(s3d.box("altar_crown_slab", 1120, 1020, 240), *ROCK), z=1180)
    crown = s3d.chamfer(crown, 30)
    parts.append(crown)

    return s3d.assembly("rune_altar_body_monolith", *parts)
