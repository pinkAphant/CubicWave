"""Colorful ribbon-wrapped wooden piñata bat with a wrist loop."""
import sand3d as s3d

OAK = ("oak", "#a47647")
PINK = ("fabric", "#ec4899")
YELLOW = ("fabric", "#facc15")
BLUE = ("fabric", "#38bdf8")
VELVET = ("velvet", "#1e2226")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("turned_oak_bat", 45, 740), *OAK), z=0))
        for i, (name, mat) in enumerate((("pink", PINK), ("yellow", YELLOW), ("blue", BLUE))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ribbon_band_{name}", 45, 120), *mat), z=120 + i * 180))
        parts.append(s3d.at(s3d.material(s3d.torus("velvet_wrist_loop", 45, 10), *VELVET), z=735))
    return s3d.assembly("party_pinata_stick_striped", *parts)
