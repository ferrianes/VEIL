extends Area2D

@onready var sprite: Sprite2D = $Sprite2D
@onready var particles: CPUParticles2D = $CPUParticles2D

var is_activated: bool = false

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	if sprite:
		sprite.region_rect = Rect2(0, 0, 32, 32)

func _on_body_entered(body: Node2D) -> void:
	if not is_activated and body.is_in_group("player"):
		activate_checkpoint()

func activate_checkpoint() -> void:
	is_activated = true
	if sprite:
		sprite.region_rect = Rect2(32, 0, 32, 32) # Active glowing totem
	if particles:
		particles.emitting = true
	GameManager.set_checkpoint(global_position)
