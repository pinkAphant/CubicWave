"""Open hexagonal cut-glass compote dish with flared star-cut rim, tapered stem, and heavy stepped foot."""
import sand3d as s3d

GLASS = ("glass", "#EEF7FA")


def build():
    with s3d.facets(6):
        # Heavy stepped glass foot seated at z=0
        foot_low = s3d.at(s3d.material(s3d.cylinder("foot_lower", 110, 16), *GLASS), z=0)
        foot_high = s3d.at(s3d.material(s3d.cylinder("foot_upper", 84, 14), *GLASS), z=16)

        # Tapered glass stem
        stem = s3d.at(s3d.material(s3d.cone("tapered_stem", 44, 56, d2=32), *GLASS), z=30)

        # Hollowed hexagonal compote bowl (outer d=172, inner cavity d=148)
        bowl_outer = s3d.at(s3d.material(s3d.cone("compote_bowl", 48, 68, d2=172), *GLASS), z=86)
        bowl_cav = s3d.at(s3d.cylinder("bowl_cavity", 148, 60), z=96)
        bowl = s3d.cut(bowl_outer, bowl_cav)

    return s3d.assembly("candy_dish_hex_compote", foot_low, foot_high, stem, bowl)
