import sand3d as s3d

OAK = ("oak", "#9A7044")
PLASTIC = ("plastic", "#282B30")
CHROME = ("chrome", "#D4DAE0")

LENGTH = 42
WIDTH = 42
HEIGHT = 16


def build():
    dish_blank = s3d.at(s3d.material(s3d.extrude("oak_catch_dish_blank", s3d.rect(42, 42, chamfer=5), 12), *OAK), z=0)
    dish = s3d.shell(dish_blank, 10, open="+Z")
    s3d.material(dish, *OAK)
    receiver = s3d.at(s3d.material(s3d.box("nano_receiver_body", 20, 14, 10), *PLASTIC), y=-5, z=4)
    connector = s3d.at(s3d.material(s3d.box("nano_receiver_chrome_connector", 12, 10, 10), *CHROME), y=9, z=4)
    return s3d.assembly("nano_receiver_dongle_tray", dish, receiver, connector)
