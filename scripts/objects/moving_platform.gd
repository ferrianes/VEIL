extends AnimatableBody2D

@export var move_offset: Vector2 = Vector2(80, 0)
@export var duration: float = 3.0
@export var ease_type: Tween.EaseType = Tween.EASE_IN_OUT

var start_pos: Vector2

func _ready() -> void:
	start_pos = global_position
	_start_movement()

func _start_movement() -> void:
	var tween = create_tween().set_loops().set_trans(Tween.TRANS_SINE).set_ease(ease_type)
	tween.tween_property(self, "global_position", start_pos + move_offset, duration)
	tween.tween_property(self, "global_position", start_pos, duration)
