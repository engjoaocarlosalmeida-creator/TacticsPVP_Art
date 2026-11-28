import os, math, bpy

OUT_DIR = r"J:\TacticsPVP_Art\Characters\02_Master_Rigs"

for gender in ("F", "M"):
    fpath = os.path.join(OUT_DIR, f"MasterBody_{gender}.blend")
    bpy.ops.wm.open_mainfile(filepath=fpath)

    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    arm.data.pose_position = 'REST'
    bpy.context.view_layer.update()

    for o in list(bpy.context.scene.objects):
        if o.type in ("CAMERA", "LIGHT"):
            bpy.data.objects.remove(o, do_unlink=True)

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "FLAT"
    scene.display.shading.color_type = "SINGLE"
    scene.display.shading.single_color = (0.78, 0.78, 0.80)
    scene.render.film_transparent = True
    scene.render.resolution_x = 576
    scene.render.resolution_y = 896
    scene.render.resolution_percentage = 100

    cam_data = bpy.data.cameras.new("OrthoCam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = 1.54
    cam = bpy.data.objects.new("OrthoCam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam

    for vname, loc, rot in [
        ("front", (0.0, -3.0, 0.675), (math.radians(90.0), 0.0, 0.0)),
        ("side",  (-3.0, 0.0, 0.675), (math.radians(90.0), 0.0, math.radians(-90.0))),
        ("back",  (0.0,  3.0, 0.675), (math.radians(90.0), 0.0, math.radians(180.0))),
    ]:
        cam.location = loc
        cam.rotation_euler = rot
        scene.render.filepath = os.path.join(OUT_DIR, f"_tmp_{gender}_{vname}.png")
        bpy.ops.render.render(write_still=True)
