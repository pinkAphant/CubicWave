"""Bronze stallion rearing above a monumental stepped plinth (1800x3000x3850 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1800, 3000, 3850
PLINTH_H = 1280
CONCRETE = ("concrete", "#77736D")
MARBLE = ("marble", "#C9C1B2")
COPPER = ("copper", "#42685B")
BRASS = ("brass", "#BA9148")


def build():
    parts = [
        s3d.material(s3d.chamfer(s3d.at(s3d.box("monument_bottom_step", WIDTH, DEPTH, 180), z=0), 35), *CONCRETE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("monument_marble_die", 1600, 2780, 850), z=180), 25), *MARBLE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("monument_cornice_lower", 1720, 2900, 100), z=1030), 20), *CONCRETE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("monument_cornice_cap", WIDTH, DEPTH, 150), z=1130), 25), *MARBLE),
    ]
    plaque_l = s3d.chamfer(s3d.at(s3d.box("brass_side_plaque_l", 22, 760, 400), x=-811, y=0, z=430), 8)
    plaque_r = s3d.chamfer(s3d.at(s3d.box("brass_side_plaque_r", 22, 760, 400), x=811, y=0, z=430), 8)
    parts += [s3d.material(plaque_l, *BRASS), s3d.material(plaque_r, *BRASS)]
    with s3d.facets(8):
        hind_l = s3d.wire("grounded_hind_leg_l", [(-260, 520, 1280), (-300, 430, 1580),
                                                  (-250, 170, 2030), (-180, 30, 2300)], 210)
        hind_r = s3d.wire("grounded_hind_leg_r", [(260, 520, 1280), (300, 430, 1580),
                                                  (250, 170, 2030), (180, 30, 2300)], 210)
        hoof_l = s3d.chamfer(s3d.at(s3d.box("rear_hoof_l", 310, 430, 150), x=-260, y=470, z=1280), 35)
        hoof_r = s3d.chamfer(s3d.at(s3d.box("rear_hoof_r", 310, 430, 150), x=260, y=470, z=1280), 35)
        barrel = s3d.loft("rearing_barrel_chest",
                          s3d.at(s3d.ellipse(690, 720), y=260, z=1920),
                          s3d.at(s3d.ellipse(820, 900), y=70, z=2340),
                          s3d.at(s3d.ellipse(710, 690), y=-170, z=2740))
        neck = s3d.loft("arched_stallion_neck",
                        s3d.at(s3d.ellipse(520, 570), y=-220, z=2550),
                        s3d.at(s3d.ellipse(440, 520), y=-390, z=3000),
                        s3d.at(s3d.ellipse(330, 390), y=-480, z=3370))
        head = s3d.chamfer(s3d.at(s3d.box("stallion_head", 390, 540, 480), y=-540, z=3260, rx=-20), 55)
        muzzle = s3d.chamfer(s3d.at(s3d.box("flared_angular_muzzle", 360, 390, 250), y=-760, z=3290, rx=-20), 45)
        ear_l = s3d.at(s3d.cone("stallion_ear_l", 120, 350, d2=25), x=-120, y=-430, z=3500, rx=-10)
        ear_r = s3d.at(s3d.cone("stallion_ear_r", 120, 350, d2=25), x=120, y=-430, z=3500, rx=-10)
        mane = s3d.wire("jagged_mane_ridge", [(0, 180, 2570), (0, 30, 2900), (0, -80, 3210),
                                              (0, -230, 3480)], 150)
        fore_l = s3d.wire("tucked_raised_foreleg_l", [(-270, -330, 2620), (-350, -700, 2470),
                                                      (-330, -980, 2700), (-300, -1110, 2620)], 150)
        fore_r = s3d.wire("tucked_raised_foreleg_r", [(270, -330, 2620), (350, -700, 2470),
                                                      (330, -980, 2700), (300, -1110, 2620)], 150)
        forehoof_l = s3d.chamfer(s3d.at(s3d.box("raised_forehoof_l", 220, 250, 160), x=-300, y=-1110, z=2540), 25)
        forehoof_r = s3d.chamfer(s3d.at(s3d.box("raised_forehoof_r", 220, 250, 160), x=300, y=-1110, z=2540), 25)
        tail = s3d.wire("sweeping_grounded_tail", [(0, 600, 2240), (0, 980, 2070), (0, 1220, 1650),
                                                   (0, 1100, 1280), (0, 750, 1280)], 250)
    parts += [s3d.material(p, *COPPER) for p in
              (hind_l, hind_r, hoof_l, hoof_r, barrel, neck, head, muzzle, ear_l, ear_r,
               fore_l, fore_r, forehoof_l, forehoof_r, tail)]
    parts.append(s3d.material(mane, *BRASS))
    return s3d.assembly("statue_bronze_rearing_horse", *parts)
