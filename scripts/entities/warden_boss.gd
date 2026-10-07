extends CharacterBody2D

signal boss_health_changed(current_hp: int, max_hp: int)
signal boss_defeated()

@export var max_hp: int = 12

@onready var sprite: Sprite2D = $Sprite2D
@onready var anim_player: AnimationPlayer = $AnimationPlayer
@onready var hitbox: Area2D = $Hitbox
@onready var slash_hitbox: Area2D = $SlashHitbox
@onready var beam_left_hitbox: Area2D = $BeamLeftHitbox
@onready var beam_right_hitbox: Area2D = $BeamRightHitbox

var current_hp: int
var phase: int = 1
var is_invulnerable: bool = false
var is_dead: bool = false
var state_timer: float = 0.0
var current_state: String = "idle"

# Arena anchors
var arena_left: float = 120.0
var arena_right: float = 520.0
var arena_center_y: float = 260.0

func _ready() -> void:
	add_to_group("enemies")
	current_hp = max_hp
	anim_player.play("idle")
	slash_hitbox.monitoring = false
	beam_left_hitbox.monitoring = false
	beam_right_hitbox.monitoring = false
	boss_health_changed.emit(current_hp, max_hp)
	_start_next_attack()

func _physics_process(delta: float) -> void:
	if is_dead:
		return

	state_timer -= delta
	if state_timer <= 0.0:
		_start_next_attack()

func _start_next_attack() -> void:
	if is_dead:
		return

	# Choose attack based on phase
	var attacks = ["slash", "teleport"]
	if phase >= 2:
		attacks.append("dual_beam")
	if phase >= 3:
		attacks.append("dimension_surge")

	var chosen = attacks[randi() % attacks.size()]
	match chosen:
		"slash":
			_execute_slash()
		"teleport":
			_execute_teleport()
		"dual_beam":
			_execute_dual_beam()
		"dimension_surge":
			_execute_dimension_surge()

func _execute_teleport() -> void:
	current_state = "teleport"
	state_timer = 2.0
	AudioManager.play_sfx("sfx_switch_veil")
	
	var tween = create_tween()
	tween.tween_property(self, "modulate:a", 0.0, 0.25)
	tween.tween_callback(func():
		var target_x = arena_left + randf() * (arena_right - arena_left)
		var target_y = arena_center_y + randf_range(-15.0, 10.0)
		global_position = Vector2(target_x, target_y)
	)
	tween.tween_property(self, "modulate:a", 1.0, 0.25)

func _execute_slash() -> void:
	current_state = "slash"
	state_timer = 2.5
	AudioManager.play_sfx("sfx_boss_warn")
	anim_player.play("slash")

	var player = GameManager.player_instance
	var target_x = arena_left if global_position.x > (arena_left + arena_right) / 2.0 else arena_right
	if player and is_instance_valid(player):
		target_x = player.global_position.x

	var tween = create_tween()
	tween.tween_interval(0.4) # Windup
	tween.tween_callback(func():
		AudioManager.play_sfx("sfx_attack")
		slash_hitbox.monitoring = true
	)
	tween.tween_property(self, "global_position:x", target_x, 0.3)
	tween.tween_callback(func():
		slash_hitbox.monitoring = false
		anim_player.play("idle")
	)

func _execute_dual_beam() -> void:
	current_state = "dual_beam"
	state_timer = 3.5
	AudioManager.play_sfx("sfx_boss_warn")
	anim_player.play("dual_beam")

	var tween = create_tween()
	tween.tween_interval(0.6) # Telegraph
	tween.tween_callback(func():
		AudioManager.play_sfx("sfx_boss_slam")
		beam_left_hitbox.monitoring = true
		beam_right_hitbox.monitoring = true
	)
	tween.tween_interval(1.2) # Beam duration
	tween.tween_callback(func():
		beam_left_hitbox.monitoring = false
		beam_right_hitbox.monitoring = false
		anim_player.play("idle")
	)

func _execute_dimension_surge() -> void:
	current_state = "dimension_surge"
	state_timer = 2.8
	AudioManager.play_sfx("sfx_boss_warn")
	DimensionManager.toggle_dimension()
	_execute_slash()

func take_damage(amount: int, knockback: Vector2 = Vector2.ZERO) -> void:
	if is_dead or is_invulnerable:
		return

	current_hp -= amount
	boss_health_changed.emit(current_hp, max_hp)
	AudioManager.play_sfx("sfx_hit")

	# Check phase transitions
	if current_hp <= 4:
		phase = 3
	elif current_hp <= 8:
		phase = 2

	var tween = create_tween()
	tween.tween_property(sprite, "modulate", Color(3.0, 0.4, 3.0, 1.0), 0.1)
	tween.tween_property(sprite, "modulate", Color(1.0, 1.0, 1.0, 1.0), 0.1)

	if current_hp <= 0:
		die()

func die() -> void:
	is_dead = true
	hitbox.monitoring = false
	slash_hitbox.monitoring = false
	beam_left_hitbox.monitoring = false
	beam_right_hitbox.monitoring = false
	AudioManager.play_sfx("sfx_kill")
	anim_player.play("defeat")
	boss_defeated.emit()

	var tween = create_tween()
	tween.tween_interval(1.0)
	tween.tween_property(self, "modulate:a", 0.0, 1.5)
	tween.tween_callback(func():
		GameManager.finish_level()
		queue_free()
	)

func _on_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = (body.global_position - global_position).normalized()
		body.take_damage(1, knock_dir * 200.0)

func _on_slash_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = Vector2(sign(body.global_position.x - global_position.x), -0.5).normalized()
		body.take_damage(1, knock_dir * 250.0)

func _on_beam_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		body.take_damage(1, Vector2.UP * 200.0)
