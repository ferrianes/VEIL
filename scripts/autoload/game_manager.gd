extends Node

signal player_health_changed(current_hp: int, max_hp: int)
signal level_completed(level_num: int)
signal game_paused(is_paused: bool)

var current_level_num: int = 1
var checkpoint_position: Vector2 = Vector2.ZERO
var has_checkpoint: bool = false
var is_game_paused: bool = false

var player_instance: Node = null

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	if DisplayServer.has_method("screen_set_orientation"):
		DisplayServer.screen_set_orientation(DisplayServer.SCREEN_SENSOR_LANDSCAPE)

func _input(event: InputEvent) -> void:
	if event.is_action_pressed("pause"):
		toggle_pause()
	elif event.is_action_pressed("restart"):
		restart_level()

func start_level(level_num: int) -> void:
	current_level_num = level_num
	has_checkpoint = false
	checkpoint_position = Vector2.ZERO
	DimensionManager.reset_to_real()
	var path = "res://scenes/levels/level_0%d.tscn" % level_num
	get_tree().change_scene_to_file(path)

func set_checkpoint(pos: Vector2) -> void:
	checkpoint_position = pos
	has_checkpoint = true
	AudioManager.play_sfx("sfx_checkpoint")

func respawn_player() -> void:
	DimensionManager.reset_to_real()
	if player_instance and is_instance_valid(player_instance):
		if has_checkpoint:
			player_instance.respawn_at(checkpoint_position)
		else:
			# Reload current scene cleanly
			get_tree().reload_current_scene()
	else:
		get_tree().reload_current_scene()

func player_died() -> void:
	AudioManager.play_sfx("sfx_damage")
	# Quick 0.6s delay before respawn or game over
	var timer = get_tree().create_timer(0.6)
	timer.timeout.connect(func():
		respawn_player()
	)

func finish_level() -> void:
	SaveManager.unlock_next_level(current_level_num)
	level_completed.emit(current_level_num)
	if current_level_num < 5:
		start_level(current_level_num + 1)
	else:
		# Beat the final boss! Return to main menu or win scene
		get_tree().change_scene_to_file("res://scenes/ui/main_menu.tscn")

func toggle_pause() -> void:
	var current_scene = get_tree().current_scene
	if current_scene and current_scene.name == "MainMenu":
		return
	is_game_paused = !is_game_paused
	get_tree().paused = is_game_paused
	game_paused.emit(is_game_paused)

func restart_level() -> void:
	if is_game_paused:
		toggle_pause()
	has_checkpoint = false
	DimensionManager.reset_to_real()
	get_tree().reload_current_scene()
