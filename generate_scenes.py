import os

def gen_player_tscn():
    content = """[gd_scene load_steps=12 format=3 uid="uid://c6player001"]

[ext_resource type="Script" path="res://scripts/entities/player.gd" id="1_player"]
[ext_resource type="Texture2D" path="res://assets/characters/player_sheet.png" id="2_sheet"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_p"]
radius = 5.0
height = 20.0

[sub_resource type="RectangleShape2D" id="RectangleShape2D_atk"]
size = Vector2(34, 24)

[sub_resource type="Animation" id="Animation_idle"]
resource_name = "idle"
length = 0.8
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.2, 0.4, 0.6),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [0, 1, 2, 3]
}

[sub_resource type="Animation" id="Animation_run"]
resource_name = "run"
length = 0.6
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.1, 0.2, 0.3, 0.4, 0.5),
"transitions": PackedFloat32Array(1, 1, 1, 1, 1, 1),
"update": 1,
"values": [8, 9, 10, 11, 12, 13]
}

[sub_resource type="Animation" id="Animation_jump"]
resource_name = "jump"
length = 0.2
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0),
"transitions": PackedFloat32Array(1),
"update": 1,
"values": [16]
}

[sub_resource type="Animation" id="Animation_jump_peak"]
resource_name = "jump_peak"
length = 0.2
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0),
"transitions": PackedFloat32Array(1),
"update": 1,
"values": [17]
}

[sub_resource type="Animation" id="Animation_fall"]
resource_name = "fall"
length = 0.2
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0),
"transitions": PackedFloat32Array(1),
"update": 1,
"values": [18]
}

[sub_resource type="Animation" id="Animation_attack"]
resource_name = "attack"
length = 0.25
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.06, 0.12, 0.18),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [24, 25, 26, 27]
}
tracks/1/type = "method"
tracks/1/imported = false
tracks/1/enabled = true
tracks/1/path = NodePath(".")
tracks/1/interp = 1
tracks/1/loop_wrap = true
tracks/1/keys = {
"times": PackedFloat32Array(0.25),
"transitions": PackedFloat32Array(1),
"values": [{
"args": [],
"method": &"_on_attack_finished"
}]
}

[sub_resource type="Animation" id="Animation_death"]
resource_name = "death"
length = 0.6
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.15, 0.3, 0.45),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [32, 33, 34, 35]
}

[sub_resource type="AnimationLibrary" id="AnimationLibrary_p"]
_data = {
"attack": SubResource("Animation_attack"),
"death": SubResource("Animation_death"),
"fall": SubResource("Animation_fall"),
"idle": SubResource("Animation_idle"),
"jump": SubResource("Animation_jump"),
"jump_peak": SubResource("Animation_jump_peak"),
"run": SubResource("Animation_run")
}

[node name="Player" type="CharacterBody2D" groups=["player"]]
collision_layer = 1
collision_mask = 7
script = ExtResource("1_player")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -16)
texture = ExtResource("2_sheet")
hframes = 8
vframes = 6

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -10)
shape = SubResource("CapsuleShape2D_p")

[node name="AttackArea" type="Area2D" parent="."]
position = Vector2(0, -12)
collision_layer = 16
collision_mask = 8

[node name="CollisionShape2D" type="CollisionShape2D" parent="AttackArea"]
position = Vector2(12, 0)
shape = SubResource("RectangleShape2D_atk")
disabled = true

[node name="DustParticles" type="CPUParticles2D" parent="."]
emitting = false
amount = 6
lifetime = 0.3
one_shot = true
explosiveness = 0.8
direction = Vector2(0, -1)
spread = 60.0
gravity = Vector2(0, 20)
initial_velocity_min = 20.0
initial_velocity_max = 35.0
scale_amount_min = 1.5
scale_amount_max = 3.0
color = Color(0.7, 0.8, 0.75, 0.7)

[node name="AnimationPlayer" type="AnimationPlayer" parent="."]
libraries = {
"": SubResource("AnimationLibrary_p")
}

[connection signal="body_entered" from="AttackArea" to="." method="_on_attack_area_body_entered"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/player/player.tscn", "w") as f:
        f.write(content.strip())
    print("Saved player.tscn")

def gen_enemies_tscn():
    # 1. Stalker
    stalker = """[gd_scene load_steps=9 format=3 uid="uid://c6stalker001"]

