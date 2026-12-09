"""Metepec clay Tree of Life candelabrum with 5 glowing candles."""
import sand3d as s3d

WIDTH = 480
DEPTH = 240
HEIGHT = 620

TERRA = ("ceramic", "#c86438")
TERRA_DK = ("ceramic", "#9e4a28")
FLAME = ("light", "#ffaa33")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped terracotta plinth seated at z=0
        base1 = s3d.at(s3d.material(s3d.cylinder("plinth_base", 260, 44), *TERRA_DK), z=0)
        base2 = s3d.at(s3d.material(s3d.cylinder("plinth_crown", 180, 36), *TERRA), z=44)
        parts.extend([base1, base2])

        # Central trunk rising to z=420
        trunk = s3d.at(s3d.material(s3d.cylinder("tree_trunk", 64, 380), *TERRA), z=80)
        parts.append(trunk)

        # Symmetrical branching arms + 5 candle holders
        arms = [
            (-1, 220, 180, 140),
            (1, 220, 180, 140),
            (-1, 150, 320, 110),
            (1, 150, 320, 110),
        ]
        for idx, (sx, ax, az, aw) in enumerate(arms):
            arm = s3d.at(
                s3d.material(s3d.box(f"branch_arm_{idx}", aw, 36, 28), *TERRA),
                x=sx * (aw // 2 + 10),
                z=az,
            )
            cup = s3d.at(
                s3d.material(s3d.cylinder(f"candle_cup_{idx}", 56, 24), *TERRA_DK),
                x=sx * ax,
                z=az + 28,
            )
            wax = s3d.at(
                s3d.material(s3d.cylinder(f"candle_wax_{idx}", 28, 90), *TERRA),
                x=sx * ax,
                z=az + 52,
            )
            flame = s3d.at(
                s3d.material(s3d.cone(f"candle_flame_{idx}", 22, 44), *FLAME),
                x=sx * ax,
                z=az + 142,
            )
            parts.extend([arm, cup, wax, flame])

        # Center top candle reaching z=620
        top_cup = s3d.at(s3d.material(s3d.cylinder("center_cup", 64, 28), *TERRA_DK), z=460)
        top_wax = s3d.at(s3d.material(s3d.cylinder("center_wax", 30, 100), *TERRA), z=488)
        top_flame = s3d.at(s3d.material(s3d.cone("center_flame", 24, 48), *FLAME), z=572)
        parts.extend([top_cup, top_wax, top_flame])

        # Studded miniature skulls & suns on trunk
        for idx, sz in enumerate((160, 240, 320)):
            stud = s3d.at(
                s3d.material(s3d.sphere(f"trunk_stud_{idx}", 36), *TERRA_DK),
                y=-32,
                z=sz,
            )
            parts.append(stud)

    return s3d.assembly("wf_ddlm_tree_of_life_candelabra", *parts)
