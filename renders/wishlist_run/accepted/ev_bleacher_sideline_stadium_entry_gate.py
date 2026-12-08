"""Full-height steel revolving bar stadium turnstile cage with ticket-scanner post."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
DARK = ("painted_metal", "#23282D")
TICKET = ("painted_metal", "#E63946")
SCREEN = ("light", "#4CC9F0")

W, D, H = 1450, 1150, 2250


def build():
    parts = []
    # Base floor plate at z=0
    parts.append(s3d.at(s3d.material(s3d.box("turnstile_base_plate", W, D, 40), *DARK), z=0))

    # Left & right side steel cage posts (z=40..2250)
    for side, sx in [("left", -675), ("right", 675)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_post_{side}", 100, 100, H - 40), *STEEL), x=sx, z=40))

    # Overhead top crossbar beam
    parts.append(s3d.at(s3d.material(s3d.box("turnstile_top_beam", W, 120, 100), *STEEL), z=H - 100))

    # Central ticket-scanner pedestal post (z=40..1180)
    parts.append(s3d.at(s3d.material(s3d.box("ticket_scanner_post", 260, 260, 1140), *DARK), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("ticket_scanner_head", 220, 220, 160), *TICKET), z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("ticket_scanner_screen", 140, 20, 100), *SCREEN), y=-134, z=1210))

    # Revolving horizontal steel bar tripod (3 bars at 120 deg)
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("turnstile_bar_hub", 120, 140), *STEEL), z=960)
        parts.append(hub)
        for i in range(3):
            bar = s3d.at(s3d.material(s3d.cylinder(f"turnstile_bar_{i}", 36, 520), *STEEL), z=1020, rz=i * 120)
            parts.append(bar)

    return s3d.assembly("ev_bleacher_sideline_stadium_entry_gate", *parts)
