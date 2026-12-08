"""Oversized painted wooden Hanukkah dreidel spinning top seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2868C4")
GOLD = ("brass", "#E0B43E")
WOOD = ("oak", "#8C5A32")


def build():
    with s3d.facets(4):
        # 4-sided bevel-bottom cube (420 x 420 x 420 at z=120..540)
        body = s3d.at(
            s3d.material(s3d.box("dreidel_body", 420, 420, 420), *BLUE),
            z=120,
            rz=45,
        )
        # Turned wooden handle (z=540..680)
        handle = s3d.at(
            s3d.material(s3d.cylinder("dreidel_handle", 64, 140), *WOOD),
            z=540,
        )
        handle_knob = s3d.at(
            s3d.material(s3d.sphere("dreidel_handle_knob", 96), *WOOD),
            z=600,
        )

    # Golden Hebrew letter inlays on 4 faces (flush at 420 mm width)
    inlays = []
    for i, (lx, ly, rz) in enumerate(((0, -204, 0), (0, 204, 180), (-204, 0, -90), (204, 0, 90))):
        inlay = s3d.at(
            s3d.material(s3d.box(f"dreidel_letter_{i}", 140, 12, 180), *GOLD),
            x=lx,
            y=ly,
            z=240,
            rz=rz,
        )
        inlays.append(inlay)

    return s3d.assembly("wf_jewish_dreidel_giant_prop", body, handle, handle_knob, *inlays)
