"""MIRA / 01. Run only after approval of the sample board."""
import argparse
import math
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("folder", type=Path)
parser.add_argument("--approved", action="store_true")
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
if not args.approved:
    parser.error("Storyboard approval required. No files created.")

import bpy
from mathutils import Vector

out = args.folder.resolve()
out.mkdir(parents=True, exist_ok=False)
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use a fresh Blender background process")
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()
scene = bpy.context.scene
r = scene.render
r.engine = "CYCLES"
scene.cycles.samples = 3
scene.cycles.max_bounces = 2
scene.cycles.use_denoising = True
r.resolution_x, r.resolution_y, r.resolution_percentage = 288, 512, 100
scene.frame_start, scene.frame_end, r.fps = 1, 60, 12
scene.world = bpy.data.worlds.new("Warm fill")
scene.world.color = (.32, .27, .23)


def finish(name, rgb, rough=.38, metal=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF").inputs
    shader["Base Color"].default_value = mat.diffuse_color
    shader["Roughness"].default_value = rough
    shader["Metallic"].default_value = metal
    return mat


def drum(name, radius, z, height, bevel, mat, x=0, y=0, sides=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius,
                                        depth=height, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    for face in obj.data.polygons:
        face.use_smooth = abs(face.normal.z) < .5
    mod = obj.modifiers.new("Rolled edge", "BEVEL")
    mod.width, mod.segments, mod.harden_normals = bevel, 6, True
    return obj


ivory = finish("Porcelain", (.89, .72, .49))
red = finish("Persimmon", (.68, .045, .007), .29)
gold = finish("Brass", (.88, .47, .14), .23, .88)
ink = finish("Oxblood", (.089, .009, .005))
stone = finish("Apricot", (.55, .24, .11))
drum("Stage", 80, -.55, .2, .03, stone)
drum("Dais", 1.58, -.225, .45, .05, stone)
drum("Vessel", .8, 1.04, 2.08, .19, ivory)
drum("Collar", .39, 2.15, .16, .025, gold)
drum("Cap", .58, 2.62, .8, .055, red)
for i in range(80):
    a = i * math.tau / 80
    drum("Flute", .019, 2.62, .70, .009, red,
         .576 * math.sin(a), -.576 * math.cos(a), 12)

for word, z, size, spacing in [("MIRA", 1.18, .326, .243), ("01", .73, .14, .11)]:
    for i, char in enumerate(word):
        a = (i - (len(word) - 1) / 2) * spacing / .8
        bpy.ops.object.text_add(location=(.803 * math.sin(a), -.803 * math.cos(a), z),
                                rotation=(math.pi / 2, 0, a))
        obj = bpy.context.object
        obj.name = "Print " + char
        obj.data.body = char
        obj.data.align_x = obj.data.align_y = "CENTER"
        obj.data.size = size
        obj.data.materials.append(ink)


def aim(obj, z):
    obj.rotation_euler = (Vector((0, 0, z)) - obj.location).to_track_quat("-Z", "Y").to_euler()


for name, pos, size, watts in [
    ("Window", (-4, -4, 6), 3.5, 700),
    ("Edge", (2, 3, 4), 2, 520),
    ("Bounce", (4, -3, 2), 4, 85),
]:
    bpy.ops.object.light_add(type="AREA", location=pos)
    lamp = bpy.context.object
    lamp.name = name
    lamp.data.energy, lamp.data.size = watts, size
    aim(lamp, 1.4)

bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
cam.data.lens = 58
cam.data.sensor_fit = "VERTICAL"
cam.data.sensor_height = 36
for start, end, first, last in [
    (1, 18, (-.65, 3.65, 3.55, 2.4), (.3, 3.45, 3.12, 2.34)),
    (19, 42, (.24, 4.1, 1.73, 1.07), (-.21, 7.75, 3.45, 1.5)),
    (43, 55, (-.13, 8.65, 3.1, 1.48), (0, 7.92, 2.75, 1.49)),
]:
    for f in range(start, end + 1):
        t = (f - start) / (end - start)
        t = t*t*(3 - 2*t)
        a, d, h, z = [x + (y-x)*t for x, y in zip(first, last)]
        cam.location = (d*math.sin(a), -d*math.cos(a), h)
        aim(cam, z)
        for path in ("location", "rotation_euler"):
            cam.keyframe_insert(data_path=path, frame=f)

if hasattr(r.image_settings, "media_type"):
    r.image_settings.media_type = "VIDEO"
r.image_settings.file_format = "FFMPEG"
r.ffmpeg.format = "MPEG4"
r.ffmpeg.codec = "H264"
r.ffmpeg.constant_rate_factor = "HIGH"
r.filepath = "//MIRA.mp4"
scene.frame_set(60)
bpy.ops.wm.save_as_mainfile(filepath=str(out / "MIRA.blend"))
bpy.ops.render.render(animation=True)
if not (out / "MIRA.mp4").is_file():
    raise RuntimeError("Check Blender's output path. MP4 missing.")
