"""Giant glossy pink inflatable pool float flamingo (1120x980x780mm)."""
import sand3d as s3d

PINK = ("glossy_plastic", "#FF5992")
CREAM = ("plastic", "#F4F4F0")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    with s3d.facets(10):
        # Wide swim-ring body seated at z=0
        parts.append(s3d.at(s3d.material(s3d.torus("swim_ring", 620, 220), *PINK), z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_top", 620, 120), *PINK), z=220))
        # Flared wing fins
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"wing_fin_{sx}", 220, 140, 120), *PINK), x=sx * 380, z=280, ry=sx * 20))
        # S-curved neck rising to z=780
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_lower", 90, 260), *PINK), x=220, y=0, z=300, ry=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_upper", 80, 220), *PINK), x=290, y=0, z=520, ry=-14))
        parts.append(s3d.at(s3d.material(s3d.sphere("head", 150), *PINK), x=270, y=0, z=630))
        # Black-tipped beak
        parts.append(s3d.at(s3d.material(s3d.wedge("beak", 130, 70, 60), *CREAM), x=360, y=0, z=660, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.wedge("beak_tip", 50, 50, 50), *BLACK), x=430, y=0, z=640, ry=-35))
        # Tail fin
        parts.append(s3d.at(s3d.material(s3d.wedge("tail_fin", 160, 100, 140), *PINK), x=-380, z=260, ry=25))
    return s3d.assembly("cozy_inflatable_flamingo_pool", *parts)
