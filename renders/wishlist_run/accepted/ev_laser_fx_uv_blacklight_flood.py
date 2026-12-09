"""Wide-angle UV blacklight flood fixture on folding tripod."""
import sand3d as s3d

BODY = ("painted_metal", "#1E1828")
TRIM = ("painted_metal", "#3A2E4C")
STEEL = ("steel", "#2A2E34")
RUBBER = ("rubber", "#1B1E22")
UV_LIGHT = ("light", "#8830FF")


def build():
    parts = []
    with s3d.facets(12):
        for i, ang in enumerate((0, 120, 240)):
            leg = s3d.at(s3d.cylinder("folding_tripod_leg_%d" % i, 24, 620), x=0, y=0, z=12, rx=24, rz=ang)
            foot = s3d.at(s3d.cylinder("rubber_foot_%d" % i, 44, 24), x=0, y=0, z=0)
            parts.extend([s3d.material(leg, *STEEL), s3d.material(foot, *RUBBER)])
        hub = s3d.at(s3d.cylinder("tripod_hub", 110, 80), z=520)
        mast = s3d.at(s3d.cylinder("center_mast", 48, 620), z=580)
        parts.extend([s3d.material(hub, *STEEL), s3d.material(mast, *STEEL)])

    # Wide-angle UV wash fixture head
    head_shell = s3d.at(s3d.box("uv_wash_housing", 680, 120, 360), y=20, z=1190)
    head_trim = s3d.at(s3d.box("uv_head_trim", 696, 136, 32), y=20, z=1518)
    parts.extend([s3d.material(head_shell, *BODY), s3d.material(head_trim, *TRIM)])

    # Deep violet UV emitter panel + protective front glass
    emitter = s3d.at(s3d.box("uv_emitter_panel", 620, 24, 300), y=-48, z=1220)
    glass = s3d.at(s3d.box("uv_front_glass", 640, 12, 320), y=-62, z=1210)
    parts.extend([s3d.material(emitter, *UV_LIGHT), s3d.material(glass, *TRIM)])

    return s3d.assembly("ev_laser_fx_uv_blacklight_flood", *parts)
