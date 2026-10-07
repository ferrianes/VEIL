extends Control

@onready var music_slider: HSlider = $Panel/VBox/MusicHBox/MusicSlider
@onready var sfx_slider: HSlider = $Panel/VBox/SFXHBox/SFXSlider
@onready var shake_check: CheckBox = $Panel/VBox/ShakeHBox/ShakeCheck
@onready var btn_back: Button = $Panel/VBox/BtnBack

func _ready() -> void:
	if music_slider:
		music_slider.value = SaveManager.music_volume * 100.0
		music_slider.value_changed.connect(_on_music_changed)
	if sfx_slider:
		sfx_slider.value = SaveManager.sfx_volume * 100.0
		sfx_slider.value_changed.connect(_on_sfx_changed)
	if shake_check:
		shake_check.button_pressed = SaveManager.screen_shake_enabled
		shake_check.toggled.connect(_on_shake_toggled)
	if btn_back:
		btn_back.pressed.connect(_on_back_pressed)

func _on_music_changed(val: float) -> void:
	SaveManager.music_volume = val / 100.0
	AudioManager.update_volumes()
	SaveManager.save_game()

func _on_sfx_changed(val: float) -> void:
	SaveManager.sfx_volume = val / 100.0
	SaveManager.save_game()

func _on_shake_toggled(toggled_on: bool) -> void:
	SaveManager.screen_shake_enabled = toggled_on
	SaveManager.save_game()

func _on_back_pressed() -> void:
	AudioManager.play_sfx("sfx_click")
	visible = false
