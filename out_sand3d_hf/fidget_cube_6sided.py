import sand3d as s3d

SIZE = 36
DARK = ("plastic", "#32363E")
BLUE = ("painted_metal", "#42A8E0")


def build():
    body = s3d.at(s3d.material(s3d.extrude("chamfered_fidget_cube", s3d.rect(36, 36, chamfer=4), 26), *DARK), z=0)
    parts = [body]
    for i, (x, y) in enumerate(((-11, -11), (0, -11), (11, -11), (-11, 0), (0, 0))):
        parts.append(s3d.at(s3d.material(s3d.box("click_button_%d" % (i + 1), 10, 10, 10), *BLUE), x=x, y=y, z=18))
    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("joystick_stem", 10, 10), *BLUE), x=9, y=7, z=26)
        nub = s3d.at(s3d.material(s3d.sphere("joystick_nub", 8), *BLUE), x=9, y=7, z=28)
    toggle = s3d.at(s3d.material(s3d.box("toggle_switch", 10, 10, 10), *BLUE), x=-11, y=11, z=26)
    parts.extend([stem, nub, toggle])
    return s3d.assembly("fidget_cube_6sided", *parts)
