"""Four-panel hinged steel DJ booth scrim facade with backlit magenta panels."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
NEON = ("light", "#FF44CC")


def build():
    parts = []
    # Four hinged 1200x40x1180 mm steel panels (30 mm gaps), staggered in Y
    for i in range(4):
        px = -450 + i * 300
        py = -20 if i % 2 == 0 else 20
        frame = s3d.at(s3d.material(s3d.box(f"panel_frame_{i}", 300, 40, 1180), *STEEL), x=px, y=py, z=0)
        parts.append(frame)
        # Backlit translucent magenta panel recessed on the front face
        glow = s3d.at(s3d.material(s3d.box(f"panel_glow_{i}", 220, 12, 940), *NEON), x=px, y=py - 20, z=120)
        parts.append(glow)

    return s3d.assembly("fx_dj_booth_facade", *parts)
