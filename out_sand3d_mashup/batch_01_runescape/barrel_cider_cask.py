"""Falador apple-cider oak cask mounted on horizontal timber cradle (880x640x740mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#855A34')
HOOP_MAT = ('steel', '#3B3F46')
ACCENT_MAT = ('brass', '#CFA644')


def build():
    parts = []
    with s3d.facets(20):
        # Horizontal cask seated on twin notched timber cradles at z=0
        for i, sx in enumerate((-260, 260)):
            cradle_raw = s3d.at(s3d.box("cradle_%d" % i, 86, 560, 260), x=sx, z=0)
            notch = s3d.at(s3d.cylinder("cradle_notch_%d" % i, 540, 120), x=sx - 60, z=430, ry=90)
            parts.append(s3d.material(s3d.cut(cradle_raw, notch), *WOOD_MAT))
        s1 = s3d.at(s3d.cone("cask_l", 520, 420, 600), x=-420, z=430, ry=90)
        s2 = s3d.at(s3d.cone("cask_r", 600, 420, 520), x=0, z=430, ry=90)
        parts.extend([s3d.material(s1, *WOOD_MAT), s3d.material(s2, *WOOD_MAT)])
        for i, (hx, hd) in enumerate(((-360, 540), (-150, 588), (150, 588), (360, 540))):
            hoop = s3d.at(s3d.torus("cask_hoop_%d" % i, hd, 24), x=hx, z=430, ry=90)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        spigot = s3d.at(s3d.cylinder("brass_spigot", 36, 110), x=400, z=320, ry=90)
        parts.append(s3d.material(spigot, *ACCENT_MAT))
    return s3d.assembly("barrel_cider_cask", *parts)
