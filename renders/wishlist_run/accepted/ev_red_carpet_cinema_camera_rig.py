"""Stylized low-poly red-carpet cinema camera rig on a geared tripod (880x920x1680 mm)."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
BODY = ("painted_metal", "#1C1E22")
REEL = ("brushed_steel", "#9AA2AC")
CLAP = ("painted_metal", "#E8E4D8")
LENS = ("glass", "#2A4868")


def build():
    parts = []
    # Heavy geared tripod seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -220), (260, -220), (0, 280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 1020), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 120, 140), *STEEL), z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pan_head", 90, 120), *STEEL), z=1100))
        # Dual film reels
        for i, rx in enumerate((-180, 180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"film_reel_{i}", 260, 44), *REEL), x=rx, y=120, z=1420, rx=90))
    # Cinema camera body + matte box + lens
    parts.append(s3d.at(s3d.material(s3d.box("camera_body", 320, 420, 260), *BODY), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("matte_box", 340, 160, 240), *BODY), y=-280, z=1230))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_barrel", 110, 140), *LENS), y=-420, z=1350, rx=90))
    # Clapboard resting on the tripod head
    parts.append(s3d.at(s3d.material(s3d.box("clapboard", 260, 24, 180), *CLAP), x=220, y=-60, z=1180, ry=12))
    return s3d.assembly("ev_red_carpet_cinema_camera_rig", *parts)
