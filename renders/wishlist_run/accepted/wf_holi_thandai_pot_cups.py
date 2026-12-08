"""Chilled clay matka pot of spiced thandai with brass ladle and 4 clay cups."""
import sand3d as s3d

TERRA = ("ceramic", "#B85A32")
BRASS = ("brass", "#D8A84E")
CUP_TERRA = ("ceramic", "#C46A3E")


def build():
    parts = []
    with s3d.facets(12):
        # Bulbous terracotta matka pot (d=420, h=380)
        pot_prof = s3d.poly([
            (0, 0), (120, 0), (210, 140), (180, 280), (130, 340), (140, 380), (0, 380),
        ])
        pot = s3d.at(s3d.material(s3d.revolve("thandai_matka_pot", pot_prof), *TERRA), z=0)
        parts.append(pot)

        # Brass ladle resting across the rim
        with s3d.facets(8):
            ladle_cup = s3d.at(s3d.material(s3d.cylinder("brass_ladle_cup", 56, 24), *BRASS), x=110, y=0, z=356)
            ladle_handle = s3d.at(s3d.material(s3d.box("brass_ladle_handle", 160, 14, 12), *BRASS), x=200, y=0, z=368)
            parts.extend([ladle_cup, ladle_handle])

    # 4 disposable clay kulhad cups seated at z=0 around the pot
    with s3d.facets(8):
        for i, (cx, cy) in enumerate(((-260, -120), (-260, 0), (-260, 120), (0, -260))):
            cup = s3d.at(s3d.material(s3d.cone(f"kulhad_cup_{i+1}", 68, 90, d2=84), *CUP_TERRA), x=cx, y=cy, z=0)
            parts.append(cup)

    return s3d.assembly("wf_holi_thandai_pot_cups", *parts)