[ext_resource type="Script" path="res://scripts/entities/stalker.gd" id="1_st"]
[ext_resource type="Texture2D" path="res://assets/enemies/stalker_sheet.png" id="2_st_tex"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_st"]
radius = 7.0
height = 16.0

[sub_resource type="CircleShape2D" id="CircleShape2D_hit"]
radius = 9.0

[sub_resource type="Animation" id="Animation_idle"]
resource_name = "idle"
length = 0.8
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.2, 0.4, 0.6),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [0, 1, 2, 3]
}

[sub_resource type="Animation" id="Animation_run"]
resource_name = "run"
length = 0.5
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.12, 0.25, 0.37),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [4, 5, 6, 7]
}

[sub_resource type="Animation" id="Animation_death"]
resource_name = "death"
length = 0.4
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.1, 0.2, 0.3),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [12, 13, 14, 15]
}

[sub_resource type="AnimationLibrary" id="AnimationLibrary_st"]
_data = {
"death": SubResource("Animation_death"),
"idle": SubResource("Animation_idle"),
"run": SubResource("Animation_run")
}

[node name="Stalker" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 8
collision_mask = 7
script = ExtResource("1_st")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -16)
texture = ExtResource("2_st_tex")
hframes = 4
vframes = 4

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -8)
rotation = 1.5708
shape = SubResource("CapsuleShape2D_st")

[node name="Hitbox" type="Area2D" parent="."]
position = Vector2(0, -8)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hitbox"]
shape = SubResource("CircleShape2D_hit")

[node name="AnimationPlayer" type="AnimationPlayer" parent="."]
libraries = {
"": SubResource("AnimationLibrary_st")
}

[connection signal="body_entered" from="Hitbox" to="." method="_on_hitbox_body_entered"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/enemies/stalker.tscn", "w") as f:
        f.write(stalker.strip())

    # 2. Wisp
    wisp = """[gd_scene load_steps=8 format=3 uid="uid://c6wisp001"]

[ext_resource type="Script" path="res://scripts/entities/wisp.gd" id="1_w"]
[ext_resource type="Texture2D" path="res://assets/enemies/wisp_sheet.png" id="2_w_tex"]

[sub_resource type="CircleShape2D" id="CircleShape2D_w"]
radius = 8.0

[sub_resource type="Animation" id="Animation_hover"]
resource_name = "hover"
length = 0.6
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.15, 0.3, 0.45),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [0, 1, 2, 3]
}

[sub_resource type="Animation" id="Animation_dissipate"]
resource_name = "dissipate"
length = 0.4
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.1, 0.2, 0.3),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [12, 13, 14, 15]
}

[sub_resource type="AnimationLibrary" id="AnimationLibrary_w"]
_data = {
"dissipate": SubResource("Animation_dissipate"),
"hover": SubResource("Animation_hover")
}

[node name="Wisp" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 8
collision_mask = 0
script = ExtResource("1_w")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("2_w_tex")
hframes = 4
vframes = 4

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = SubResource("CircleShape2D_w")

[node name="Hitbox" type="Area2D" parent="."]
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hitbox"]
shape = SubResource("CircleShape2D_w")

[node name="AnimationPlayer" type="AnimationPlayer" parent="."]
libraries = {
"": SubResource("AnimationLibrary_w")
}

[connection signal="body_entered" from="Hitbox" to="." method="_on_hitbox_body_entered"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/enemies/wisp.tscn", "w") as f:
        f.write(wisp.strip())

    # 3. Guardian
    guardian = """[gd_scene load_steps=10 format=3 uid="uid://c6guardian001"]

[ext_resource type="Script" path="res://scripts/entities/guardian.gd" id="1_g"]
[ext_resource type="Texture2D" path="res://assets/enemies/guardian_sheet.png" id="2_g_tex"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_g"]
size = Vector2(24, 36)

[sub_resource type="RectangleShape2D" id="RectangleShape2D_slam"]
size = Vector2(38, 20)

[sub_resource type="Animation" id="Animation_idle"]
resource_name = "idle"
length = 0.8
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.2, 0.4, 0.6),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [0, 1, 2, 3]
}

