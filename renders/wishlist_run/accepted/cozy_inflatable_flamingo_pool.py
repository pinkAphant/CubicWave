"""Giant glossy pink inflatable pool float flamingo (1120x980x780mm)."""
import sand3d as s3d

PINK = ("glossy_plastic", "#FF5992")
CREAM = ("plastic", "#F4F4F0")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # Wide swim-ring body seated at z=0
        parts.append(s3d.at(s3d.material(s3d.torus("swim_ring", 760, 220), *PINK), z=110))
        # Flared wing fins
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cone(f"wing_fin_{sx}", 200, 260, d2=60), *PINK), x=sx * 420, z=220, ry=sx * 25))
        # S-curved neck rising to z=780
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_lower", 110, 340), *PINK), x=240, y=120, z=200, ry=-18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_upper", 96, 300), *PINK), x=330, y=120, z=500, ry=22))
        # Head + black-tipped beak
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_head", 150), *PINK), x=390, y=120, z=630))
        parts.append(s3d.at(s3d.material(s3d.cone("beak_base", 70, 90, d2=40), *CREAM), x=450, y=120, z=660, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("beak_tip", 40, 50, d2=10), *BLACK), x=530, y=120, z=640, ry=140))
        # Tail fin
        parts.append(s3d.at(s3d.material(s3d.cone("tail_fin", 160, 200, d2=40), *PINK), x=-420, y=0, z=260, ry=-35))
    return s3d.assembly("cozy_inflatable_flamingo_pool", *parts)
