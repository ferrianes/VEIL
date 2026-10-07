extends CanvasLayer

@onready var btn_resume: Button = $Control/CenterContainer/Panel/VBox/BtnResume
@onready var btn_restart: Button = $Control/CenterContainer/Panel/VBox/BtnRestart
@onready var btn_settings: Button = $Control/CenterContainer/Panel/VBox/BtnSettings
@onready var btn_menu: Button = $Control/CenterContainer/Panel/VBox/BtnMenu
@onready var settings_sub_panel: Control = $Control/SettingsSubPanel

func _ready() -> void:
	visible = false
	GameManager.game_paused.connect(_on_game_paused)
	btn_resume.pressed.connect(_on_resume_pressed)
	btn_restart.pressed.connect(_on_restart_pressed)
	btn_settings.pressed.connect(_on_settings_pressed)
	btn_menu.pressed.connect(_on_menu_pressed)
	if settings_sub_panel:
		settings_sub_panel.visible = false

func _on_game_paused(is_paused: bool) -> void:
	visible = is_paused
	if settings_sub_panel:
		settings_sub_panel.visible = false

func _on_resume_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	GameManager.toggle_pause()

func _on_restart_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	GameManager.restart_level()

func _on_settings_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	if settings_sub_panel:
		settings_sub_panel.visible = true

func _on_menu_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	if GameManager.is_game_paused:
		GameManager.toggle_pause()
	get_tree().change_scene_to_file("res://scenes/ui/main_menu.tscn")