[sub_resource type="Animation" id="Animation_walk"]
resource_name = "walk"
length = 0.8
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.2, 0.4, 0.6),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [4, 5, 6, 7]
}

[sub_resource type="Animation" id="Animation_slam"]
resource_name = "slam"
length = 1.0
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.3, 0.6, 0.8),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [8, 9, 10, 11]
}
tracks/1/type = "method"
tracks/1/imported = false
tracks/1/enabled = true
tracks/1/path = NodePath(".")
tracks/1/interp = 1
tracks/1/loop_wrap = true
tracks/1/keys = {
"times": PackedFloat32Array(0.6, 1.0),
"transitions": PackedFloat32Array(1, 1),
"values": [{
"args": [],
"method": &"_trigger_slam_impact"
}, {
"args": [],
"method": &"_finish_slam"
}]
}

[sub_resource type="Animation" id="Animation_break"]
resource_name = "break"
length = 0.5
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.12, 0.25, 0.37),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [12, 13, 14, 15]
}

[sub_resource type="AnimationLibrary" id="AnimationLibrary_g"]
_data = {
"break": SubResource("Animation_break"),
"idle": SubResource("Animation_idle"),
"slam": SubResource("Animation_slam"),
"walk": SubResource("Animation_walk")
}

[node name="Guardian" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 8
collision_mask = 7
script = ExtResource("1_g")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -24)
texture = ExtResource("2_g_tex")
hframes = 4
vframes = 4

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -18)
shape = SubResource("RectangleShape2D_g")

[node name="Hitbox" type="Area2D" parent="."]
position = Vector2(0, -18)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hitbox"]
shape = SubResource("RectangleShape2D_g")

[node name="SlamHitbox" type="Area2D" parent="."]
position = Vector2(20, -10)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="SlamHitbox"]
shape = SubResource("RectangleShape2D_slam")

[node name="AnimationPlayer" type="AnimationPlayer" parent="."]
libraries = {
"": SubResource("AnimationLibrary_g")
}

