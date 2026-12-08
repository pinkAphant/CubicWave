import sand3d as s3d

STONE = ("concrete", "#71717a")
IRON = ("steel", "#1e2226")
MOSS = ("moss", "#435b32")
AMBER = ("light", "#f59e0b")


def build():
    parts = []
    for i, (w, d, h) in enumerate([(340, 340, 90), (290, 290, 70), (260, 260, 260), (260, 260, 260), (260, 260, 260), (300, 300, 70), (340, 340, 50)]):
        z = sum([90, 70, 260, 260, 260, 70, 50][:i])
        parts.append(s3d.at(s3d.material(s3d.box("ashlar_course_%d" % i, w, d, h), *STONE), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("mossy_cap", 420, 420, 20), *MOSS), z=1050))
    with s3d.facets(8):
        bracket = s3d.material(s3d.box("crooked_iron_bracket_upright", 20, 20, 170), *IRON)
        s3d.at(bracket, x=150, z=1070)
        arm = s3d.at(s3d.material(s3d.box("crooked_iron_bracket_arm", 120, 20, 20), *IRON), x=100, z=1240)
        lamp = s3d.at(s3d.material(s3d.cylinder("flickering_amber_lantern", 150, 210), *AMBER), x=100, z=1130)
        base = s3d.at(s3d.material(s3d.cone("lantern_base", 180, 45), *IRON), x=100, z=1100)
        roof = s3d.at(s3d.material(s3d.cone("lantern_roof", 210, 80, d2=30), *IRON), x=100, z=1340)
        finial = s3d.at(s3d.material(s3d.cone("lantern_finial", 30, 100), *IRON), x=100, z=1420)
    return s3d.assembly("hallow_cemetery_gate_lamp", *parts, bracket, arm, lamp, base, roof, finial)
