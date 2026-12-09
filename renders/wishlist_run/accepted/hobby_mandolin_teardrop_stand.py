"""Sunburst teardrop A-style mandolin on desktop easel stand (250x180x620 mm)."""
import sand3d as s3d

OAK = ("oak", "#9C4A1A")
BRASS = ("brass", "#E0B43E")
CHROME = ("chrome", "#D8DEE6")
WALNUT = ("walnut", "#4E301B")


def build():
    parts = []
    with s3d.facets(8):
        # Desktop easel stand seated at z=0
        base = s3d.chamfer(s3d.box("easel_base", 250, 180, 24), 4)
        parts.append(s3d.material(s3d.at(base, z=0), *WALNUT))
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.box(f"easel_arm_{sx}", 22, 22, 220), x=sx * 95, y=20, z=24), *WALNUT))
        # Teardrop A-style mandolin body (z=120..520)
        body = s3d.chamfer(s3d.box("mandolin_body", 220, 48, 400), 18)
        parts.append(s3d.material(s3d.at(body, y=-10, z=120), *OAK))
        # Twin F-holes
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.box(f"f_hole_{sx}", 16, 12, 90), x=sx * 62, y=-34, z=280), *WALNUT))
        # Brass tailpiece
        parts.append(s3d.material(s3d.at(s3d.box("tailpiece", 60, 16, 110), y=-36, z=150), *BRASS))
        # Neck + headstock
        parts.append(s3d.material(s3d.at(s3d.box("neck", 44, 26, 260), y=-10, z=500), *WALNUT))
        parts.append(s3d.material(s3d.at(s3d.box("headstock", 90, 24, 110), y=-10, z=510), *WALNUT))
        # 8 chrome tuners
        for i in range(8):
            sx = -1 if i < 4 else 1
            k = i % 4
            parts.append(s3d.material(s3d.at(s3d.box(f"tuner_{i}", 18, 18, 18), x=sx * 52, y=-10, z=525 + k * 26), *CHROME))
    return s3d.assembly("hobby_mandolin_teardrop_stand", *parts)
