"""Oversized yard-display wicker cornucopia overflowing with giant pumpkins."""
import sand3d as s3d

WICKER = ("pine", "#B08248")
HAY = ("pine", "#CFA754")
PUMPKIN = ("plastic", "#E86A1E")
LEAF = ("leaf", "#B84A24")


def build():
    parts = []
    with s3d.facets(12):
        # Woven horn shell seated on a pine hay pad at z=0
        pad = s3d.at(s3d.material(s3d.box("hay_pad", 420, 320, 48), *HAY), x=-220, z=0)
        parts.append(pad)

        # 12-facet wicker horn shell built from 5 lofted sections (open mouth)
        horn = s3d.loft(
            "woven_horn_shell",
            s3d.at(s3d.circle(120), x=-220, z=48),
            s3d.at(s3d.circle(260), x=-60, z=120),
            s3d.at(s3d.circle(420), x=120, z=220),
            s3d.at(s3d.circle(580), x=280, z=320),
            s3d.at(s3d.circle(680), x=420, z=400),
        )
        parts.append(s3d.material(horn, *WICKER))

        # Overflowing giant pumpkins spilling out of the mouth
        for i, (px, py, pz, d) in enumerate([
            (320, -80, 340, 220),
            (420, 60, 380, 240),
            (520, -40, 320, 200),
            (480, 80, 460, 180),
        ]):
            p = s3d.at(s3d.material(s3d.sphere(f"giant_pumpkin_{i}", d), *PUMPKIN), x=px, y=py, z=pz)
            parts.append(p)

        # Leaf garlands draped over the rim
        for i, (lx, ly, lz) in enumerate([(240, -140, 360), (360, 120, 420), (480, -60, 480)]):
            garland = s3d.at(s3d.material(s3d.box(f"leaf_garland_{i}", 160, 60, 24), *LEAF), x=lx, y=ly, z=lz, rz=25)
            parts.append(garland)

    return s3d.assembly("sd_cornucopia_giant_lawn_basket", *parts)
