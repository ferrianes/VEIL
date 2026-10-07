extends CharacterBody2D

# Constants
const SPEED = 160.0
const ACCELERATION = 1200.0
const FRICTION = 1400.0
const JUMP_VELOCITY = -330.0
const GRAVITY = 900.0
const FALL_GRAVITY = 1150.0
const MAX_FALL_SPEED = 450.0

const COYOTE_TIME = 0.12
const JUMP_BUFFER_TIME = 0.12

# Node references
@onready var sprite: Sprite2D = $Sprite2D
@onready var anim_player: AnimationPlayer = $AnimationPlayer
@onready var attack_area: Area2D = $AttackArea
@onready var attack_shape: CollisionShape2D = $AttackArea/CollisionShape2D
@onready var dust_particles: CPUParticles2D = $DustParticles

# Gameplay state
var max_hp: int = 3
var current_hp: int = 3
var facing_direction: int = 1
var is_controllable: bool = true
var is_attacking: bool = false
var is_invulnerable: bool = false
var is_dead: bool = false

# Timers
var coyote_timer: float = 0.0
var jump_buffer_timer: float = 0.0
var invulnerable_timer: float = 0.0

var was_on_floor: bool = false

func _ready() -> void:
	add_to_group("player")
	GameManager.player_instance = self
	GameManager.player_health_changed.emit(current_hp, max_hp)
	attack_shape.disabled = true
	DimensionManager.dimension_changed.connect(_on_dimension_changed)

func _physics_process(delta: float) -> void:
	if is_dead:
		return

	# Handle invulnerability flash
	if is_invulnerable:
		invulnerable_timer -= delta
		sprite.visible = (int(invulnerable_timer * 20.0) % 2 == 0)
		if invulnerable_timer <= 0.0:
			is_invulnerable = false
			sprite.visible = true

	# Coyote Time & Jump Buffer
	if is_on_floor():
		coyote_timer = COYOTE_TIME
		if not was_on_floor:
			# Just landed!
			_on_landing()
	else:
		coyote_timer = max(0.0, coyote_timer - delta)

	was_on_floor = is_on_floor()

	if Input.is_action_just_pressed("jump") and is_controllable:
		jump_buffer_timer = JUMP_BUFFER_TIME
	else:
		jump_buffer_timer = max(0.0, jump_buffer_timer - delta)

	# Dimension Switch input
	if Input.is_action_just_pressed("veil_switch") and is_controllable:
		DimensionManager.toggle_dimension()

	# Attack input
	if Input.is_action_just_pressed("attack") and is_controllable and not is_attacking:
		start_attack()

	# Horizontal movement
	var input_axis = 0.0
	if is_controllable:
		input_axis = Input.get_axis("move_left", "move_right")

	if input_axis != 0.0:
		facing_direction = 1 if input_axis > 0 else -1
		sprite.scale.x = facing_direction
		attack_area.scale.x = facing_direction
		velocity.x = move_toward(velocity.x, input_axis * SPEED, ACCELERATION * delta)
	else:
		velocity.x = move_toward(velocity.x, 0.0, FRICTION * delta)

	# Jump execution
	if jump_buffer_timer > 0.0 and coyote_timer > 0.0:
		execute_jump()

	# Gravity & Variable Jump
	if not is_on_floor():
		var applied_grav = GRAVITY
		if velocity.y > 0.0:
			applied_grav = FALL_GRAVITY # Fall faster for snappy feel
		elif velocity.y < 0.0 and not Input.is_action_pressed("jump"):
			applied_grav = FALL_GRAVITY * 1.5 # Variable jump cut
		
		velocity.y = min(velocity.y + applied_grav * delta, MAX_FALL_SPEED)

	# Fall check / pit death
	if global_position.y > 450.0 and not is_dead:
		die()
		return

	move_and_slide()
	_update_animation()

func execute_jump() -> void:
	velocity.y = JUMP_VELOCITY
	coyote_timer = 0.0
	jump_buffer_timer = 0.0
	AudioManager.play_sfx("sfx_jump")
	_squash_and_stretch(Vector2(0.75, 1.3), 0.15)
	if dust_particles:
		dust_particles.emitting = true

func _on_landing() -> void:
	AudioManager.play_sfx("sfx_land", 0.1)
	_squash_and_stretch(Vector2(1.3, 0.75), 0.12)
	if dust_particles:
		dust_particles.emitting = true

func _squash_and_stretch(target_scale: Vector2, duration: float) -> void:
	var tween = create_tween()
	var base_x = float(facing_direction)
	tween.tween_property(sprite, "scale", Vector2(base_x * target_scale.x, target_scale.y), duration * 0.5)
	tween.tween_property(sprite, "scale", Vector2(base_x, 1.0), duration * 0.5)

func start_attack() -> void:
	is_attacking = true
	attack_shape.disabled = false
	AudioManager.play_sfx("sfx_attack")
	anim_player.play("attack")

func _on_attack_finished() -> void:
	is_attacking = false
	attack_shape.disabled = true

func take_damage(amount: int, knockback: Vector2 = Vector2.ZERO) -> void:
	if is_invulnerable or is_dead:
		return

	current_hp -= amount
	GameManager.player_health_changed.emit(current_hp, max_hp)
	AudioManager.play_sfx("sfx_damage")

	if current_hp <= 0:
		die()
	else:
		is_invulnerable = true
		invulnerable_timer = 1.0
		velocity = knockback

func die() -> void:
	if is_dead:
		return
	is_dead = true
	is_controllable = false
	velocity = Vector2.ZERO
	anim_player.play("death")
	GameManager.player_died()

func respawn_at(pos: Vector2) -> void:
	global_position = pos
	velocity = Vector2.ZERO
	current_hp = max_hp
	is_dead = false
	is_controllable = true
	is_invulnerable = false
	sprite.visible = true
	sprite.scale = Vector2(1, 1)
	GameManager.player_health_changed.emit(current_hp, max_hp)
	anim_player.play("idle")

func _on_dimension_changed(dim: DimensionManager.Dimension) -> void:
	# Dimension shift visual reaction
	_squash_and_stretch(Vector2(1.2, 0.8), 0.1)

func _update_animation() -> void:
	if is_dead or is_attacking:
		return

	if is_on_floor():
		if abs(velocity.x) > 10.0:
			anim_player.play("run")
		else:
			anim_player.play("idle")
	else:
		if velocity.y < -20.0:
			anim_player.play("jump")
		elif velocity.y > 20.0:
			anim_player.play("fall")
		else:
			anim_player.play("jump_peak")

func _on_attack_area_body_entered(body: Node2D) -> void:
	if body.is_in_group("enemies") and body.has_method("take_damage"):
		var knock_dir = Vector2(facing_direction, -0.3).normalized()
		body.take_damage(1, knock_dir * 180.0)
