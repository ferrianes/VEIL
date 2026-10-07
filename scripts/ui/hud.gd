extends CanvasLayer

@onready var hp_container: HBoxContainer = $Control/TopLeft/HPContainer
@onready var dimension_label: Label = $Control/TopCenter/DimensionBadge/Label
@onready var dimension_badge: PanelContainer = $Control/TopCenter/DimensionBadge
@onready var boss_container: VBoxContainer = $Control/BottomCenter/BossContainer
@onready var boss_bar: TextureProgressBar = $Control/BottomCenter/BossContainer/BossBar
@onready var boss_name_label: Label = $Control/BottomCenter/BossContainer/BossName

func _ready() -> void:
	GameManager.player_health_changed.connect(_on_player_health_changed)
	DimensionManager.dimension_changed.connect(_on_dimension_changed)
	_update_dimension_badge(DimensionManager.current_dimension)
	boss_container.visible = false

func _on_player_health_changed(current_hp: int, max_hp: int) -> void:
	for i in range(hp_container.get_child_count()):
		var heart = hp_container.get_child(i)
		if heart is TextureRect:
			heart.modulate = Color(1, 1, 1, 1) if (i < current_hp) else Color(0.3, 0.3, 0.3, 0.5)

func _on_dimension_changed(dim: DimensionManager.Dimension) -> void:
	_update_dimension_badge(dim)

func _update_dimension_badge(dim: DimensionManager.Dimension) -> void:
	if dim == DimensionManager.Dimension.VEIL:
		dimension_label.text = "✦ VEIL"
		dimension_label.modulate = Color(0.85, 0.5, 1.0)
	else:
		dimension_label.text = "☀ REAL"
		dimension_label.modulate = Color(0.4, 0.95, 0.75)

func setup_boss_bar(boss_node: Node) -> void:
	boss_container.visible = true
	if boss_node.has_signal("boss_health_changed"):
		boss_node.boss_health_changed.connect(_on_boss_health_changed)
	if boss_node.has_signal("boss_defeated"):
		boss_node.boss_defeated.connect(func(): boss_container.visible = false)

func _on_boss_health_changed(cur_hp: int, max_hp: int) -> void:
	boss_bar.max_value = max_hp
	boss_bar.value = cur_hp
