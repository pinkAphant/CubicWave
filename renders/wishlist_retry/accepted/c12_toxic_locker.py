"""Rust C12 toxic skin locker seated at z=0: acid green and corroded iron triple-bay locker."""
import sand3d as s3d

GREEN = ("painted_metal", "#65C728")
IRON = ("steel", "#4A4E52")
DARK = ("steel", "#26282B")
LOCK = ("brass", "#C89B3C")


def build():
    parts = []
    # Main locker body (1080 x 460 x 1900 at z=0)
    body = s3d.at(s3d.material(s3d.box("locker_body", 1080, 460, 1900), *GREEN), z=0)
    parts.append(body)

    # Top cap & bottom plinth
    top_cap = s3d.at(s3d.material(s3d.box("top_cap", 1100, 480, 50), *IRON), z=1900)
    parts.append(top_cap)

    # 3 vertical doors with louvered vents and padlock clasps
    for i, dx in enumerate((-350, 0, 350)):
        door = s3d.at(s3d.material(s3d.box(f"locker_door_{i}", 330, 24, 1820), *GREEN), x=dx, y=-242, z=40)
        parts.append(door)
        for vz in (1480, 1540, 1600):
            vent = s3d.at(s3d.material(s3d.box(f"vent_{i}_{vz}", 220, 14, 24), *DARK), x=dx, y=-252, z=vz)
            parts.append(vent)
        clasp = s3d.at(s3d.material(s3d.box(f"clasp_{i}", 44, 24, 90), *LOCK), x=dx + 110, y=-258, z=920)
        parts.append(clasp)

    return s3d.assembly("c12_toxic_locker", *parts)
