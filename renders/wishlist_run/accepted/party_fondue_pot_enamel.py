"""Retro red enamel cheese fondue pot with rechaud burner and four forks."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
RED = ("painted_metal", "#DC2626")
OAK = ("oak", "#7A4E2D")
CHEESE = ("plastic", "#FACC15")
FORK_TIPS = ["#3B82F6", "#22C55E", "#F97316", "#A855F7"]


def build():
    parts = []
    with s3d.facets(8):
        # Rechaud burner stand (230 x 210 x 48)
        burner_base = s3d.at(
            s3d.material(s3d.box("rechaud_burner_base", 230, 210, 24), *STEEL),
            z=0,
        )
        burner_crown = s3d.at(
            s3d.material(s3d.cylinder("rechaud_burner_crown", 150, 24), *STEEL),
            z=24,
        )
        parts.extend([burner_base, burner_crown])

        # Red enamel caquelon pot (d=180, h=110) seated on burner at z=48
        pot_outer = s3d.at(
            s3d.material(s3d.cylinder("caquelon_pot", 180, 110), *RED),
            z=48,
        )
        pot_cavity = s3d.at(
            s3d.cylinder("caquelon_cavity", 156, 96),
            z=62,
        )
        pot = s3d.cut(pot_outer, pot_cavity)
        parts.append(pot)

        # Oak handle on +X side (reaches x=+115 -> total X=230)
        handle = s3d.at(
            s3d.material(s3d.box("oak_pot_handle", 46, 24, 20), *OAK),
            x=102,
            z=120,
        )
        parts.append(handle)

        # Yellow cheese fill inside pot
        cheese = s3d.at(
            s3d.material(s3d.cylinder("cheese_fondue_fill", 152, 56), *CHEESE),
            z=62,
        )
        parts.append(cheese)

        # 4 color-tipped fondue forks standing in holder block on -X side
        fork_holder = s3d.at(
            s3d.material(s3d.box("fork_holder_block", 44, 110, 24), *OAK),
            x=-93,
            z=24,
        )
        parts.append(fork_holder)

        for i, tip_hex in enumerate(FORK_TIPS):
            fy = -36 + i * 24
            fork_shaft = s3d.at(
                s3d.material(s3d.box(f"fondue_fork_shaft_{i}", 8, 8, 140), *STEEL),
                x=-93,
                y=fy,
                z=48,
            )
            fork_tip = s3d.at(
                s3d.material(s3d.box(f"fondue_fork_tip_{i}", 12, 12, 22), "plastic", tip_hex),
                x=-93,
                y=fy,
                z=188,
            )
            parts.extend([fork_shaft, fork_tip])

    return s3d.assembly("party_fondue_pot_enamel", *parts)
