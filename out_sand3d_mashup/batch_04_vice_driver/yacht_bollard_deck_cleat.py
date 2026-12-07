"""Low-profile stainless-steel yacht deck cleat on concrete curb plinth (620x320x380mm)."""
import sand3d as s3d

BODY = ("chrome", "#CFD8E0")
ACC = ("concrete", "#B0B6BC")
TRIM = ("chrome", "#D4B483")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Low-profile stainless yacht horn cleat on concrete plinth
    parts.append(s3d.material(s3d.box("plinth_1", 620, 320, 160), *ACC))
    parts.append(s3d.at(s3d.material(s3d.box("cleat_base_2", 360, 140, 36), *BODY), z=160))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stem_3", 64, 120), *BODY), x=-100, z=196))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stem_4", 64, 120), *BODY), x=100, z=196))
    parts.append(s3d.at(s3d.material(s3d.box("horn_bar_5", 560, 86, 66), *BODY), z=310))
    return s3d.assembly("yacht_bollard_deck_cleat", *parts)
