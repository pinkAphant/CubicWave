"""Vice City C12 penthouse_chrome porthole window seated at z=0: gloss black (#1a1c20) and mirror chrome (#dce2e8)

Art Deco circular porthole window frame with radiating mullions and sill. Uses
`s3d.facets(8)` for curved solids and keeps all parts grounded cleanly at z=0.
"""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
GLASS = ("glass", "#9FD4E8")

W, D, H = 1100, 300, 1100
RING_D = 900


def build():
    parts = []
    # Full-thickness wall panel with circular porthole cutout
    panel = s3d.at(s3d.box("wall_panel", W, 120, H), y=90, z=0)
    with s3d.facets(8):
        cutter = s3d.at(s3d.cylinder("porthole_cutter", RING_D, 200), y=90, z=H // 2, rx=90)
    panel = s3d.cut(panel, cutter)
    parts.append(s3d.material(panel, *BLACK))

    # Mirror chrome porthole ring (axis along Y)
    with s3d.facets(8):
        ring = s3d.at(s3d.tube("porthole_ring", RING_D, RING_D - 120, 120), y=90, z=H // 2, rx=90)
    parts.append(s3d.material(ring, *CHROME))

    # Glass pane seated against the ring inner wall
    with s3d.facets(8):
        pane = s3d.at(s3d.cylinder("glass_pane", RING_D - 120, 20), y=90, z=H // 2, rx=90)
    parts.append(s3d.material(pane, *GLASS))

    # Radiating chrome mullions across the pane
    for i, deg in enumerate((0, 45, 90, 135)):
        bar = s3d.at(s3d.box(f"mullion_{i}", 24, 24, RING_D - 120), y=60, z=H // 2)
        bar = s3d.at(bar, ry=deg)
        parts.append(s3d.material(bar, *CHROME))

    # Chrome sill shelf projecting forward at the base
    sill = s3d.at(s3d.box("chrome_sill", RING_D + 80, 180, 40), y=-60, z=0)
    parts.append(s3d.material(sill, *CHROME))

    return s3d.assembly("vice_chrome_porthole_window", *parts)
