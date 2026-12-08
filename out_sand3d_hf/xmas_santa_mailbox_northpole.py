import sand3d as s3d

W, D, H = 420, 420, 1180
RED = ("painted_metal", "#b82525")

def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("flared_pedestal_base", 300, 90, d2=150), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_post", 100, 580), *RED), z=90))
        body = s3d.at(s3d.material(s3d.box("arched_mailbox_body", 420, 360, 300), *RED), z=620)
        hood = s3d.at(s3d.material(s3d.dome("arched_hood", 420, 280), *RED), z=900)
        parts.extend([body, hood])
        flap = s3d.at(s3d.material(s3d.box("brass_hinged_mail_flap", 280, 18, 92), "brass", "#d4a843"), y=-189, z=810)
        parts.append(flap)
        parts.append(s3d.at(s3d.material(s3d.box("mail_slot_shadow", 300, 16, 30), "steel", "#1e2226"), y=-206, z=870))
        parts.append(s3d.at(s3d.material(s3d.box("snow_frosted_cap", 420, 370, 34), "snow", "#faf7f2"), z=1100))
    return s3d.assembly("xmas_santa_mailbox_northpole", *parts)
