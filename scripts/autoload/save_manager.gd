extends Node

const SAVE_PATH = "user://veil_save.json"

var unlocked_levels: int = 1
var completed_levels: Array = []
var music_volume: float = 0.8
var sfx_volume: float = 0.9
var screen_shake_enabled: bool = true
var vibration_enabled: bool = true

func _ready() -> void:
	load_save()

func save_game() -> void:
	var data = {
		"unlocked_levels": unlocked_levels,
		"completed_levels": completed_levels,
		"music_volume": music_volume,
		"sfx_volume": sfx_volume,
		"screen_shake_enabled": screen_shake_enabled,
		"vibration_enabled": vibration_enabled
	}
	var file = FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if file:
		file.store_string(JSON.stringify(data, "\t"))
		file.close()

func load_save() -> void:
	if not FileAccess.file_exists(SAVE_PATH):
		return
	var file = FileAccess.open(SAVE_PATH, FileAccess.READ)
	if file:
		var content = file.get_as_text()
		file.close()
		var json = JSON.new()
		if json.parse(content) == OK:
			var data = json.get_data()
			if data is Dictionary:
				unlocked_levels = int(data.get("unlocked_levels", 1))
				completed_levels = data.get("completed_levels", [])
				music_volume = float(data.get("music_volume", 0.8))
				sfx_volume = float(data.get("sfx_volume", 0.9))
				screen_shake_enabled = bool(data.get("screen_shake_enabled", true))
				vibration_enabled = bool(data.get("vibration_enabled", true))

func unlock_next_level(current_lvl: int) -> void:
	if not completed_levels.has(current_lvl):
		completed_levels.append(current_lvl)
	if current_lvl + 1 > unlocked_levels:
		unlocked_levels = mini(5, current_lvl + 1)
	save_game()
