"""Shenmue PS2-style lantern_alley double casement window seated at z=0: lacquered mahogany (#5c241c) and warm amber glass (#e8a838) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MAHOGANY = ("walnut", "#5C241C")
AMBER_GLASS = ("glass", "#E8A838")
STONE = ("concrete", "#8A8580")
BRASS = ("brass", "#D4A446")

W, D, H = 1250, 300, 1300


def build():
    parts = []
    # Stone sill at z=0..80
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", W, D, 80), *STONE), z=0))
    # Left & right mahogany side shutters (z=80..1300)
    for sx in (-525, 525):
        parts.append(s3d.at(s3d.material(s3d.box(f"shutter_{sx}", 200, 240, 1220), *MAHOGANY), x=sx, z=80))
    # Top & bottom mahogany frame rails
    parts.append(s3d.at(s3d.material(s3d.box("frame_bottom", 850, 240, 100), *MAHOGANY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 850, 240, 100), *MAHOGANY), z=1200))
    # Twin casement amber glass panes + center mullion
    for px in (-210, 210):
        parts.append(s3d.at(s3d.material(s3d.box(f"amber_pane_{px}", 380, 24, 1020), *AMBER_GLASS), x=px, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("center_mullion", 60, 240, 1020), *MAHOGANY), z=180))
    # Brass latch handle
    parts.append(s3d.at(s3d.material(s3d.box("brass_latch", 40, 40, 80), *BRASS), x=0, y=-130, z=650))
    return s3d.assembly("shenmue_alley_double_casement_window", *parts)
