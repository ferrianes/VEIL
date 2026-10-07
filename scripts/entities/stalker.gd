extends CharacterBody2D

@export var speed: float = 60.0
@export var chase_speed: float = 110.0
@export var patrol_distance: float = 80.0
@export var max_hp: int = 2

@onready var sprite: Sprite2D = $Sprite2D
@onready var anim_player: AnimationPlayer = $AnimationPlayer
@onready var hitbox: Area2D = $Hitbox

var current_hp: int
var start_pos: Vector2
var patrol_dir: int = 1
var is_chasing: bool = false
var is_dead: bool = false
var is_attacking: bool = false
var gravity: float = 900.0

func _ready() -> void:
	add_to_group("enemies")
	current_hp = max_hp
	start_pos = global_position
	anim_player.play("idle")

func _physics_process(delta: float) -> void:
	if is_dead:
		return

	if not is_on_floor():
		velocity.y += gravity * delta

	# Check player distance
	var player = GameManager.player_instance
	if player and is_instance_valid(player) and not player.is_dead:
		var dist = global_position.distance_to(player.global_position)
		if dist < 120.0 and abs(global_position.y - player.global_position.y) < 50.0:
			is_chasing = true
			var dir_to_player = sign(player.global_position.x - global_position.x)
			if dir_to_player != 0:
				patrol_dir = dir_to_player
		else:
			is_chasing = false
	else:
		is_chasing = false

	# Movement
	var current_move_speed = chase_speed if is_chasing else speed
	velocity.x = patrol_dir * current_move_speed

	# Patrol boundaries
	if not is_chasing:
		if abs(global_position.x - start_pos.x) > patrol_distance:
			patrol_dir *= -1

	# Flip sprite
	sprite.scale.x = patrol_dir

	move_and_slide()

	# Wall collision flip
	if is_on_wall():
		patrol_dir *= -1

	_update_animation()

func _update_animation() -> void:
	if is_dead or is_attacking:
		return
	if abs(velocity.x) > 5.0:
		anim_player.play("run")
	else:
		anim_player.play("idle")

func take_damage(amount: int, knockback: Vector2 = Vector2.ZERO) -> void:
	if is_dead:
		return
	current_hp -= amount
	AudioManager.play_sfx("sfx_hit")
	velocity = knockback

	# Flash effect
	var tween = create_tween()
	tween.tween_property(sprite, "modulate", Color(3.0, 0.5, 0.5, 1.0), 0.08)
	tween.tween_property(sprite, "modulate", Color(1.0, 1.0, 1.0, 1.0), 0.08)

	if current_hp <= 0:
		die()

func die() -> void:
	is_dead = true
	velocity = Vector2.ZERO
	hitbox.monitoring = false
	hitbox.monitorable = false
	AudioManager.play_sfx("sfx_kill")
	anim_player.play("death")
	var tween = create_tween()
	tween.tween_property(self, "modulate:a", 0.0, 0.5)
	tween.tween_callback(queue_free)

func _on_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = Vector2(patrol_dir, -0.4).normalized()
		body.take_damage(1, knock_dir * 180.0)
