extends Node2D
class_name LevelBase

@export var level_number: int = 1
@export var is_boss_level: bool = false

@onready var player: Node2D = $Player
@onready var camera: Camera2D = $CameraController
@onready var hud: CanvasLayer = $HUD
@onready var bg_real: Node2D = $ParallaxBackground/RealLayer
@onready var bg_veil: Node2D = $ParallaxBackground/VeilLayer

func _ready() -> void:
	GameManager.current_level_num = level_number
	if camera and player:
		camera.target = player
		camera.global_position = player.global_position

	DimensionManager.dimension_changed.connect(_on_dimension_changed)
	_update_background_visuals(DimensionManager.current_dimension)

	if is_boss_level:
		AudioManager.play_bgm("bgm_boss")
		var boss = get_node_or_null("Warden")
		if boss and hud:
			hud.setup_boss_bar(boss)
	else:
		_play_dimension_bgm(DimensionManager.current_dimension)

func _on_dimension_changed(dim: DimensionManager.Dimension) -> void:
	_update_background_visuals(dim)
	if not is_boss_level:
		_play_dimension_bgm(dim)

func _play_dimension_bgm(dim: DimensionManager.Dimension) -> void:
	if dim == DimensionManager.Dimension.VEIL:
		AudioManager.play_bgm("bgm_veil")
	else:
		AudioManager.play_bgm("bgm_real")

func _update_background_visuals(dim: DimensionManager.Dimension) -> void:
	var is_veil = (dim == DimensionManager.Dimension.VEIL)
	var tween = create_tween().set_parallel(true)
	if bg_real:
		tween.tween_property(bg_real, "modulate:a", 0.0 if is_veil else 1.0, 0.25)
	if bg_veil:
		tween.tween_property(bg_veil, "modulate:a", 1.0 if is_veil else 0.0, 0.25)
