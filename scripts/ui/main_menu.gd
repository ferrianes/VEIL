extends Control

@onready var btn_play: Button = $VBoxContainer/BtnPlay
@onready var btn_level_select: Button = $VBoxContainer/BtnLevelSelect
@onready var btn_settings: Button = $VBoxContainer/BtnSettings
@onready var btn_quit: Button = $VBoxContainer/BtnQuit
@onready var level_select_panel: Control = $LevelSelectPanel
@onready var settings_panel: Control = $SettingsPanel

func _ready() -> void:
	AudioManager.play_bgm("bgm_title")
	btn_play.pressed.connect(_on_play_pressed)
	btn_level_select.pressed.connect(_on_level_select_pressed)
	btn_settings.pressed.connect(_on_settings_pressed)
	btn_quit.pressed.connect(_on_quit_pressed)

	level_select_panel.visible = false
	settings_panel.visible = false

	# Hide quit button on web/mobile if desired, or keep as clean exit
	if OS.has_feature("web"):
		btn_quit.visible = false

func _on_play_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	# Start highest unlocked level or level 1
	GameManager.start_level(SaveManager.unlocked_levels)

func _on_level_select_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	level_select_panel.visible = true
	_update_level_select_buttons()

func _on_settings_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	settings_panel.visible = true

func _on_quit_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	get_tree().quit()

func _update_level_select_buttons() -> void:
	var container = $LevelSelectPanel/Panel/VBox/GridContainer
	for i in range(5):
		var lvl_num = i + 1
		var btn = container.get_child(i) as Button
		if btn:
			btn.disabled = (lvl_num > SaveManager.unlocked_levels)
			if not btn.is_connected("pressed", _on_level_button_pressed):
				btn.pressed.connect(_on_level_button_pressed.bind(lvl_num))

func _on_level_button_pressed(lvl_num: int) -> void:
	AudioManager.play_sfx("sfx_click")
	GameManager.start_level(lvl_num)
