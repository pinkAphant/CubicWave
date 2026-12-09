"""Mongolian chimney brass hotpot seated at z=0: flared brass ring-moat bowl surrounding a central tapered chimney flue on a tripod brazier."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
IRON = ("steel", "#3A3E44")


def build():
    with s3d.facets(12):
        # tripod brazier base ring at z=0
        brazier = s3d.at(s3d.material(s3d.torus("brazier_ring", 220, 24), *IRON), z=12)
        parts = [brazier]
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"brazier_leg_{i}", 26, 26, 120), *IRON),
                                x=0, y=110, z=0, rz=i * 120))

        # flared ring-moat bowl (hollowed)
        bowl_outer = s3d.at(s3d.material(s3d.cone("hotpot_bowl", 200, 150, d2=340), *BRASS), z=120)
        bowl_cut = s3d.at(s3d.cylinder("bowl_cavity", 280, 130), z=150)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)

        # central tapered chimney flue rising to z=310
        with s3d.facets(8):
            flue = s3d.at(s3d.material(s3d.cone("chimney_flue", 90, 190, d2=56), *BRASS), z=120)
            cap = s3d.at(s3d.material(s3d.cylinder("flue_cap", 70, 14), *BRASS), z=296)
        parts += [flue, cap]

    return s3d.assembly("wf_lny_brass_hotpot_cauldron", *parts)
