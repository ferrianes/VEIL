extends CanvasLayer

@onready var btn_left: TouchScreenButton = $Control/BottomLeft/BtnLeft
@onready var btn_right: TouchScreenButton = $Control/BottomLeft/BtnRight
@onready var btn_jump: TouchScreenButton = $Control/BottomRight/BtnJump
@onready var btn_attack: TouchScreenButton = $Control/BottomRight/BtnAttack
@onready var btn_veil: TouchScreenButton = $Control/BottomRight/BtnVeil
@onready var btn_pause: TouchScreenButton = $Control/TopRight/BtnPause

func _ready() -> void:
	# Ensure touch buttons trigger InputMap actions
	if btn_left:
		btn_left.action = "move_left"
		btn_left.passby_press = true
	if btn_right:
		btn_right.action = "move_right"
		btn_right.passby_press = true
	if btn_jump:
		btn_jump.action = "jump"
	if btn_attack:
		btn_attack.action = "attack"
	if btn_veil:
		btn_veil.action = "veil_switch"
	if btn_pause:
		btn_pause.action = "pause"
