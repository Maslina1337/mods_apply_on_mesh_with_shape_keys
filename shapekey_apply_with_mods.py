import bpy

lips_name = "mouth"
apply_all = False
mods_names = ["Mirror"]

lips_obj_og = bpy.data.objects.get(lips_name)
collection = lips_obj_og.users_collection[0]

init_show_viewport = {}
for mod in lips_obj_og.modifiers:
    init_show_viewport[mod.name] = mod.show_viewport

lips_objs_per_shape_key = []
for shape_key_name, shape_key in lips_obj_og.data.shape_keys.key_blocks.items():
    lips_obj = lips_obj_og.copy()
    lips_obj.data = lips_obj_og.data.copy()
    
    collection.objects.link(lips_obj)
    lips_obj.name = shape_key_name
    
    for shape_key_name_, shape_key_ in lips_obj.data.shape_keys.key_blocks.items():
        shape_key_.value = 0
        shape_key_.lock_shape = False

    lips_obj.data.shape_keys.key_blocks.get(shape_key_name).driver_remove("value", 0)
    lips_obj.data.shape_keys.key_blocks.get(shape_key_name).value = 1
    
    bpy.ops.object.select_all(action='DESELECT')
    lips_obj.select_set(True)
    bpy.context.view_layer.objects.active = lips_obj
    bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.shape_key_remove(all=True, apply_mix=True)

    if (apply_all):
        # Applying all mods
        while lips_obj.modifiers:
            mod = lips_obj.modifiers[0]
            bpy.ops.object.modifier_apply(modifier=mod.name)
    else:
        for mod in lips_obj.modifiers:
            mod.show_viewport = False
        for mod_name in mods_names:
            mod = lips_obj.modifiers.get(mod_name)
            bpy.ops.object.modifier_apply(modifier=mod.name)
    
    lips_objs_per_shape_key.append(lips_obj)

for lips_obj in lips_objs_per_shape_key[1:]:
    lips_obj.select_set(True)
    bpy.context.view_layer.objects.active = lips_obj

lips_obj = lips_objs_per_shape_key[0].copy()
lips_obj.data = lips_objs_per_shape_key[0].data.copy()
lips_obj.name = lips_obj_og.name + "_combined"

collection.objects.link(lips_obj)
lips_obj.select_set(True)
bpy.context.view_layer.objects.active = lips_obj

bpy.ops.object.join_shapes()

lips_obj.data.shape_keys.key_blocks.get('Basis').name = lips_objs_per_shape_key[0].name

for mod in lips_obj.modifiers:
    mod.show_viewport = init_show_viewport[mod.name]

for lips_obj_ in lips_objs_per_shape_key:
    collection.objects.unlink(lips_obj_)