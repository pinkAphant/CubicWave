"""Electric teal and chrome Art Deco hotel entrance marquee."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
NEON = ("light", "#FFE45E")
DARK = ("painted_metal", "#18262B")


def build():
    parts = []
    # Twin Art Deco stepped support pillars seated at z=0
    for side, sx in [("left", -1020), ("right", 1020)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"marquee_pillar_{side}", 160, 160, 2100), *CHROME), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"marquee_pillar_cap_{side}", 220, 220, 80), *TEAL), x=sx, z=2100))

    # Main marquee canopy box (2400 x 950 x 220 at z=2180..2400)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 2400, 950, 220), *TEAL), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_neon_trim", 2320, 970, 44), *NEON), z=2268))

    # Stepped Art Deco crown fins on top
    for i, (fw, fd, fh) in enumerate([(2000, 760, 60), (1400, 520, 60), (800, 300, 60)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"marquee_crown_fin_{i}", fw, fd, fh), *CHROME), z=2400 + i * 60))

    return s3d.assembly("vice_teal_hotel_marquee", *parts)
