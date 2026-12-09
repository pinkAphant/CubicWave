"""Four-cornered street plaza bunting canopy with crisscross pennant lines."""
import sand3d as s3d

TEAL = ("painted_metal", "#229C8B")
PINK = ("fabric", "#E0287A")
YELLOW = ("fabric", "#F5C518")
CYAN = ("fabric", "#00B4D8")

WIDTH = 2600
DEPTH = 2600
HEIGHT = 2450


def build():
    parts = []
    corners = [
        (-1260, -1260),
        (1260, -1260),
        (-1260, 1260),
        (1260, 1260),
    ]
    for idx, (cx, cy) in enumerate(corners):
        with s3d.facets(8):
            base = s3d.at(
                s3d.material(s3d.cylinder(f"canopy_pole_base_{idx + 1}", 120, 40), *TEAL),
                x=cx,
                y=cy,
                z=0,
            )
            pole = s3d.at(
                s3d.material(s3d.cylinder(f"canopy_pole_{idx + 1}", 48, HEIGHT - 40), *TEAL),
                x=cx,
                y=cy,
                z=40,
            )
            parts.extend([base, pole])

    # Crisscross bunting lines across the top (z = 2380..2450)
    for line_idx, (x0, y0, x1, y1) in enumerate([
        (-1260, -1260, 1260, 1260),
        (-1260, 1260, 1260, -1260),
    ]):
        for p_idx in range(5):
            t = 0.18 + p_idx * 0.16
            px = int(x0 + (x1 - x0) * t)
            py = int(y0 + (y1 - y0) * t)
            color = [PINK, YELLOW, CYAN][(p_idx + line_idx) % 3]
            flag = s3d.at(
                s3d.material(s3d.box(f"bunting_pennant_{line_idx}_{p_idx}", 140, 24, 120), *color),
                x=px,
                y=py,
                z=2330,
            )
            parts.append(flag)

    return s3d.assembly("wf_carnival_bunting_canopy_poles", *parts)
