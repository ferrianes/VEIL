extends Node

enum Dimension {
	REAL = 0,
	VEIL = 1
}

signal dimension_changed(new_dimension: Dimension)
signal dimension_switching(progress: float)

var current_dimension: Dimension = Dimension.REAL
var can_switch: bool = true
var switch_cooldown: float = 0.2
var _cooldown_timer: float = 0.0

var transition_overlay: CanvasLayer
var flash_rect: ColorRect

func _ready() -> void:
	_create_transition_overlay()

func _process(delta: float) -> void:
	if not can_switch:
		_cooldown_timer -= delta
		if _cooldown_timer <= 0.0:
			can_switch = true

func _create_transition_overlay() -> void:
	transition_overlay = CanvasLayer.new()
	transition_overlay.layer = 100
	add_child(transition_overlay)

	flash_rect = ColorRect.new()
	flash_rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	flash_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	flash_rect.color = Color(0, 0, 0, 0)
	transition_overlay.add_child(flash_rect)

func toggle_dimension(force: bool = false) -> void:
	if not can_switch and not force:
		return
	
	var target = Dimension.VEIL if current_dimension == Dimension.REAL else Dimension.REAL
	switch_to(target, force)

func switch_to(new_dim: Dimension, force: bool = false) -> void:
	if (not can_switch and not force) or new_dim == current_dimension:
		return

	can_switch = false
	_cooldown_timer = switch_cooldown
	current_dimension = new_dim

	# Play dimension SFX
	if new_dim == Dimension.VEIL:
		AudioManager.play_sfx("sfx_switch_veil")
	else:
		AudioManager.play_sfx("sfx_switch_real")

	# Subtle 60ms micro-pause / hitstop
	_do_dimension_feedback(new_dim)
	dimension_changed.emit(current_dimension)

func _do_dimension_feedback(dim: Dimension) -> void:
	# Visual Flash
	var flash_color = Color(0.8, 0.4, 1.0, 0.35) if dim == Dimension.VEIL else Color(0.4, 0.9, 0.8, 0.35)
	flash_rect.color = flash_color
	
	var tween = create_tween()
	tween.tween_property(flash_rect, "color", Color(flash_color.r, flash_color.g, flash_color.b, 0.0), 0.18)

func reset_to_real() -> void:
	current_dimension = Dimension.REAL
	can_switch = true
	_cooldown_timer = 0.0
	dimension_changed.emit(current_dimension)
