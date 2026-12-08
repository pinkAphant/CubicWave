"""Folding stainless-steel fingernail clipper with curved jaws and swivel lever."""
import sand3d as s3d

CHROME = ("chrome", "#D4DAE0")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Lower jaw body seated flush at z=0
    lower_jaw = s3d.at(
        s3d.material(s3d.box("lower_jaw_body", 22, 82, 10), *CHROME),
        z=0,
    )
    # Curved upper jaw blade
    upper_jaw = s3d.at(
        s3d.material(s3d.box("curved_upper_jaw", 20, 76, 8), *CHROME),
        y=2,
        z=10,
    )
    # Center rivet pin
    with s3d.facets(8):
        rivet = s3d.at(
            s3d.material(s3d.cylinder("center_rivet_pin", 10, 18), *STEEL),
            y=-24,
            z=0,
        )
    # Swiveled top lever
    lever = s3d.at(
        s3d.material(s3d.box("clipper_top_lever", 18, 68, 6), *CHROME),
        y=4,
        z=12,
    )
    lever_grp = s3d.group("clipper_lever_group", lever)
    s3d.joint(
        "clipper_lever_hinge",
        lever_grp,
        on=s3d.bbox(rivet, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 22),
    )

    parts.extend([lower_jaw, upper_jaw, rivet, lever_grp])
    return s3d.assembly("nail_clipper_folding", *parts)
