bl_info = {
    "name" : "3D Asset Checker",
    "author" : "Park",
    "version" : (1,0),
    "blender" : (4,0,0),
    "category" : "3D view",
}

import bpy

DEFAULT_NAMES = [
    "Plane",
    "Cube",
    "Circle",
    "UV Sphere",
    "Ico Sphere",
    "Cylinder",
    "Cone",
    "Torus",
    "Grid",
    "Suzanne",
]

def check_object(obj): #รับ object เข้ามา 1 ตัว

    issues = [] #เก็บปัญหาของ Object นั้น

    if  obj.name in DEFAULT_NAMES: #check naming
        issues.append("WARNING: Default Object Name")

    if obj.type == "MESH": #check material
        if len(obj.data.materials) == 0:
            issues.append("WARNING: Missing Material")

    if obj.type == "MESH": #check scale
        if (not all(abs(value - 1.0) < 0.0001 for value in obj.scale)):
            
            issues.append("WARNING: Non-default Scale")

    polygons = 0 #เก็บจำนวน polygons

    if obj.type == "MESH":
         polygons = len(obj.data.polygons)

    return {  #ส่งข้อมูลกลับไปให้ Operator นำไปใช้ต่อ
    "name": obj.name,
    "polygons": polygons,
    "issues": issues
    }

class ASSET_OT_check(bpy.types.Operator):                #operator นี้มีหน้าที่ ตรวจสอบ Naming,Material,Scale,นับ Polygon,สร้าง Report

    bl_idname = "asset.check"
    bl_label = "Check Asset"

    def execute(self, context):

        all_issues = []

        selected_objects = context.selected_objects

        if not selected_objects:

            self.report({'WARNING'},"No object selected")
            context.scene.total_issues = 0
            context.scene.total_polygons = 0
            context.scene.total_objects = 0
            context.scene.all_issues = ""
            
            return {'CANCELLED'}

        total_issues = 0
        total_polygons = 0

        for obj in selected_objects:

            result = check_object(obj)

            for issue in result["issues"]:
                all_issues.append(f"{result['name']}: {issue}")

            total_issues += len(result["issues"])
            total_polygons += result["polygons"]

        total_objects = len(selected_objects)

        context.scene.total_issues = total_issues
        context.scene.total_polygons = total_polygons
        context.scene.total_objects = total_objects
        context.scene.all_issues = "\n".join(all_issues)

        self.report({'INFO'}, f"Checked {len(selected_objects)} objects. Issues: {total_issues}")
        
        return {'FINISHED'}

class ASSET_OT_apply_scale(bpy.types.Operator):         #operator นี้มีหน้าที่ รับ Object ที่ต้องการ Apply scale,Apply scale,แจ้งผลการทำงาน

    bl_idname = "asset.apply_scale"
    bl_label = "Asset Scale"

    def execute(self,context):

        if context.mode != 'OBJECT':
            self.report({'WARNING'}, "Please switch to Object Mode")

            return {'CANCELLED'}

        # เก็บ selection และ Active object ค่าเดิมไว้
        selected_objects = list(context.selected_objects) 
        active_object = context.view_layer.objects.active

        # กรองเฉพาะ Mesh
        mesh_objects = [obj for obj in selected_objects if obj.type == "MESH"]

        if not mesh_objects:
            self.report({'WARNING'}, "No Mesh Object Selected")

            return {'CANCELLED'}

        for obj in mesh_objects:

                bpy.ops.object.select_all(action='DESELECT')

                obj.select_set(True)
                context.view_layer.objects.active = obj
                
                bpy.ops.object.transform_apply(
                    location = False,
                    rotation = False,
                    scale = True
                )

        # คืนค่า selection เดิม
        bpy.ops.object.select_all(action='DESELECT')

        for obj in selected_objects:
            obj.select_set(True)

        # คืนค่า active_object เดิม
        if active_object is not None:
            context.view_layer.objects.active = active_object

        self.report({'INFO'}, f"Applied Scale to {len(mesh_objects)} objects")

        return {'FINISHED'}

class ASSET_PT_panel(bpy.types.Panel):

    bl_label = "3D Asset Checker"
    bl_idname = "ASSET_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Asset Checker"

    def draw(self,context):

        layout = self.layout
        layout.label(text="Asset Validation Tool")
        layout.operator("asset.check")
        layout.label(text=f"Total Issues: {context.scene.total_issues}")
        layout.label(text=f"Total Polygons: {context.scene.total_polygons}")
        layout.label(text=f"Total Objects: {context.scene.total_objects}")
        layout.label(text="All Issues:") # การใช้ layout.label() แสดง String ยาว ๆ ไม่เหมาะกับรายงานหลายบรรทัด
        layout.operator("asset.apply_scale")

        # วิธีนี้จะทำให้แต่ละปัญหาแสดงแยกกันใน Panel

        if context.scene.all_issues:
            for issue in context.scene.all_issues.split("\n"):
                layout.label(text=issue)

        else:
            layout.label(text="No Issues Found")
    
classes = (
    ASSET_OT_check,
    ASSET_OT_apply_scale,
    ASSET_PT_panel,
)

def register():

    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.total_issues = bpy.props.IntProperty(default=0)
    bpy.types.Scene.total_polygons = bpy.props.IntProperty(default=0)
    bpy.types.Scene.total_objects = bpy.props.IntProperty(default=0)
    bpy.types.Scene.all_issues = bpy.props.StringProperty(default="")

def unregister():

    del bpy.types.Scene.total_issues
    del bpy.types.Scene.total_polygons
    del bpy.types.Scene.total_objects 
    del bpy.types.Scene.all_issues

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()