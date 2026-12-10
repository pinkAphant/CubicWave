"""Shenmue PS2-style harbor_tin double casement window seated at z=0: corrugated galvanized tin (#8c969e) and painted teal wood (#3b7a75) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TIN = ("brushed_steel", "#8C969E")
TEAL = ("painted_metal", "#3B7A75")
STONE = ("concrete", "#7A8088")
GLASS = ("glass", "#86B8CF")
BRASS = ("brass", "#C9A24B")


def build():
    parts = []
    # Stone sill base at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", 1250, 300, 80), *STONE), z=0))
    # Left & right tin side panels
    parts.append(s3d.at(s3d.material(s3d.box("tin_panel_l", 180, 120, 1220), *TIN), x=-535, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("tin_panel_r", 180, 120, 1220), *TIN), x=535, z=80))
    # Top lintel
    parts.append(s3d.at(s3d.material(s3d.box("tin_lintel", 1250, 140, 120), *TIN), z=1180))
    # Center mullion + transom
    parts.append(s3d.at(s3d.material(s3d.box("mullion", 60, 60, 1100), *TEAL), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("transom", 890, 60, 60), *TEAL), z=630))
    # Glass panes
    parts.append(s3d.at(s3d.material(s3d.box("glass_l", 400, 16, 520), *GLASS), x=-235, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("glass_r", 400, 16, 520), *GLASS), x=235, z=80))
    # Brass latch
    parts.append(s3d.at(s3d.material(s3d.box("latch", 40, 40, 60), *BRASS), x=40, y=-40, z=560))
    return s3d.assembly("shenmue_harbor_double_casement_window", *parts)
