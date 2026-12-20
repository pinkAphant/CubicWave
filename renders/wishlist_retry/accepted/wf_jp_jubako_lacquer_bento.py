"""3-tier black-and-gold lacquer jubako bento box seated at z=0 (240x240x260 mm)."""
import sand3d as s3d

LACQ = ("painted_metal", "#1B1D22")
GOLD = ("brass", "#D6A84A")
CORD = ("fabric", "#C9342C")


def build():
    parts = []
    for i in range(3):
        z0 = i * 80
        parts.append(s3d.at(s3d.material(s3d.box(f"tier_{i}", 240, 240, 72), *LACQ), z=z0))
        parts.append(s3d.at(s3d.material(s3d.box(f"lid_{i}", 248, 248, 12), *LACQ), z=z0 + 72))
        parts.append(s3d.at(s3d.material(s3d.box(f"crane_{i}", 60, 12, 40), *GOLD), y=-122, z=z0 + 20))
    parts.append(s3d.at(s3d.material(s3d.box("cord_wrap", 252, 252, 16), *CORD), z=120))
    return s3d.assembly("wf_jp_jubako_lacquer_bento", *parts)
