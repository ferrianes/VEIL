import os

def create_level_file(lvl_num, is_boss=False, custom_elements=""):
    real_tex = "res://assets/environments/real_tiles.png"
    veil_tex = "res://assets/environments/veil_tiles.png"
    bg_rf = "res://assets/environments/real_bg_far.png"
    bg_rm = "res://assets/environments/real_bg_mid.png"
    bg_vf = "res://assets/environments/veil_bg_far.png"
    bg_vm = "res://assets/environments/veil_bg_mid.png"

    # Base scene template
    tscn = f"""[gd_scene load_steps=18 format=3 uid="uid://c6lvl00{lvl_num}"]

[ext_resource type="Script" path="res://scripts/levels/level_base.gd" id="1_base"]
[ext_resource type="PackedScene" path="res://scenes/player/player.tscn" id="2_player"]
[ext_resource type="Script" path="res://scripts/camera_controller.gd" id="3_cam"]
[ext_resource type="PackedScene" path="res://scenes/ui/touch_controls.tscn" id="4_tc"]
[ext_resource type="PackedScene" path="res://scenes/ui/hud.tscn" id="5_hud"]
[ext_resource type="PackedScene" path="res://scenes/ui/pause_menu.tscn" id="6_pm"]
[ext_resource type="Texture2D" path="{bg_rf}" id="7_rf"]
[ext_resource type="Texture2D" path="{bg_rm}" id="8_rm"]
[ext_resource type="Texture2D" path="{bg_vf}" id="9_vf"]
[ext_resource type="Texture2D" path="{bg_vm}" id="10_vm"]
[ext_resource type="Script" path="res://scripts/objects/dimension_object.gd" id="11_do"]
[ext_resource type="Texture2D" path="{real_tex}" id="12_rt"]
[ext_resource type="Texture2D" path="{veil_tex}" id="13_vt"]
[ext_resource type="PackedScene" path="res://scenes/objects/checkpoint.tscn" id="14_cp"]
[ext_resource type="PackedScene" path="res://scenes/objects/hazard_spikes.tscn" id="15_hz"]
[ext_resource type="PackedScene" path="res://scenes/objects/portal_goal.tscn" id="16_pt"]
[ext_resource type="PackedScene" path="res://scenes/enemies/stalker.tscn" id="17_st"]
[ext_resource type="PackedScene" path="res://scenes/enemies/wisp.tscn" id="18_ws"]
[ext_resource type="PackedScene" path="res://scenes/enemies/guardian.tscn" id="19_gd"]
[ext_resource type="PackedScene" path="res://scenes/bosses/warden.tscn" id="20_wb"]

[sub_resource type="RectangleShape2D" id="Rect_plat_lg"]
size = Vector2(240, 24)

[sub_resource type="RectangleShape2D" id="Rect_plat_md"]
size = Vector2(120, 24)

[sub_resource type="RectangleShape2D" id="Rect_plat_sm"]
size = Vector2(64, 20)

[node name="Level0{lvl_num}" type="Node2D"]
script = ExtResource("1_base")
level_number = {lvl_num}
is_boss_level = {"true" if is_boss else "false"}

[node name="ParallaxBackground" type="ParallaxBackground" parent="."]

[node name="RealLayer" type="ParallaxLayer" parent="ParallaxBackground"]
motion_scale = Vector2(0.2, 0.2)
motion_mirroring = Vector2(640, 0)

[node name="BGFar" type="Sprite2D" parent="ParallaxBackground/RealLayer"]
position = Vector2(320, 180)
texture = ExtResource("7_rf")

[node name="BGMid" type="Sprite2D" parent="ParallaxBackground/RealLayer"]
position = Vector2(320, 180)
texture = ExtResource("8_rm")

[node name="VeilLayer" type="ParallaxLayer" parent="ParallaxBackground"]
modulate = Color(1, 1, 1, 0)
motion_scale = Vector2(0.2, 0.2)
motion_mirroring = Vector2(640, 0)

[node name="BGFar" type="Sprite2D" parent="ParallaxBackground/VeilLayer"]
position = Vector2(320, 180)
texture = ExtResource("9_vf")

[node name="BGMid" type="Sprite2D" parent="ParallaxBackground/VeilLayer"]
position = Vector2(320, 180)
texture = ExtResource("10_vm")

{custom_elements}

[node name="Player" parent="." instance=ExtResource("2_player")]
position = Vector2(60, 260)

[node name="CameraController" type="Camera2D" parent="."]
position = Vector2(60, 260)
limit_left = 0
limit_top = 0
limit_right = 1600
limit_bottom = 400
script = ExtResource("3_cam")

[node name="TouchControls" parent="." instance=ExtResource("4_tc")]

[node name="HUD" parent="." instance=ExtResource("5_hud")]

[node name="PauseMenu" parent="." instance=ExtResource("6_pm")]
"""
    path = f"/home/ferrianes/Code/VEIL/scenes/levels/level_0{lvl_num}.tscn"
    with open(path, "w") as f:
        f.write(tscn.strip())
    print(f"Saved level_0{lvl_num}.tscn")