[connection signal="body_entered" from="Hitbox" to="." method="_on_hitbox_body_entered"]
[connection signal="body_entered" from="SlamHitbox" to="." method="_on_slam_hitbox_body_entered"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/enemies/guardian.tscn", "w") as f:
        f.write(guardian.strip())

    # 4. Boss Warden
    warden = """[gd_scene load_steps=11 format=3 uid="uid://c6warden001"]

[ext_resource type="Script" path="res://scripts/entities/warden_boss.gd" id="1_wb"]
[ext_resource type="Texture2D" path="res://assets/bosses/warden_sheet.png" id="2_wb_tex"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_wb"]
radius = 16.0
height = 48.0

[sub_resource type="RectangleShape2D" id="RectangleShape2D_slash"]
size = Vector2(40, 48)

[sub_resource type="RectangleShape2D" id="RectangleShape2D_beam"]
size = Vector2(160, 24)

[sub_resource type="Animation" id="Animation_idle"]
resource_name = "idle"
length = 0.8
loop_mode = 1
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.2, 0.4, 0.6),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [0, 1, 2, 3]
}

[sub_resource type="Animation" id="Animation_slash"]
resource_name = "slash"
length = 0.6
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.15, 0.3, 0.45),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [4, 5, 6, 7]
}

[sub_resource type="Animation" id="Animation_dual_beam"]
resource_name = "dual_beam"
length = 1.2
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.3, 0.6, 0.9),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [8, 9, 10, 11]
}

[sub_resource type="Animation" id="Animation_defeat"]
resource_name = "defeat"
length = 1.0
tracks/0/type = "value"
tracks/0/imported = false
tracks/0/enabled = true
tracks/0/path = NodePath("Sprite2D:frame")
tracks/0/interp = 1
tracks/0/loop_wrap = true
tracks/0/keys = {
"times": PackedFloat32Array(0, 0.25, 0.5, 0.75),
"transitions": PackedFloat32Array(1, 1, 1, 1),
"update": 1,
"values": [12, 13, 14, 15]
}

[sub_resource type="AnimationLibrary" id="AnimationLibrary_wb"]
_data = {
"defeat": SubResource("Animation_defeat"),
"dual_beam": SubResource("Animation_dual_beam"),
"idle": SubResource("Animation_idle"),
"slash": SubResource("Animation_slash")
}

[node name="Warden" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 8
collision_mask = 0
script = ExtResource("1_wb")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -32)
texture = ExtResource("2_wb_tex")
hframes = 4
vframes = 4

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -24)
shape = SubResource("CapsuleShape2D_wb")

[node name="Hitbox" type="Area2D" parent="."]
position = Vector2(0, -24)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hitbox"]
shape = SubResource("CapsuleShape2D_wb")

[node name="SlashHitbox" type="Area2D" parent="."]
position = Vector2(0, -24)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="SlashHitbox"]
shape = SubResource("RectangleShape2D_slash")

[node name="BeamLeftHitbox" type="Area2D" parent="."]
position = Vector2(-80, -24)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="BeamLeftHitbox"]
shape = SubResource("RectangleShape2D_beam")

[node name="BeamRightHitbox" type="Area2D" parent="."]
position = Vector2(80, -24)
collision_layer = 8
collision_mask = 1

[node name="CollisionShape2D" type="CollisionShape2D" parent="BeamRightHitbox"]
shape = SubResource("RectangleShape2D_beam")

[node name="AnimationPlayer" type="AnimationPlayer" parent="."]
libraries = {
"": SubResource("AnimationLibrary_wb")
}

[connection signal="body_entered" from="Hitbox" to="." method="_on_hitbox_body_entered"]
[connection signal="body_entered" from="SlashHitbox" to="." method="_on_slash_hitbox_body_entered"]
[connection signal="body_entered" from="BeamLeftHitbox" to="." method="_on_beam_body_entered"]
[connection signal="body_entered" from="BeamRightHitbox" to="." method="_on_beam_body_entered"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/bosses/warden.tscn", "w") as f:
        f.write(warden.strip())

    print("Saved all enemy and boss scenes")

def gen_props_tscn():
    # Checkpoint
    checkpoint = """[gd_scene load_steps=5 format=3 uid="uid://c6checkpoint001"]

[ext_resource type="Script" path="res://scripts/objects/checkpoint.gd" id="1_cp"]
[ext_resource type="Texture2D" path="res://assets/environments/props.png" id="2_pr"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_cp"]
size = Vector2(28, 32)

[sub_resource type="Curve" id="Curve_p"]
_data = [Vector2(0, 1), 0.0, 0.0, 0, 0, Vector2(1, 0), 0.0, 0.0, 0, 0]
point_count = 2

[node name="Checkpoint" type="Area2D"]
collision_layer = 32
collision_mask = 1
script = ExtResource("1_cp")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -16)
texture = ExtResource("2_pr")
region_enabled = true
region_rect = Rect2(0, 0, 32, 32)

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -16)
shape = SubResource("RectangleShape2D_cp")

[node name="CPUParticles2D" type="CPUParticles2D" parent="."]
position = Vector2(0, -16)
emitting = false
amount = 12
lifetime = 0.6
one_shot = true
explosiveness = 0.8
spread = 180.0
gravity = Vector2(0, -30)
initial_velocity_min = 30.0
initial_velocity_max = 60.0
scale_amount_min = 2.0
scale_amount_max = 4.0
scale_amount_curve = SubResource("Curve_p")
color = Color(0.3, 1, 0.8, 0.9)
"""
    with open("/home/ferrianes/Code/VEIL/scenes/objects/checkpoint.tscn", "w") as f:
        f.write(checkpoint.strip())

    # Hazard Spikes
    hazard = """[gd_scene load_steps=4 format=3 uid="uid://c6hazard001"]

[ext_resource type="Script" path="res://scripts/objects/hazard.gd" id="1_hz"]
[ext_resource type="Texture2D" path="res://assets/environments/props.png" id="2_pr"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_hz"]
size = Vector2(30, 12)

[node name="HazardSpikes" type="Area2D"]
collision_layer = 16
collision_mask = 1
script = ExtResource("1_hz")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -8)
texture = ExtResource("2_pr")
region_enabled = true
region_rect = Rect2(0, 32, 32, 16)

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -6)
shape = SubResource("RectangleShape2D_hz")
"""
    with open("/home/ferrianes/Code/VEIL/scenes/objects/hazard_spikes.tscn", "w") as f:
        f.write(hazard.strip())

    # Portal Goal
    portal = """[gd_scene load_steps=4 format=3 uid="uid://c6portal001"]

