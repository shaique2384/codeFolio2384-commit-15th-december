# A sculpture in time is the right frame for this—when a masonry wall breathes and ripples out of a field of wild grass, the tension between rigid geometry and living growth carries its own quiet drama.

import os
import bpy

ANIM_DIR = "/mnt/software/gh_Anim"
TARGET_OBJ_NAME = "wall_frame_0001"
MATERIAL_NAME = "BrickWall_Mat"
IMPORT_SCALE = 0.050
FORWARD_AXIS = "Y"
UP_AXIS = "Z"

# Keep manual Shader Editor, World sky, Camera, and Render settings intact
APPLY_RENDER_DEFAULTS = False
PRESERVE_EXISTING_MATERIAL = True
SAMPLES = 128
USE_DENOISE = True


def ensure_brick_material(name=MATERIAL_NAME):
  mat = bpy.data.materials.get(name)
  if mat is not None:
    if PRESERVE_EXISTING_MATERIAL:
      mat.use_nodes = True
      return mat

  if mat is None:
    mat = bpy.data.materials.new(name=name)
  mat.use_nodes = True

  nodes = mat.node_tree.nodes
  links = mat.node_tree.links
  if len(nodes) == 0:
    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (400, 0)
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (100, 0)
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

  return mat


def _find_frame_obj_path(frame_num):
  candidates = [
      os.path.join(ANIM_DIR, f"frame_{frame_num:04d}.obj"),
      os.path.join(ANIM_DIR, f"frame_{frame_num}.obj"),
  ]
  for path in candidates:
    if os.path.isfile(path):
      return path
  return None


def _apply_material_to_mesh(mesh, mat):
  if mesh is None or mat is None:
    return
  if len(mesh.materials) == 0:
    mesh.materials.append(mat)
  else:
    mesh.materials[0] = mat
  for poly in mesh.polygons:
    poly.material_index = 0


def _purge_orphan_meshes(keep_mesh):
  for m in list(bpy.data.meshes):
    if m != keep_mesh and m.users == 0:
      bpy.data.meshes.remove(m)


def apply_render_settings(scene):
  if not APPLY_RENDER_DEFAULTS:
    return
  scene.render.engine = "CYCLES"
  scene.cycles.device = "GPU"
  scene.cycles.samples = SAMPLES
  scene.cycles.use_denoising = USE_DENOISE
  try:
    scene.view_settings.view_transform = "AgX"
  except Exception:
    pass


def update_brick_frame(scene):
  obj = bpy.data.objects.get(TARGET_OBJ_NAME)
  if obj is None or obj.type != "MESH":
    return

  obj_path = _find_frame_obj_path(scene.frame_current)
  if obj_path is None:
    return

  expected_tag = f"gh_frame_{scene.frame_current:04d}"
  if obj.data and obj.data.get("gh_frame_tag") == expected_tag:
    return

  before_meshes = set(bpy.data.meshes)
  before_objects = set(bpy.data.objects)

  bpy.ops.wm.obj_import(
      filepath=obj_path,
      forward_axis=FORWARD_AXIS,
      up_axis=UP_AXIS,
      global_scale=IMPORT_SCALE,
      import_materials=False,
  )

  new_objects = [o for o in bpy.data.objects if o not in before_objects]
  new_meshes = [m for m in bpy.data.meshes if m not in before_meshes]

  temp_mesh_obj = next((o for o in new_objects if o.type == "MESH"), None)
  new_mesh = (
      temp_mesh_obj.data
      if temp_mesh_obj and temp_mesh_obj.data
      else (new_meshes[0] if new_meshes else None)
  )

  for o in new_objects:
    bpy.data.objects.remove(o, do_unlink=True)

  if new_mesh is None:
    return

  old_mesh = obj.data
  mat = ensure_brick_material(MATERIAL_NAME)
  _apply_material_to_mesh(new_mesh, mat)
  new_mesh["gh_frame_tag"] = expected_tag

  obj.data = new_mesh

  if old_mesh and old_mesh != new_mesh and old_mesh.users == 0:
    bpy.data.meshes.remove(old_mesh)
  _purge_orphan_meshes(new_mesh)


def register_handler():
  scene = bpy.context.scene
  ensure_brick_material(MATERIAL_NAME)
  apply_render_settings(scene)

  handlers = bpy.app.handlers.frame_change_pre
  for h in list(handlers):
    if getattr(h, "__name__", "") == "update_brick_frame":
      handlers.remove(h)
  handlers.append(update_brick_frame)
  update_brick_frame(scene)


register_handler()