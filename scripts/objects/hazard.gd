extends Area2D

@export var damage: int = 1
@export var knockback_force: float = 200.0

func _ready() -> void:
	body_entered.connect(_on_body_entered)

func _on_body_entered(body: Node2D) -> void:
	if body.is_in_group("player") and body.has_method("take_damage"):
		var knock_dir = (body.global_position - global_position).normalized()
		if knock_dir == Vector2.ZERO:
			knock_dir = Vector2.UP
		body.take_damage(damage, knock_dir * knockback_force)
