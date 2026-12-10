"""Shenmue PS2-style lantern_alley sliding door entry seated at z=0: lacquered mahogany (#5c241c) and warm amber glass (#e8a838) real wooden sliding entry door frame with glass panes, threshold step, and hanging noren awning. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MAHOGANY = ("walnut", "#5C241C")
AMBER_GLASS = ("glass", "#E8A838")
NOREN = ("fabric", "#2A3B5C")
STONE = ("concrete", "#7A7468")

W, D, H = 1600, 450, 2150


def build():
    parts = []
    # stone threshold step at z=0..60
    parts.append(s3d.material(s3d.at(s3d.box("threshold_step", W, D, 60), z=0), *STONE))
    # left & right door jambs (z=60..2150)
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"door_jamb_{sx}", 120, 220, 2090), x=sx * 740, z=60), *MAHOGANY))
    # top lintel beam
    parts.append(s3d.material(s3d.at(s3d.box("lintel_beam", W, 240, 140), z=2010), *MAHOGANY))
    # sliding door panels with amber glass panes
    for sx in (-1, 1):
        px = sx * 340
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_stile_l_{sx}", 60, 50, 1950), x=px - 310, z=60), *MAHOGANY))
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_stile_r_{sx}", 60, 50, 1950), x=px + 310, z=60), *MAHOGANY))
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_rail_b_{sx}", 680, 50, 120), x=px, z=60), *MAHOGANY))
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_rail_t_{sx}", 680, 50, 100), x=px, z=1910), *MAHOGANY))
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_glass_{sx}", 560, 20, 1690), x=px, z=180), *AMBER_GLASS))
    # hanging noren awning curtain across top
    parts.append(s3d.material(s3d.at(s3d.box("noren_awning", 1360, 30, 320), y=-130, z=1690), *NOREN))
    return s3d.assembly("shenmue_alley_sliding_door_entry", *parts)
