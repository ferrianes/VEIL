extends Node

func _ready() -> void:
	print("[QA_TEST] Starting automated QA test suite for VEIL...")
	await get_tree().create_timer(0.1).timeout

	# 1. Test SaveManager
	print("[QA_TEST] 1. Testing SaveManager...")
	SaveManager.unlocked_levels = 1
	SaveManager.unlock_next_level(1)
	assert(SaveManager.unlocked_levels == 2, "Level unlock failed")
	SaveManager.save_game()
	SaveManager.load_save()
	assert(SaveManager.unlocked_levels == 2, "Save/load persistence failed")
	print("[QA_TEST] -> SaveManager OK")

	# 2. Test DimensionManager
	print("[QA_TEST] 2. Testing DimensionManager...")
	DimensionManager.reset_to_real()
	assert(DimensionManager.current_dimension == DimensionManager.Dimension.REAL, "Initial dimension is not REAL")
	DimensionManager.toggle_dimension(true)
	assert(DimensionManager.current_dimension == DimensionManager.Dimension.VEIL, "Dimension did not switch to VEIL")
	DimensionManager.toggle_dimension(true)
	assert(DimensionManager.current_dimension == DimensionManager.Dimension.REAL, "Dimension did not switch back to REAL")
	print("[QA_TEST] -> DimensionManager OK")

	# 3. Test Level Loading (Levels 1 to 5)
	print("[QA_TEST] 3. Testing Scene Loading for all 5 levels...")
	for lvl in range(1, 6):
		var path = "res://scenes/levels/level_0%d.tscn" % lvl
		var packed_scene = ResourceLoader.load(path) as PackedScene
		assert(packed_scene != null, "Failed to load %s" % path)
		var instance = packed_scene.instantiate()
		assert(instance != null, "Failed to instantiate %s" % path)
		get_tree().root.add_child(instance)
		await get_tree().create_timer(0.05).timeout
		instance.queue_free()
		await get_tree().create_timer(0.05).timeout
		print("[QA_TEST] -> Level 0%d Scene Loaded & Instantiated OK" % lvl)

	# 4. Test Player & Combat Entities
	print("[QA_TEST] 4. Testing Player entity & combat mechanics...")
	var player_scene = ResourceLoader.load("res://scenes/player/player.tscn") as PackedScene
	var player = player_scene.instantiate()
	get_tree().root.add_child(player)
	player.global_position = Vector2(100, 100)
	assert(player.current_hp == 3, "Player initial HP mismatch")
	player.take_damage(1, Vector2.ZERO)
	assert(player.current_hp == 2, "Player damage calculation failed")
	player.queue_free()
	print("[QA_TEST] -> Player entity combat mechanics OK")

	# 5. Test Warden Boss
	print("[QA_TEST] 5. Testing Warden Boss entity...")
	var warden_scene = ResourceLoader.load("res://scenes/bosses/warden.tscn") as PackedScene
	var warden = warden_scene.instantiate()
	get_tree().root.add_child(warden)
	assert(warden.current_hp == 12, "Warden initial HP mismatch")
	warden.take_damage(5, Vector2.ZERO)
	assert(warden.current_hp == 7, "Warden damage calculation failed")
	assert(warden.phase == 2, "Warden phase 2 transition failed")
	warden.queue_free()
	print("[QA_TEST] -> Warden Boss entity OK")

	print("\n==========================================")
	print("[QA_TEST] ALL 5 QA TEST SUITES PASSED DETERMINISTICALLY!")
	print("==========================================\n")
	get_tree().quit(0)
