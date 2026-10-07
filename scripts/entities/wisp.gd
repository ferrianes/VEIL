extends CharacterBody2D

@export var speed: float = 70.0
@export var max_hp: int = 2

@onready var sprite: Sprite2D = $Sprite2D
@onready var anim_player: AnimationPlayer = $AnimationPlayer
@onready var hitbox: Area2D = $Hitbox

var current_hp: int
var start_pos: Vector2
var hover_time: float = 0.0
var is_dead: bool = false
var is_diving: bool = false
var target_pos: Vector2

func _ready() -> void:
	add_to_group("enemies")
	current_hp = max_hp
	start_pos = global_position
	anim_player.play("hover")

func _physics_process(delta: float) -> void:
	if is_dead:
		return

	hover_time += delta
	var player = GameManager.player_instance

	if player and is_instance_valid(player) and not player.is_dead:
		var dist = global_position.distance_to(player.global_position)
		if dist < 140.0:
			# Home towards player smoothly
			var dir = (player.global_position - global_position).normalized()
			velocity = velocity.lerp(dir * speed, 4.0 * delta)
		else:
			# Sine hover around start_pos
			var hover_y = start_pos.y + sin(hover_time * 2.5) * 16.0
			var hover_x = start_pos.x + cos(hover_time * 1.5) * 20.0
			var target = Vector2(hover_x, hover_y)
			velocity = velocity.lerp((target - global_position) * 3.0, 3.0 * delta)
	else:
		var hover_y = start_pos.y + sin(hover_time * 2.5) * 16.0
		var target = Vector2(start_pos.x, hover_y)
		velocity = velocity.lerp((target - global_position) * 3.0, 3.0 * delta)

	move_and_slide()

func take_damage(amount: int, knockback: Vector2 = Vector2.ZERO) -> void:
	if is_dead:
		return
	current_hp -= amount
	AudioManager.play_sfx("sfx_hit")
	velocity = knockback

	var tween = create_tween()
	tween.tween_property(sprite, "modulate", Color(2.5, 0.5, 2.5, 1.0), 0.08)
	tween.tween_property(sprite, "modulate", Color(1.0, 1.0, 1.0, 1.0), 0.08)

	if current_hp <= 0:
		die()

func die() -> void:
	is_dead = true
	velocity = Vector2.ZERO
	hitbox.monitoring = false
	hitbox.monitorable = false
	AudioManager.play_sfx("sfx_kill")
	anim_player.play("dissipate")
	var tween = create_tween()
	tween.tween_property(self, "modulate:a", 0.0, 0.4)
	tween.tween_callback(queue_free)

func _on_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = (body.global_position - global_position).normalized()
		body.take_damage(1, knock_dir * 160.0)
