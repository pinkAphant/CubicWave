"""Clear mason coin jar with screw lid, coin slot, and LCD counter."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
LID = ("plastic", "#2E323A")
LCD = ("light", "#9AB48C")
COIN = ("copper", "#C87533")


def build():
    with s3d.facets(22):
        jar = s3d.cylinder("clear_mason_jar", 112, 132)
        jar = s3d.at(jar, z=0)
        s3d.material(jar, *GLASS)
        lid = s3d.cylinder("screw_lid", 112, 22)
        lid = s3d.at(lid, z=132)
        s3d.material(lid, *LID)
        slot = s3d.at(s3d.box("coin_slot", 48, 12, 12), z=146)
        s3d.material(slot, *LID)
        lcd = s3d.at(s3d.box("lcd_total_counter", 64, 12, 24), y=-50, z=76)
        s3d.material(lcd, *LCD)
        coins = s3d.at(s3d.cylinder("visible_copper_coins", 72, 24), z=12)
        s3d.material(coins, *COIN)
    return s3d.assembly("coin_jar_digital_counter", jar, lid, slot, lcd, coins)
