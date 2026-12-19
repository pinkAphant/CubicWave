"""Tiered red-envelope hongbao display rack with 12 gold-sealed envelopes."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1E")
RED = ("fabric", "#D92020")
GOLD = ("brass", "#E2B644")

WIDTH = 380
DEPTH = 260
HEIGHT = 440


def build():
    parts = []
    # Walnut stepped easel base and back support
    base = s3d.at(s3d.material(s3d.box("easel_base", WIDTH, DEPTH, 24), *WALNUT), z=0)
    back = s3d.at(s3d.material(s3d.box("easel_back", WIDTH - 40, 24, HEIGHT - 24), *WALNUT), y=108, z=24)
    parts.extend([base, back])

    # 3 stepped walnut shelves holding 4 envelopes each (12 total)
    for tier in range(3):
        sz = 60 + tier * 120
        sy = 40 - tier * 24
        shelf = s3d.at(s3d.material(s3d.box(f"easel_tier_{tier}", WIDTH - 20, 140, 16), *WALNUT), y=sy, z=sz)
        parts.append(shelf)

        for col in range(4):
            ex = -135 + col * 90
            env = s3d.at(s3d.material(s3d.box(f"envelope_{tier}_{col}", 76, 12, 104), *RED), x=ex, y=sy - 16, z=sz + 16)
            seal = s3d.at(s3d.material(s3d.box(f"seal_{tier}_{col}", 34, 10, 34), *GOLD), x=ex, y=sy - 22, z=sz + 54)
            parts.extend([env, seal])

    return s3d.assembly("wf_lny_hongbao_envelope_stand", *parts)
