"""Group the optional items so one switch controls both living spaces."""
import bpy
s=bpy.context.scene
root=s.collection
name='Listing furniture and curtains'
parent=bpy.data.collections.get(name)
if parent is None:
 parent=bpy.data.collections.new(name)
 root.children.link(parent)
 for c in list(root.children):
  if c.name.startswith('Option |'):
   parent.children.link(c);root.children.unlink(c)
for o in bpy.data.collections['L | Distant view'].objects:
 o.display_type='WIRE'
 o.hide_select=True
if __name__=='__main__' and 'organize' in __import__('sys').argv:
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