def gen_all_levels():
    # Helper to generate platform nodes
    def make_platform(name, x, y, size_type, dim=None):
        shape_name = f"Rect_plat_{size_type}"
        tex_id = "12_rt" if dim != 1 else "13_vt"
        dim_script = 'script = ExtResource("11_do")\n' if dim is not None else ''
        dim_prop = f'bound_dimension = {dim}\n' if dim is not None else ''
        return f"""
[node name="{name}" type="StaticBody2D" parent="World"]
position = Vector2({x}, {y})
collision_layer = {2 if dim == 0 else (4 if dim == 1 else 1)}
collision_mask = 1
{dim_script}{dim_prop}
[node name="Sprite2D" type="Sprite2D" parent="World/{name}"]
texture = ExtResource("{tex_id}")
region_enabled = true
region_rect = Rect2(0, 0, {240 if size_type == 'lg' else (120 if size_type == 'md' else 64)}, 24)

[node name="CollisionShape2D" type="CollisionShape2D" parent="World/{name}"]
shape = SubResource("{shape_name}")
"""

    # Level 1: Awakening (Tutorial, Real World jumping & flow)
    lvl1_nodes = """
[node name="World" type="Node2D" parent="."]

""" + make_platform("Plat_Start", 100, 300, "lg") \
  + make_platform("Plat_2", 280, 270, "md") \
  + make_platform("Plat_3", 440, 240, "md") \
  + make_platform("Plat_4", 620, 210, "md") \
  + make_platform("Plat_Mid", 820, 260, "lg") \
  + make_platform("Plat_6", 1040, 230, "md") \
  + make_platform("Plat_7", 1220, 200, "md") \
  + make_platform("Plat_End", 1420, 250, "lg") + """

[node name="Checkpoint" parent="." instance=ExtResource("14_cp")]
position = Vector2(800, 248)

[node name="PortalGoal" parent="." instance=ExtResource("16_pt")]
position = Vector2(1480, 238)

[node name="Stalker" parent="." instance=ExtResource("17_st")]
position = Vector2(440, 228)
"""
    create_level_file(1, False, lvl1_nodes)

    # Level 2: The Veil (Dimension Switching introduction)
    lvl2_nodes = """
[node name="World" type="Node2D" parent="."]

""" + make_platform("Plat_Start", 100, 300, "lg") \
  + make_platform("Real_Plat_1", 280, 280, "md", dim=0) \
  + make_platform("Veil_Bridge_1", 430, 250, "md", dim=1) \
  + make_platform("Real_Plat_2", 580, 230, "md", dim=0) \
  + make_platform("Veil_Bridge_2", 740, 210, "md", dim=1) \
  + make_platform("Plat_Mid", 920, 250, "lg") \
  + make_platform("Real_Plat_3", 1120, 240, "md", dim=0) \
  + make_platform("Veil_Bridge_3", 1280, 210, "md", dim=1) \
  + make_platform("Plat_End", 1460, 250, "lg") + """

[node name="Checkpoint" parent="." instance=ExtResource("14_cp")]
position = Vector2(920, 238)

[node name="PortalGoal" parent="." instance=ExtResource("16_pt")]
position = Vector2(1500, 238)

[node name="Stalker" parent="." instance=ExtResource("17_st")]
position = Vector2(280, 268)

[node name="Wisp" parent="." instance=ExtResource("18_ws")]
position = Vector2(740, 160)
"""
    create_level_file(2, False, lvl2_nodes)

    # Level 3: Fracture (Dimension-specific hazards & moving jumps)
    lvl3_nodes = """
[node name="World" type="Node2D" parent="."]

""" + make_platform("Plat_Start", 100, 300, "lg") \
  + make_platform("Veil_Plat_1", 270, 260, "sm", dim=1) \
  + make_platform("Real_Plat_1", 380, 230, "sm", dim=0) \
  + make_platform("Veil_Plat_2", 490, 200, "sm", dim=1) \
  + make_platform("Real_Plat_2", 600, 240, "md", dim=0) \
  + make_platform("Plat_Mid", 800, 270, "lg") \
  + make_platform("Real_Plat_3", 1020, 240, "sm", dim=0) \
  + make_platform("Veil_Plat_3", 1140, 200, "sm", dim=1) \
  + make_platform("Real_Plat_4", 1260, 170, "sm", dim=0) \
  + make_platform("Plat_End", 1460, 230, "lg") + """

[node name="Spikes_1" parent="." instance=ExtResource("15_hz")]
position = Vector2(600, 228)

[node name="Checkpoint" parent="." instance=ExtResource("14_cp")]
position = Vector2(800, 258)

[node name="PortalGoal" parent="." instance=ExtResource("16_pt")]
position = Vector2(1500, 218)

[node name="Guardian" parent="." instance=ExtResource("19_gd")]
position = Vector2(800, 258)

[node name="Wisp" parent="." instance=ExtResource("18_ws")]
position = Vector2(1140, 150)
"""
    create_level_file(3, False, lvl3_nodes)

    # Level 4: Echoes (Fast Dimension Parkour & Multi-Enemy Gauntlet)
    lvl4_nodes = """
[node name="World" type="Node2D" parent="."]

""" + make_platform("Plat_Start", 100, 300, "lg") \
  + make_platform("Real_Plat_1", 280, 270, "sm", dim=0) \
  + make_platform("Veil_Plat_1", 390, 230, "sm", dim=1) \
  + make_platform("Real_Plat_2", 500, 190, "sm", dim=0) \
  + make_platform("Veil_Plat_2", 620, 240, "md", dim=1) \
  + make_platform("Plat_Mid", 840, 270, "lg") \
  + make_platform("Real_Plat_3", 1060, 230, "sm", dim=0) \
  + make_platform("Veil_Plat_3", 1180, 190, "sm", dim=1) \
  + make_platform("Real_Plat_4", 1300, 230, "sm", dim=0) \
  + make_platform("Plat_End", 1480, 270, "lg") + """

[node name="Spikes_Mid" parent="." instance=ExtResource("15_hz")]
position = Vector2(840, 258)

[node name="Checkpoint" parent="." instance=ExtResource("14_cp")]
position = Vector2(800, 258)

[node name="PortalGoal" parent="." instance=ExtResource("16_pt")]
position = Vector2(1520, 258)

[node name="Stalker" parent="." instance=ExtResource("17_st")]
position = Vector2(280, 258)

[node name="Wisp" parent="." instance=ExtResource("18_ws")]
position = Vector2(620, 180)

[node name="Guardian" parent="." instance=ExtResource("19_gd")]
position = Vector2(880, 258)
"""
    create_level_file(4, False, lvl4_nodes)

    # Level 5: The Warden (Boss Arena)
    lvl5_nodes = """
[node name="World" type="Node2D" parent="."]

""" + make_platform("Arena_Floor", 320, 300, "lg") \
  + make_platform("Arena_Floor_L", 100, 300, "lg") \
  + make_platform("Arena_Floor_R", 540, 300, "lg") \
  + make_platform("Real_Perch_L", 160, 240, "md", dim=0) \
  + make_platform("Veil_Perch_R", 480, 240, "md", dim=1) \
  + make_platform("Mid_Perch", 320, 210, "md") + """

[node name="Warden" parent="." instance=ExtResource("20_wb")]
position = Vector2(460, 260)
"""
    create_level_file(5, True, lvl5_nodes)

if __name__ == "__main__":
    gen_all_levels()
