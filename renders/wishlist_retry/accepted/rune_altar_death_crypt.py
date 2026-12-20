"""Death Rune Altar with hooded stone gargoyle posts and iron chain railings."""
import sand3d as s3d

SLATE = ("rock", "#282A30")
IRON = ("steel", "#383C44")
SIGIL = ("light", "#E8E8F8")

WIDTH = 1340
DEPTH = 1240
HEIGHT = 1480


def build():
    parts = []
    # Stepped tomb base seated at z=0
    step1 = s3d.chamfer(s3d.box("tomb_step_1", WIDTH, DEPTH, 160), 16)
    parts.append(s3d.material(step1, *SLATE))
    step2 = s3d.at(s3d.chamfer(s3d.box("tomb_step_2", WIDTH - 140, DEPTH - 140, 140), 14), z=160)
    parts.append(s3d.material(step2, *SLATE))

    # Central altar plinth & recessed skull-sigil slab
    plinth = s3d.at(s3d.chamfer(s3d.box("altar_plinth", 680, 560, 480), 16), z=300)
    parts.append(s3d.material(plinth, *SLATE))
    sigil = s3d.at(s3d.box("skull_sigil_slab", 320, 24, 260), y=-286, z=420)
    parts.append(s3d.material(sigil, *SIGIL))

    # Four hooded stone gargoyle posts
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                px = sx * (WIDTH // 2 - 110)
                py = sy * (DEPTH // 2 - 110)
                post = s3d.at(s3d.cylinder(f"gargoyle_post_{sx}_{sy}", 140, 980), x=px, y=py, z=300)
                hood = s3d.at(s3d.cone(f"gargoyle_hood_{sx}_{sy}", 180, 200, d2=40), x=px, y=py, z=1280)
                parts.extend([s3d.material(post, *SLATE), s3d.material(hood, *SLATE)])

        # Iron chain railings between front posts
        for sx in (-1, 1):
            rail = s3d.at(
                s3d.wire("chain_railing", [(sx * (WIDTH // 2 - 110), -490, 760), (sx * 360, -490, 680)], 24),
                z=0,
            )
            parts.append(s3d.material(rail, *IRON))

    return s3d.assembly("rune_altar_death_crypt", *parts)
