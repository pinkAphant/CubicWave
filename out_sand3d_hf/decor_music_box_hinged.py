"""Heirloom walnut tabletop wind-up music box with crimson velvet lining and hinged lid."""
import sand3d as s3d

WALNUT = ("walnut", "#633E22")
VELVET = ("velvet", "#8E232B")
BRASS = ("brass", "#D8AB4E")
STEEL = ("steel", "#A0A6AD")

BOX_W = 146
BOX_D = 122
BASE_H = 74
LID_H = 24


def build():
    parts = []
    # Hollowed walnut box base
    box_outer = s3d.at(
        s3d.material(s3d.box("music_box_base", BOX_W, BOX_D, BASE_H), *WALNUT),
        x=-9,
        z=0,
    )
    cavity = s3d.at(
        s3d.box("music_box_cavity", BOX_W - 24, BOX_D - 24, BASE_H - 18),
        x=-9,
        z=18,
    )
    box_base = s3d.cut(box_outer, cavity)
    parts.append(box_base)

    # Crimson velvet lining
    velvet_pad = s3d.at(
        s3d.material(s3d.box("crimson_velvet_lining", BOX_W - 24, BOX_D - 24, 10), *VELVET),
        x=-9,
        z=18,
    )
    parts.append(velvet_pad)

    # Internal brass pinned drum cylinder + steel comb block
    with s3d.facets(12):
        drum = s3d.at(
            s3d.material(s3d.cylinder("music_drum_brass", 24, 54), *BRASS),
            x=-36,
            y=10,
            z=30,
            ry=90,
        )
        parts.append(drum)

    comb = s3d.at(
        s3d.material(s3d.box("music_comb_steel", 48, 24, 14), *STEEL),
        x=18,
        y=-14,
        z=28,
    )
    parts.append(comb)

    # Protruding brass T-wing winding key on the right side (+X)
    with s3d.facets(8):
        key_shaft = s3d.at(
            s3d.material(s3d.cylinder("winding_key_shaft", 10, 18), *BRASS),
            x=64,
            z=32,
            ry=90,
        )
        parts.append(key_shaft)
    key_wing = s3d.at(
        s3d.material(s3d.box("winding_key_twing", 10, 28, 12), *BRASS),
        x=77,
        z=31,
    )
    parts.append(key_wing)

    # Beveled hinged walnut lid on revolute joint lid_hinge
    lid_lower = s3d.at(
        s3d.material(s3d.box("music_lid_lower", BOX_W, BOX_D, 14), *WALNUT),
        x=-9,
        z=BASE_H,
    )
    lid_bevel = s3d.at(
        s3d.material(s3d.box("music_lid_bevel", BOX_W - 14, BOX_D - 14, 10), *WALNUT),
        x=-9,
        z=BASE_H + 14,
    )
    lid_group = s3d.group("music_box_lid_group", lid_lower, lid_bevel)
    lid_joint = s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(box_base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(lid_joint)

    return s3d.assembly("decor_music_box_hinged", *parts)
