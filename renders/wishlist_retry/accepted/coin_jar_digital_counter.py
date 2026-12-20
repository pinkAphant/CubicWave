"""Clear mason coin jar with screw lid, coin slot, and LCD counter."""
import sand3d as s3d

WIDTH = 112
DEPTH = 112
HEIGHT = 178
GLASS_H = 132
LID_H = 46

GLASS = ("glass", "#E6F4FA")
LID = ("plastic", "#2E323A")
LCD = ("light", "#9AB48C")


def build():
    with s3d.facets(22):
        jar = s3d.at(s3d.material(s3d.cylinder("clear_mason_jar", WIDTH, GLASS_H), *GLASS), z=0)
        jar = s3d.shell(jar, 10, open="+Z")
        lid = s3d.at(s3d.material(s3d.cylinder("screw_lid", WIDTH, LID_H), *LID), z=GLASS_H)
        lid = s3d.cut(lid, s3d.at(s3d.box("coin_slot", 52, 12, 12), z=HEIGHT - 12))
        lcd = s3d.at(s3d.material(s3d.box("lcd_total_counter", 64, 10, 24), *LCD), y=-51, z=142)
    return s3d.assembly("coin_jar_digital_counter", jar, lid, lcd)
