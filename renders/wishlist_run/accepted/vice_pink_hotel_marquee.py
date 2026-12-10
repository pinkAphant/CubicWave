"""Vice City C12 ocean_pink hotel marquee seated at z=0: pastel flamingo pink (#f294b0) and crisp white stucco (#f4f4f6) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PINK = ("painted_metal", "#F294B0")
WHITE = ("painted_metal", "#F4F4F6")
NEON = ("light", "#FFE45E")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # Twin Art Deco stucco side pylons
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_{sx}", 110, 220, 2200), *WHITE), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_{sx}", 140, 260, 120), *PINK), x=sx, z=2200))
    # Sweeping marquee canopy (2400 mm deep)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 2400, 180), *PINK), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_trim", 950, 2400, 40), *WHITE), z=2140))
    # Glowing neon marquee sign strip
    parts.append(s3d.at(s3d.material(s3d.box("neon_sign", 950, 2400, 60), *NEON), z=2180))
    # Stepped Art Deco crown fins
    for i, fw in enumerate((860, 640, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_{i}", fw, 2400, 60), *WHITE), z=2240 + i * 60))
    return s3d.assembly("vice_pink_hotel_marquee", *parts)
