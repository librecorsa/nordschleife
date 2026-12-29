"""
Puts the Nordschleife into Blender, forest and all.

Download these from the release page into one folder:
    nordschleife.glb  nordschleife-trees.glb  nordschleife-forest.csv.gz

Then either open Blender's Scripting tab, load this file, set FOLDER and press Run, or:
    blender --python tools/blender_import.py -- /path/to/the/folder

The 116,000 trees and bushes and the 78,000 tufts of grass are instances: one point cloud per kind, drawn by a small geometry
nodes setup, so they cost little memory. TREE_LEVEL picks how detailed they are.
"""
import csv
import gzip
import os
import sys

import bpy
from mathutils import Matrix, Quaternion

FOLDER = ""        # where the three files are
TREE_LEVEL = 1     # 0 is the most detailed, 3 the simplest
GRASS = True

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
folder = os.path.expanduser(args[0] if args else FOLDER)
AXES = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))    # glTF is y up, Blender z up


def take(name):
    """Imports a GLB and gives back what came in"""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(folder, name))
    return [o for o in bpy.data.objects if o not in before]


def group(name, model):
    """Geometry nodes: the model on every point, with the point's own turn and size"""
    g = bpy.data.node_groups.new(name, "GeometryNodeTree")
    g.interface.new_socket("Points", in_out="INPUT", socket_type="NodeSocketGeometry")
    g.interface.new_socket("Out", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    new, link = g.nodes.new, g.links.new
    start, end = new("NodeGroupInput"), new("NodeGroupOutput")
    tree, on = new("GeometryNodeObjectInfo"), new("GeometryNodeInstanceOnPoints")
    turn, size = new("GeometryNodeInputNamedAttribute"), new("GeometryNodeInputNamedAttribute")
    turn.data_type, size.data_type = "QUATERNION", "FLOAT_VECTOR"
    turn.inputs["Name"].default_value, size.inputs["Name"].default_value = "turn", "size"
    tree.inputs["Object"].default_value, tree.inputs["As Instance"].default_value = model, True
    link(start.outputs["Points"], on.inputs["Points"])
    link(tree.outputs["Geometry"], on.inputs["Instance"])
    link(next(s for s in turn.outputs if s.enabled), on.inputs["Rotation"])
    link(next(s for s in size.outputs if s.enabled), on.inputs["Scale"])
    link(on.outputs["Instances"], end.inputs["Out"])
    return g


def tinted(material):
    """Every tree and tuft has its own shade: multiplies the material's colour by it"""
    n, link = material.node_tree.nodes, material.node_tree.links
    base = next(x for x in n if x.type == "BSDF_PRINCIPLED").inputs["Base Color"]
    if not base.is_linked:
        return
    source = base.links[0].from_socket
    shade, times = n.new("ShaderNodeAttribute"), n.new("ShaderNodeVectorMath")
    shade.attribute_type, shade.attribute_name, times.operation = "INSTANCER", "tint", "MULTIPLY"
    link.new(source, times.inputs[0])
    link.new(shade.outputs["Vector"], times.inputs[1])
    link.new(times.outputs[0], base)


take("nordschleife.glb")

kit = {}
trees = bpy.data.collections.new("Tree kit")
bpy.context.scene.collection.children.link(trees)
for o in take("nordschleife-trees.glb"):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    trees.objects.link(o)
    if o.type == "MESH":
        kit[o.name] = o
        o.parent = None
        o.matrix_world = Matrix()
bpy.context.view_layer.layer_collection.children[trees.name].exclude = True
for material in {s.material for o in kit.values() for s in o.material_slots if s.material}:
    tinted(material)

rows = {}
with gzip.open(os.path.join(folder, "nordschleife-forest.csv.gz"), "rt") as f:
    for r in csv.DictReader(f):
        rows.setdefault(r["kind"], []).append(r)

forest = bpy.data.collections.new("Forest")
bpy.context.scene.collection.children.link(forest)
for kind, places in rows.items():
    if kind in ("grass", "bank") and not GRASS:
        continue
    tree = kit.get(f"{kind}_LOD{TREE_LEVEL}") or kit.get(f"{kind}{min(TREE_LEVEL, 2)}") or kit.get(kind)
    at, turn, size, tint = [], [], [], []
    for r in places:
        x, y, z = float(r["x"]), float(r["y"]), float(r["z"])
        at += (x, -z, y)
        q = AXES @ Quaternion([float(r[k]) for k in ("qw", "qx", "qy", "qz")]).to_matrix() @ AXES.transposed()
        turn += tuple(q.to_quaternion())
        size += (float(r["sx"]), float(r["sz"]), float(r["sy"]))
        tint += (float(r["tint_r"]), float(r["tint_g"]), float(r["tint_b"]))
    mesh = bpy.data.meshes.new(f"forest_{kind}")
    mesh.vertices.add(len(places))
    mesh.vertices.foreach_set("co", at)
    mesh.attributes.new("turn", "QUATERNION", "POINT").data.foreach_set("value", turn)
    mesh.attributes.new("size", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", size)
    mesh.attributes.new("tint", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", tint)
    o = bpy.data.objects.new(f"forest_{kind}", mesh)
    forest.objects.link(o)
    o.modifiers.new("Forest", "NODES").node_group = group(f"forest_{kind}", tree)
    print(f"{kind}: {len(places)} from {tree.name}")
