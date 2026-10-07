extends Area2D

@onready var sprite: Sprite2D = $Sprite2D
var is_triggered: bool = false

func _ready() -> void:
	body_entered.connect(_on_body_entered)

func _process(delta: float) -> void:
	if sprite:
		sprite.rotation += 2.0 * delta

func _on_body_entered(body: Node2D) -> void:
	if not is_triggered and body.is_in_group("player"):
		is_triggered = true
		AudioManager.play_sfx("sfx_switch_real")
		# Freeze player movement
		if "is_controllable" in body:
			body.is_controllable = false
		var tween = create_tween()
		tween.tween_property(body, "scale", Vector2.ZERO, 0.4)
		tween.tween_callback(GameManager.finish_level)
