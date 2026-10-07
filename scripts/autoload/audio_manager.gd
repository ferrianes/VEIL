extends Node

var sfx_pool: Array[AudioStreamPlayer] = []
var max_sfx_players: int = 8

var bgm_player_1: AudioStreamPlayer
var bgm_player_2: AudioStreamPlayer
var current_bgm_track: String = ""

var sfx_library: Dictionary = {}
var bgm_library: Dictionary = {}

func _ready() -> void:
	# Instantiate SFX pool
	for i in range(max_sfx_players):
		var asp = AudioStreamPlayer.new()
		asp.bus = "Master"
		add_child(asp)
		sfx_pool.append(asp)
	
	# Instantiate dual BGM players for crossfading
	bgm_player_1 = AudioStreamPlayer.new()
	bgm_player_1.bus = "Master"
	add_child(bgm_player_1)

	bgm_player_2 = AudioStreamPlayer.new()
	bgm_player_2.bus = "Master"
	add_child(bgm_player_2)

	_preload_audio()

func _preload_audio() -> void:
	var sfx_files = [
		"sfx_jump", "sfx_land", "sfx_attack", "sfx_hit", "sfx_kill",
		"sfx_switch_veil", "sfx_switch_real", "sfx_checkpoint",
		"sfx_damage", "sfx_boss_warn", "sfx_boss_slam", "sfx_click"
	]
	for name in sfx_files:
		var path = "res://assets/audio/" + name + ".wav"
		if ResourceLoader.exists(path):
			sfx_library[name] = load(path)

	var bgm_files = ["bgm_title", "bgm_real", "bgm_veil", "bgm_boss"]
	for name in bgm_files:
		var path = "res://assets/audio/" + name + ".wav"
		if ResourceLoader.exists(path):
			bgm_library[name] = load(path)

func play_sfx(sfx_name: String, pitch_range: float = 0.05) -> void:
	if not sfx_library.has(sfx_name):
		return
	
	var vol_db = linear_to_db(SaveManager.sfx_volume)
	if SaveManager.sfx_volume <= 0.01:
		vol_db = -80.0

	for asp in sfx_pool:
		if not asp.playing:
			asp.stream = sfx_library[sfx_name]
			asp.volume_db = vol_db
			asp.pitch_scale = 1.0 + randf_range(-pitch_range, pitch_range)
			asp.play()
			return
	
	# If all busy, steal first player
	var fallback = sfx_pool[0]
	fallback.stream = sfx_library[sfx_name]
	fallback.volume_db = vol_db
	fallback.pitch_scale = 1.0 + randf_range(-pitch_range, pitch_range)
	fallback.play()

func play_bgm(track_name: String, fade_time: float = 0.5) -> void:
	if current_bgm_track == track_name:
		return
	if not bgm_library.has(track_name):
		return
	
	current_bgm_track = track_name
	var target_vol = linear_to_db(SaveManager.music_volume)
	if SaveManager.music_volume <= 0.01:
		target_vol = -80.0

	var active_p = bgm_player_1 if not bgm_player_1.playing else bgm_player_2
	var inactive_p = bgm_player_2 if active_p == bgm_player_1 else bgm_player_1

	inactive_p.stream = bgm_library[track_name]
	inactive_p.volume_db = -40.0
	inactive_p.play()

	var tween = create_tween().set_parallel(true)
	tween.tween_property(inactive_p, "volume_db", target_vol, fade_time)
	if active_p.playing:
		tween.tween_property(active_p, "volume_db", -40.0, fade_time)
		tween.chain().tween_callback(active_p.stop)

func update_volumes() -> void:
	var m_vol = linear_to_db(SaveManager.music_volume)
	if SaveManager.music_volume <= 0.01:
		m_vol = -80.0
	if bgm_player_1.playing:
		bgm_player_1.volume_db = m_vol
	if bgm_player_2.playing:
		bgm_player_2.volume_db = m_vol