[ext_resource type="Script" path="res://scripts/objects/portal_goal.gd" id="1_pt"]
[ext_resource type="Texture2D" path="res://assets/environments/props.png" id="2_pr"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_pt"]
radius = 12.0
height = 36.0

[node name="PortalGoal" type="Area2D"]
collision_layer = 32
collision_mask = 1
script = ExtResource("1_pt")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -24)
texture = ExtResource("2_pr")
region_enabled = true
region_rect = Rect2(0, 64, 32, 48)

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -24)
shape = SubResource("CapsuleShape2D_pt")
"""
    with open("/home/ferrianes/Code/VEIL/scenes/objects/portal_goal.tscn", "w") as f:
        f.write(portal.strip())

    # Moving Platform
    moving_plat = """[gd_scene load_steps=4 format=3 uid="uid://c6plat001"]

[ext_resource type="Script" path="res://scripts/objects/moving_platform.gd" id="1_mp"]
[ext_resource type="Texture2D" path="res://assets/environments/real_tiles.png" id="2_rt"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_mp"]
size = Vector2(48, 12)

[node name="MovingPlatform" type="AnimatableBody2D"]
collision_layer = 2
collision_mask = 1
sync_to_physics = true
script = ExtResource("1_mp")

[node name="Sprite2D" type="Sprite2D" parent="."]
position = Vector2(0, -6)
texture = ExtResource("2_rt")
region_enabled = true
region_rect = Rect2(0, 0, 48, 16)

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
position = Vector2(0, -6)
shape = SubResource("RectangleShape2D_mp")
"""
    with open("/home/ferrianes/Code/VEIL/scenes/objects/moving_platform.tscn", "w") as f:
        f.write(moving_plat.strip())

    print("Saved all object scenes")

def gen_ui_tscn():
    # 1. Touch Controls
    touch_ui = """[gd_scene load_steps=8 format=3 uid="uid://c6touch001"]

[ext_resource type="Script" path="res://scripts/ui/touch_controls.gd" id="1_tc"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_left.png" id="2_tl"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_right.png" id="3_tr"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_jump.png" id="4_tj"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_attack.png" id="5_ta"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_veil.png" id="6_tv"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_pause.png" id="7_tp"]

[node name="TouchControls" type="CanvasLayer"]
layer = 50
script = ExtResource("1_tc")

[node name="Control" type="Control" parent="."]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
mouse_filter = 2

[node name="BottomLeft" type="Control" parent="Control"]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 20.0
offset_top = -90.0
offset_right = 160.0
offset_bottom = -20.0
grow_vertical = 0
mouse_filter = 2

[node name="BtnLeft" type="TouchScreenButton" parent="Control/BottomLeft"]
position = Vector2(0, 0)
texture_normal = ExtResource("2_tl")
action = "move_left"
passby_press = true

[node name="BtnRight" type="TouchScreenButton" parent="Control/BottomLeft"]
position = Vector2(74, 0)
texture_normal = ExtResource("3_tr")
action = "move_right"
passby_press = true

[node name="BottomRight" type="Control" parent="Control"]
layout_mode = 1
anchors_preset = 3
anchor_left = 1.0
anchor_top = 1.0
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = -220.0
offset_top = -120.0
offset_right = -20.0
offset_bottom = -20.0
grow_horizontal = 0
grow_vertical = 0
mouse_filter = 2

[node name="BtnAttack" type="TouchScreenButton" parent="Control/BottomRight"]
position = Vector2(0, 25)
texture_normal = ExtResource("5_ta")
action = "attack"

[node name="BtnVeil" type="TouchScreenButton" parent="Control/BottomRight"]
position = Vector2(68, -25)
texture_normal = ExtResource("6_tv")
action = "veil_switch"

[node name="BtnJump" type="TouchScreenButton" parent="Control/BottomRight"]
position = Vector2(136, 25)
texture_normal = ExtResource("4_tj")
action = "jump"

[node name="TopRight" type="Control" parent="Control"]
layout_mode = 1
anchors_preset = 1
anchor_left = 1.0
anchor_right = 1.0
offset_left = -60.0
offset_top = 12.0
offset_right = -12.0
offset_bottom = 60.0
grow_horizontal = 0
mouse_filter = 2

[node name="BtnPause" type="TouchScreenButton" parent="Control/TopRight"]
texture_normal = ExtResource("7_tp")
action = "pause"
"""
    with open("/home/ferrianes/Code/VEIL/scenes/ui/touch_controls.tscn", "w") as f:
        f.write(touch_ui.strip())

    # 2. HUD
    hud = """[gd_scene load_steps=5 format=3 uid="uid://c6hud001"]

[ext_resource type="Script" path="res://scripts/ui/hud.gd" id="1_hud"]
[ext_resource type="Texture2D" path="res://assets/ui/touch_jump.png" id="2_hicon"]
[ext_resource type="Texture2D" path="res://assets/ui/ui_bar_frame.png" id="3_bframe"]
[ext_resource type="Texture2D" path="res://assets/ui/ui_bar_fill.png" id="4_bfill"]

[node name="HUD" type="CanvasLayer"]
layer = 40
script = ExtResource("1_hud")

[node name="Control" type="Control" parent="."]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
mouse_filter = 2

[node name="TopLeft" type="MarginContainer" parent="Control"]
layout_mode = 1
offset_left = 16.0
offset_top = 16.0
offset_right = 160.0
offset_bottom = 48.0

[node name="HPContainer" type="HBoxContainer" parent="Control/TopLeft"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="Heart1" type="TextureRect" parent="Control/TopLeft/HPContainer"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("2_hicon")
expand_mode = 1

[node name="Heart2" type="TextureRect" parent="Control/TopLeft/HPContainer"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("2_hicon")
expand_mode = 1

[node name="Heart3" type="TextureRect" parent="Control/TopLeft/HPContainer"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("2_hicon")
expand_mode = 1

[node name="TopCenter" type="MarginContainer" parent="Control"]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -60.0
offset_top = 12.0
offset_right = 60.0
offset_bottom = 44.0
grow_horizontal = 2

[node name="DimensionBadge" type="PanelContainer" parent="Control/TopCenter"]
layout_mode = 2

[node name="Label" type="Label" parent="Control/TopCenter/DimensionBadge"]
layout_mode = 2
theme_override_font_sizes/font_size = 14
text = "☀ REAL"
horizontal_alignment = 1

[node name="BottomCenter" type="MarginContainer" parent="Control"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -100.0
offset_top = -60.0
offset_right = 100.0
offset_bottom = -20.0
grow_horizontal = 2
grow_vertical = 0

[node name="BossContainer" type="VBoxContainer" parent="Control/BottomCenter"]
layout_mode = 2

[node name="BossName" type="Label" parent="Control/BottomCenter/BossContainer"]
layout_mode = 2
theme_override_font_sizes/font_size = 12
text = "THE WARDEN"
horizontal_alignment = 1

[node name="BossBar" type="TextureProgressBar" parent="Control/BottomCenter/BossContainer"]
layout_mode = 2
max_value = 12.0
value = 12.0
texture_under = ExtResource("3_bframe")
texture_progress = ExtResource("4_bfill")
"""
    with open("/home/ferrianes/Code/VEIL/scenes/ui/hud.tscn", "w") as f:
        f.write(hud.strip())

    # 3. Settings Menu Subpanel
    settings = """[gd_scene load_steps=2 format=3 uid="uid://c6settings001"]

[ext_resource type="Script" path="res://scripts/ui/settings_menu.gd" id="1_sm"]

[node name="SettingsPanel" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_sm")

[node name="Panel" type="Panel" parent="."]
custom_minimum_size = Vector2(280, 220)
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -140.0
offset_top = -110.0
offset_right = 140.0
offset_bottom = 110.0
grow_horizontal = 2
grow_vertical = 2

[node name="VBox" type="VBoxContainer" parent="Panel"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = 16.0
offset_top = 16.0
offset_right = -16.0
offset_bottom = -16.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 10

[node name="Title" type="Label" parent="Panel/VBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 16
text = "SETTINGS"
horizontal_alignment = 1

[node name="MusicHBox" type="HBoxContainer" parent="Panel/VBox"]
layout_mode = 2

[node name="Label" type="Label" parent="Panel/VBox/MusicHBox"]
custom_minimum_size = Vector2(90, 0)
layout_mode = 2
text = "Music"

[node name="MusicSlider" type="HSlider" parent="Panel/VBox/MusicHBox"]
layout_mode = 2
size_flags_horizontal = 3
value = 80.0

[node name="SFXHBox" type="HBoxContainer" parent="Panel/VBox"]
layout_mode = 2

[node name="Label" type="Label" parent="Panel/VBox/SFXHBox"]
custom_minimum_size = Vector2(90, 0)
layout_mode = 2
text = "SFX"

[node name="SFXSlider" type="HSlider" parent="Panel/VBox/SFXHBox"]
layout_mode = 2
size_flags_horizontal = 3
value = 90.0

[node name="ShakeHBox" type="HBoxContainer" parent="Panel/VBox"]
layout_mode = 2

[node name="Label" type="Label" parent="Panel/VBox/ShakeHBox"]
custom_minimum_size = Vector2(90, 0)
layout_mode = 2
text = "Screen Shake"

[node name="ShakeCheck" type="CheckBox" parent="Panel/VBox/ShakeHBox"]
layout_mode = 2
button_pressed = true

[node name="BtnBack" type="Button" parent="Panel/VBox"]
layout_mode = 2
text = "BACK"
"""
    with open("/home/ferrianes/Code/VEIL/scenes/ui/settings_menu.tscn", "w") as f:
        f.write(settings.strip())

    # 4. Pause Menu
    pause = """[gd_scene load_steps=3 format=3 uid="uid://c6pause001"]

[ext_resource type="Script" path="res://scripts/ui/pause_menu.gd" id="1_pm"]
[ext_resource type="PackedScene" path="res://scenes/ui/settings_menu.tscn" id="2_sm"]

[node name="PauseMenu" type="CanvasLayer"]
process_mode = 3
layer = 90
script = ExtResource("1_pm")

[node name="Control" type="Control" parent="."]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2

[node name="ColorRect" type="ColorRect" parent="Control"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0, 0, 0, 0.6)

[node name="CenterContainer" type="CenterContainer" parent="Control"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2

[node name="Panel" type="Panel" parent="Control/CenterContainer"]
custom_minimum_size = Vector2(220, 220)
layout_mode = 2

[node name="VBox" type="VBoxContainer" parent="Control/CenterContainer/Panel"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = 16.0
offset_top = 16.0
offset_right = -16.0
offset_bottom = -16.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 10

[node name="Title" type="Label" parent="Control/CenterContainer/Panel/VBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "PAUSED"
horizontal_alignment = 1

[node name="BtnResume" type="Button" parent="Control/CenterContainer/Panel/VBox"]
layout_mode = 2
text = "RESUME"

[node name="BtnRestart" type="Button" parent="Control/CenterContainer/Panel/VBox"]
layout_mode = 2
text = "RESTART"

[node name="BtnSettings" type="Button" parent="Control/CenterContainer/Panel/VBox"]
layout_mode = 2
text = "SETTINGS"

[node name="BtnMenu" type="Button" parent="Control/CenterContainer/Panel/VBox"]
layout_mode = 2
text = "MAIN MENU"

[node name="SettingsSubPanel" parent="Control" instance=ExtResource("2_sm")]
visible = false
layout_mode = 1
"""
    with open("/home/ferrianes/Code/VEIL/scenes/ui/pause_menu.tscn", "w") as f:
        f.write(pause.strip())

    # 5. Main Menu
    main_menu = """[gd_scene load_steps=5 format=3 uid="uid://c6menu001"]

[ext_resource type="Script" path="res://scripts/ui/main_menu.gd" id="1_mm"]
[ext_resource type="Texture2D" path="res://assets/environments/real_bg_far.png" id="2_bgfar"]
[ext_resource type="Texture2D" path="res://assets/environments/real_bg_mid.png" id="3_bgmid"]
[ext_resource type="PackedScene" path="res://scenes/ui/settings_menu.tscn" id="4_sm"]

[node name="MainMenu" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_mm")

[node name="BGFar" type="TextureRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("2_bgfar")
expand_mode = 1

[node name="BGMid" type="TextureRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("3_bgmid")
expand_mode = 1

[node name="TitleBox" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -160.0
offset_top = 40.0
offset_right = 160.0
offset_bottom = 110.0
grow_horizontal = 2

[node name="Title" type="Label" parent="TitleBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.95, 0.8, 1)
theme_override_colors/font_shadow_color = Color(0.2, 0.1, 0.3, 1)
theme_override_constants/shadow_offset_x = 2
theme_override_constants/shadow_offset_y = 2
theme_override_font_sizes/font_size = 38
text = "V E I L"
horizontal_alignment = 1

[node name="Tagline" type="Label" parent="TitleBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.6, 0.95, 0.85, 1)
theme_override_font_sizes/font_size = 14
text = "Two worlds. One path."
horizontal_alignment = 1

[node name="VBoxContainer" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -90.0
offset_top = -10.0
offset_right = 90.0
offset_bottom = 130.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 8

[node name="BtnPlay" type="Button" parent="VBoxContainer"]
custom_minimum_size = Vector2(0, 32)
layout_mode = 2
text = "PLAY"

[node name="BtnLevelSelect" type="Button" parent="VBoxContainer"]
custom_minimum_size = Vector2(0, 32)
layout_mode = 2
text = "LEVEL SELECT"

[node name="BtnSettings" type="Button" parent="VBoxContainer"]
custom_minimum_size = Vector2(0, 32)
layout_mode = 2
text = "SETTINGS"

[node name="BtnQuit" type="Button" parent="VBoxContainer"]
custom_minimum_size = Vector2(0, 32)
layout_mode = 2
text = "EXIT"

[node name="LevelSelectPanel" type="Control" parent="."]
visible = false
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2

[node name="ColorRect" type="ColorRect" parent="LevelSelectPanel"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0, 0, 0, 0.6)

[node name="Panel" type="Panel" parent="LevelSelectPanel"]
custom_minimum_size = Vector2(300, 200)
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -150.0
offset_top = -100.0
offset_right = 150.0
offset_bottom = 100.0
grow_horizontal = 2
grow_vertical = 2

[node name="VBox" type="VBoxContainer" parent="LevelSelectPanel/Panel"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = 16.0
offset_top = 16.0
offset_right = -16.0
offset_bottom = -16.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 12

[node name="Title" type="Label" parent="LevelSelectPanel/Panel/VBox"]
layout_mode = 2
text = "SELECT LEVEL"
horizontal_alignment = 1

[node name="GridContainer" type="GridContainer" parent="LevelSelectPanel/Panel/VBox"]
layout_mode = 2
theme_override_constants/h_separation = 8
theme_override_constants/v_separation = 8
columns = 5

[node name="BtnLvl1" type="Button" parent="LevelSelectPanel/Panel/VBox/GridContainer"]
custom_minimum_size = Vector2(46, 46)
layout_mode = 2
text = "1"

[node name="BtnLvl2" type="Button" parent="LevelSelectPanel/Panel/VBox/GridContainer"]
custom_minimum_size = Vector2(46, 46)
layout_mode = 2
text = "2"

[node name="BtnLvl3" type="Button" parent="LevelSelectPanel/Panel/VBox/GridContainer"]
custom_minimum_size = Vector2(46, 46)
layout_mode = 2
text = "3"

[node name="BtnLvl4" type="Button" parent="LevelSelectPanel/Panel/VBox/GridContainer"]
custom_minimum_size = Vector2(46, 46)
layout_mode = 2
text = "4"

[node name="BtnLvl5" type="Button" parent="LevelSelectPanel/Panel/VBox/GridContainer"]
custom_minimum_size = Vector2(46, 46)
layout_mode = 2
text = "5"

[node name="BtnClose" type="Button" parent="LevelSelectPanel/Panel/VBox"]
layout_mode = 2
text = "BACK"

[node name="SettingsPanel" parent="." instance=ExtResource("4_sm")]
visible = false
layout_mode = 1

[connection signal="pressed" from="LevelSelectPanel/Panel/VBox/BtnClose" to="LevelSelectPanel" method="hide"]
"""
    with open("/home/ferrianes/Code/VEIL/scenes/ui/main_menu.tscn", "w") as f:
        f.write(main_menu.strip())

    print("Saved all UI scenes")

if __name__ == "__main__":
    gen_player_tscn()
    gen_enemies_tscn()
    gen_props_tscn()
    gen_ui_tscn()
