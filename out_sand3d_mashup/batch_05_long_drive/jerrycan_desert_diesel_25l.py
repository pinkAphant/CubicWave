"""Squat wide 25L yellow desert diesel canister with strapped metal funnel (380x230x380 mm)."""
import sand3d as s3d

DIESEL_YEL = ("painted_metal", "#C99A2E")
GALV = ("brushed_steel", "#9AA0A6")
BLACK = ("rubber", "#222426")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("diesel_body", 380, 230, 315), *DIESEL_YEL), 16)
    parts.append(body)
    # Twin parallel top carry handles
    for hy in (-65, 65):
        parts.append(s3d.at(s3d.material(s3d.box(f"h_l_{hy}", 18, 24, 52), *DIESEL_YEL), x=-115, y=hy, z=315))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_r_{hy}", 18, 24, 52), *DIESEL_YEL), x=45, y=hy, z=315))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_top_{hy}", 178, 24, 18), *DIESEL_YEL), x=-35, y=hy, z=362))
    # Filler cap & vent plug
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filler_cap", 62, 34), *BLACK), x=132, z=312))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_plug", 24, 24), *BLACK), x=-155, z=312))
        # Strapped galvanized pouring funnel on side
        parts.append(s3d.at(s3d.material(s3d.cone("funnel_cone", 105, 85, d2=26), *GALV), x=0, y=-158, z=185, rx=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("funnel_stem", 24, 95), *GALV), x=0, y=-158, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("funnel_strap", 120, 14, 22), *BLACK), y=-118, z=145))
    asm = s3d.assembly("jerrycan_desert_diesel_25l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
