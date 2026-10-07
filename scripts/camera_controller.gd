extends Camera2D

@export var target: Node2D
@export var smooth_speed: float = 8.0
@export var look_ahead_dist: float = 40.0
@export var max_offset_x: float = 60.0

var _trauma: float = 0.0
var _trauma_decay: float = 3.0
var _max_shake_offset: float = 12.0

func _ready() -> void:
	position_smoothing_enabled = false

func _process(delta: float) -> void:
	if not target or not is_instance_valid(target):
		return

	# Target position with lookahead
	var facing = 1.0
	if "facing_direction" in target:
		facing = float(target.facing_direction)
	
	var desired_x = target.global_position.x + facing * look_ahead_dist
	var desired_y = target.global_position.y - 16.0
	var desired_pos = Vector2(desired_x, desired_y)

	global_position = global_position.lerp(desired_pos, smooth_speed * delta)

	# Handle screen shake
	if _trauma > 0.0:
		_trauma = max(0.0, _trauma - _trauma_decay * delta)
		if SaveManager.screen_shake_enabled:
			var shake_amount = _trauma * _trauma
			var shake_offset = Vector2(
				randf_range(-1.0, 1.0) * _max_shake_offset * shake_amount,
				randf_range(-1.0, 1.0) * _max_shake_offset * shake_amount
			)
			offset = shake_offset
		else:
			offset = Vector2.ZERO
	else:
		offset = Vector2.ZERO

func add_trauma(amount: float) -> void:
	_trauma = clamp(_trauma + amount, 0.0, 1.0)
