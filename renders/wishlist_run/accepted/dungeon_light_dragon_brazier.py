"""Dragon-Claw Standing Brazier 720x720x1340 mm seated at z=0."""
import sand3d as s3d

WIDTH = 720
DEPTH = 720
HEIGHT = 1340

ROCK = ("rock", "#3C4046")
BRASS = ("brass", "#C89844")
IRON = ("steel", "#2E3238")
FIRE = ("light", "#FF6822")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("rock_plinth", 420, 120), *ROCK), z=0)
        parts.append(plinth)

        # Four dragon-claw brass struts cradling the iron fire bowl
        for i, (sx, sy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
            strut = s3d.at(
                s3d.material(s3d.box(f"dragon_claw_strut_{i}", 64, 64, 620), *BRASS),
                x=sx * 180,
                y=sy * 180,
                z=120,
                rx=-sy * 14,
                ry=sx * 14,
            )
            claw = s3d.at(
                s3d.material(s3d.cone(f"dragon_claw_tip_{i}", 72, 140, d2=24), *BRASS),
                x=sx * 120,
                y=sy * 120,
                z=720,
            )
            parts.extend([strut, claw])

        bowl_raw = s3d.at(s3d.material(s3d.cylinder("iron_fire_bowl", 440, 260), *IRON), z=780)
        bowl_cut = s3d.at(s3d.cylinder("bowl_cavity", 360, 200), z=860)
        bowl = s3d.cut(bowl_raw, bowl_cut)
        parts.append(bowl)

        for i, (fx, fy, fh) in enumerate(((0, 0, 320), (-80, 40, 220), (80, -40, 240))):
            flame = s3d.at(
                s3d.material(s3d.cone(f"brazier_flame_{i}", 140, fh, d2=16), *FIRE),
                x=fx,
                y=fy,
                z=860,
            )
            parts.append(flame)

    return s3d.assembly("dungeon_light_dragon_brazier", *parts)
