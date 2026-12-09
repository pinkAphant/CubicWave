"""Rust C12 toxic skin garage door seated at z=0: acid green and corroded iron sectional roll-up door."""
import sand3d as s3d

GREEN = ("painted_metal", "#65C728")
IRON = ("steel", "#4A4E52")
DARK = ("steel", "#2E3236")


def build():
    parts = []
    # Side track channels (180 x 120 x 2400)
    for sx in (-1010, 1010):
        parts.append(s3d.at(s3d.material(s3d.box(f"track_{sx}", 180, 120, 2400), *DARK), x=sx, y=0, z=0))

    # Sectional roll-up door panels (1840 x 60 x 2400)
    for i in range(6):
        z0 = i * 400
        mat = GREEN if i % 2 == 0 else IRON
        parts.append(s3d.at(s3d.material(s3d.box(f"panel_{i}", 1840, 60, 396), *mat), x=0, y=0, z=z0))

    # Horizontal rib battens
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{i}", 1840, 24, 40), *DARK), x=0, y=-40, z=i * 400 + 180))

    # Top weather hood
    parts.append(s3d.at(s3d.material(s3d.box("hood", 2020, 160, 80), *DARK), x=0, y=0, z=2320))

    return s3d.assembly("c12_toxic_garage_door", *parts)
