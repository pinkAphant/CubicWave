"""Galvanized steel disc golf chain basket target with putter disc."""
import sand3d as s3d

STEEL = ("steel", "#C8D0D8")
YELLOW = ("painted_metal", "#FFCA3A")
DISC_RED = ("plastic", "#FF595E")


def build():
    parts = []
    with s3d.facets(8):
        # 5-leg base and center pole
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"base_leg_{i}", 24, 340), *STEEL), x=0, y=0, z=0, ry=72, rz=i * 72))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_pole", 48, 1280), *STEEL), z=0))

        # Lower basket tray (hollowed cylinder)
        tray_outer = s3d.at(s3d.cylinder("basket_tray", 660, 220), z=760)
        tray_cut = s3d.at(s3d.cylinder("basket_cut", 620, 200), z=780)
        parts.append(s3d.material(s3d.cut(tray_outer, tray_cut), *STEEL))

        # Yellow top band
        parts.append(s3d.at(s3d.material(s3d.tube("top_band", 660, 620, 120), *YELLOW), z=1160))

        # Hanging chain rings (4 vertical bars connecting tray to top band)
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chain_bar_{i}", 16, 400), *STEEL), x=220, y=0, z=760, rz=i * 90))

        # Putter disc resting on the ground
        parts.append(s3d.at(s3d.material(s3d.cylinder("putter_disc", 210, 24), *DISC_RED), x=380, y=0, z=0))

    return s3d.assembly("hobby_disc_golf_basket_target", *parts)
