extends CharacterBody2D

@export var speed: float = 35.0
@export var max_hp: int = 4

@onready var sprite: Sprite2D = $Sprite2D
@onready var anim_player: AnimationPlayer = $AnimationPlayer
@onready var hitbox: Area2D = $Hitbox
@onready var slam_hitbox: Area2D = $SlamHitbox

var current_hp: int
var patrol_dir: int = 1
var is_dead: bool = false
var is_slamming: bool = false
var slam_cooldown_timer: float = 0.0
var gravity: float = 900.0

func _ready() -> void:
	add_to_group("enemies")
	current_hp = max_hp
	anim_player.play("idle")
	slam_hitbox.monitoring = false

func _physics_process(delta: float) -> void:
	if is_dead:
		return

	if not is_on_floor():
		velocity.y += gravity * delta

	slam_cooldown_timer = max(0.0, slam_cooldown_timer - delta)

	var player = GameManager.player_instance
	if not is_slamming and player and is_instance_valid(player) and not player.is_dead:
		var dist = global_position.distance_to(player.global_position)
		if dist < 65.0 and slam_cooldown_timer <= 0.0 and is_on_floor():
			start_slam()
			return

	if not is_slamming:
		velocity.x = patrol_dir * speed
		sprite.scale.x = patrol_dir
		slam_hitbox.scale.x = patrol_dir
		move_and_slide()

		if is_on_wall():
			patrol_dir *= -1

		if abs(velocity.x) > 5.0:
			anim_player.play("walk")
		else:
			anim_player.play("idle")

func start_slam() -> void:
	is_slamming = true
	velocity.x = 0
	slam_cooldown_timer = 2.5
	AudioManager.play_sfx("sfx_boss_warn")
	anim_player.play("slam")

func _trigger_slam_impact() -> void:
	AudioManager.play_sfx("sfx_boss_slam")
	slam_hitbox.monitoring = true
	var timer = get_tree().create_timer(0.2)
	timer.timeout.connect(func():
		slam_hitbox.monitoring = false
	)

func _finish_slam() -> void:
	is_slamming = false
	slam_hitbox.monitoring = false

func take_damage(amount: int, knockback: Vector2 = Vector2.ZERO) -> void:
	if is_dead:
		return
	current_hp -= amount
	AudioManager.play_sfx("sfx_hit")

	var tween = create_tween()
	tween.tween_property(sprite, "modulate", Color(2.5, 0.5, 0.5, 1.0), 0.08)
	tween.tween_property(sprite, "modulate", Color(1.0, 1.0, 1.0, 1.0), 0.08)

	if current_hp <= 0:
		die()

func die() -> void:
	is_dead = true
	velocity = Vector2.ZERO
	hitbox.monitoring = false
	slam_hitbox.monitoring = false
	AudioManager.play_sfx("sfx_kill")
	anim_player.play("break")
	var tween = create_tween()
	tween.tween_property(self, "modulate:a", 0.0, 0.5)
	tween.tween_callback(queue_free)

func _on_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = Vector2(patrol_dir, -0.4).normalized()
		body.take_damage(1, knock_dir * 180.0)

func _on_slam_hitbox_body_entered(body: Node2D) -> void:
	if not is_dead and body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = Vector2(patrol_dir * 1.5, -1.0).normalized()
		body.take_damage(1, knock_dir * 260.0)
