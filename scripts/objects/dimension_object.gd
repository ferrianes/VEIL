extends Node2D
class_name DimensionObject

enum TargetDimension {
	BOTH = -1,
	REAL = 0,
	VEIL = 1
}

@export var bound_dimension: TargetDimension = TargetDimension.REAL
@export var ghost_alpha: float = 0.25
@export var disable_collision_when_inactive: bool = true

func _ready() -> void:
	DimensionManager.dimension_changed.connect(_on_dimension_changed)
	_update_dimension_state(DimensionManager.current_dimension)

func _on_dimension_changed(new_dim: DimensionManager.Dimension) -> void:
	_update_dimension_state(new_dim)

func _update_dimension_state(current_dim: DimensionManager.Dimension) -> void:
	var is_active = (bound_dimension == TargetDimension.BOTH) or (int(bound_dimension) == int(current_dim))

	# Tween opacity for smooth transition
	var target_alpha = 1.0 if is_active else ghost_alpha
	var tween = create_tween()
	tween.tween_property(self, "modulate:a", target_alpha, 0.15)

	# Toggle collisions
	_set_collisions_active(self, is_active)

func _set_collisions_active(node: Node, active: bool) -> void:
	if not disable_collision_when_inactive:
		return
		
	if node is CollisionShape2D:
		node.set_deferred("disabled", not active)
	elif node is CollisionPolygon2D:
		node.set_deferred("disabled", not active)
	
	for child in node.get_children():
		_set_collisions_active(child, active)
