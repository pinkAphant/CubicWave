"""Vice City C12 penthouse_chrome hotel marquee seated at z=0: gloss black (#1a1c20) and mirror chrome (#dce2e8) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
NEON = ("light", "#FF38A8")
NEON_CYAN = ("light", "#22E8FF")


def build():
    parts = []
    # Stepped Art Deco entrance plinth & marquee canopy
    parts.append(s3d.at(s3d.material(s3d.box("marquee_plinth", 950, 1200, 120), *BLACK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 220), *BLACK), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_crown", 820, 1080, 120), *CHROME), z=2400))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_neon_pink", 960, 1210, 48), *NEON), z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_neon_cyan", 840, 1090, 36), *NEON_CYAN), z=2440))
    for sx in (-420, 420):
        for sy in (-540, 540):
            parts.append(s3d.at(s3d.material(s3d.box(f"marquee_col_{sx}_{sy}", 90, 90, 2060), *CHROME), x=sx, y=sy, z=120))
    return s3d.assembly("vice_chrome_hotel_marquee", *parts)
