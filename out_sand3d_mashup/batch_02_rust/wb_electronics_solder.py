"""Electronics & turret-circuit soldering workbench with twin monitors and spools 1580x780x1520 mm."""
import sand3d as s3d

TOP = ("birch", "#B89464")
FRAME = ("steel", "#3A3F45")
SCREEN = ("light", "#50E4FF")
SPOOL = ("copper", "#C07842")
CASE = ("plastic", "#24282C")


def build():
    parts = []
    for sx in (-720, 720):
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1460, 660, 36), *TOP), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1580, 780, 60), *TOP), z=840))
    for sx in (-340, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"mon_case_{sx}", 460, 120, 360), *CASE), x=sx, y=200, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box(f"mon_scr_{sx}", 400, 18, 280), *SCREEN), x=sx, y=136, z=1080))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wire_spool", 180, 220), *SPOOL), x=-620, y=0, z=900))
    return s3d.assembly("wb_electronics_solder", *parts)
