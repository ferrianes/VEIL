import math
from PIL import Image, ImageDraw

def create_player_sheet():
    # Frame size: 32x32, 8 frames wide, 6 rows (Idle 4f, Run 6f, Jump/Fall 4f, Attack 4f, Hurt/Death 4f, VeilShift 4f)
    # Total image size: 256 x 192
    W, H = 32, 32
    COLS, ROWS = 8, 6
    img = Image.new("RGBA", (W * COLS, H * ROWS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Color palette
    SKIN = (245, 210, 185, 255)
    HAIR_HOOD = (42, 46, 60, 255)
    CLOAK = (58, 80, 107, 255)
    CLOAK_DARK = (30, 45, 65, 255)
    SCARF_REAL = (66, 214, 196, 255) # Luminous teal
    SCARF_VEIL = (195, 80, 240, 255) # Luminous violet
    PANTS = (38, 35, 45, 255)
    BOOTS = (90, 60, 45, 255)
    BLADE_REAL = (255, 240, 150, 255)
    BLADE_VEIL = (220, 120, 255, 255)
    EYE = (90, 230, 255, 255)

    def draw_player_frame(col, row, pose, scarf_col=SCARF_REAL, blade_col=BLADE_REAL, alpha=255):
        ox = col * W
        oy = row * H
        # Base center: x=16, ground y=29
        bx = ox + 16
        by = oy + 29
        
        # Unpack pose offsets
        # pose: (body_y, body_squash, leg_l_x, leg_l_y, leg_r_x, leg_r_y, scarf_dx, scarf_dy, arm_angle, sword_state)
        by_off = pose.get("by", 0)
        leg_l = pose.get("leg_l", (-3, 0))
        leg_r = pose.get("leg_r", (3, 0))
        scarf_trail = pose.get("scarf", [(-2, -4), (-5, -5), (-8, -4)])
        sword_box = pose.get("sword", None)
        facing = pose.get("facing", 1)
        hood_tilt = pose.get("hood_tilt", 0)

        cy = by - 12 + by_off

        # Legs / Boots
        lx1, ly1 = bx + leg_l[0], by + leg_l[1]
        lx2, ly2 = bx + leg_r[0], by + leg_r[1]
        draw.line([bx - 2, cy + 6, lx1, ly1 - 3], fill=PANTS, width=2)
        draw.rectangle([lx1 - 2, ly1 - 3, lx1 + 1, ly1], fill=BOOTS)
        draw.line([bx + 2, cy + 6, lx2, ly2 - 3], fill=PANTS, width=2)
        draw.rectangle([lx2 - 1, ly2 - 3, lx2 + 2, ly2], fill=BOOTS)

        # Body / Tunic
        draw.rectangle([bx - 4, cy - 2, bx + 4, cy + 6], fill=CLOAK)
        draw.rectangle([bx - 3, cy, bx + 3, cy + 6], fill=CLOAK_DARK)
        # Belt
        draw.line([bx - 4, cy + 4, bx + 4, cy + 4], fill=BOOTS, width=1)
        draw.point((bx, cy + 4), fill=(255, 215, 0, 255))

        # Head / Hood
        hy = cy - 7 + hood_tilt
        draw.ellipse([bx - 5, hy - 5, bx + 5, hy + 4], fill=HAIR_HOOD)
        # Face opening
        face_x = bx + (1 if facing >= 0 else -3)
        draw.rectangle([face_x, hy - 2, face_x + 3, hy + 2], fill=SKIN)
        # Glowing eye
        draw.point((face_x + (2 if facing >= 0 else 0), hy - 1), fill=EYE)

        # Scarf (flows behind and around neck)
        draw.rectangle([bx - 4, cy - 3, bx + 4, cy - 1], fill=scarf_col)
        # Scarf tail
        sp = (bx - 2 * facing, cy - 2)
        for dx, dy in scarf_trail:
            np = (sp[0] + dx * facing, sp[1] + dy)
            draw.line([sp, np], fill=scarf_col, width=2)
            sp = np

        # Arms / Weapon
        if sword_box:
            # Draw sword slash or held sword
            sx1, sy1, sx2, sy2 = sword_box
            draw.line([ox + sx1, oy + sy1, ox + sx2, oy + sy2], fill=blade_col, width=2)
            draw.line([ox + sx1, oy + sy1, ox + sx2, oy + sy2], fill=(255, 255, 255, 200), width=1)
            # Arm
            draw.line([bx + 2 * facing, cy, ox + sx1, oy + sy1], fill=CLOAK, width=2)
        else:
            # Idle/run arm
            arm_x = bx + 3 * facing
            draw.line([bx + 1 * facing, cy, arm_x, cy + 4], fill=CLOAK, width=2)

    # Row 0: Idle (4 frames)
    for i in range(4):
        breath = -1 if (i == 1 or i == 2) else 0
        scarf_wave = [(-2, -3 - breath), (-5, -4 - i % 2), (-8, -3 - i % 2)]
        pose = {"by": breath, "leg_l": (-3, 0), "leg_r": (3, 0), "scarf": scarf_wave}
        draw_player_frame(i, 0, pose)

    # Row 1: Run (6 frames)
    run_legs = [
        ((-4, -1), (4, -4)),
        ((-6, -3), (2, 0)),
        ((-2, 0), (-3, -3)),
        ((4, -4), (-4, -1)),
        ((2, 0), (-6, -3)),
        ((-3, -3), (-2, 0)),
    ]
    for i in range(6):
        pose = {
            "by": -1 if (i % 3 == 0) else 0,
            "leg_l": run_legs[i][0],
            "leg_r": run_legs[i][1],
            "scarf": [(-3, -2), (-7, -3 + (i % 2) * 2), (-11, -2 - (i % 2) * 2)],
            "hood_tilt": 1
        }
        draw_player_frame(i, 1, pose)

    # Row 2: Jump & Fall & Land (4 frames)
    # 0: Jump rise, 1: Peak, 2: Fall, 3: Land
    jump_poses = [
        {"by": -3, "leg_l": (-2, -3), "leg_r": (2, -1), "scarf": [(-2, 2), (-5, 5), (-7, 8)]},
        {"by": -2, "leg_l": (-3, -1), "leg_r": (3, -1), "scarf": [(-3, 0), (-7, -1), (-10, 0)]},
        {"by": -1, "leg_l": (-1, 0), "leg_r": (1, 1), "scarf": [(-2, -4), (-4, -7), (-6, -10)]},
        {"by": 2, "leg_l": (-5, 0), "leg_r": (5, 0), "scarf": [(-3, -1), (-6, -2), (-9, -1)]},
    ]
    for i in range(4):
        draw_player_frame(i, 2, jump_poses[i])

    # Row 3: Attack / Slash (4 frames)
    attack_poses = [
        {"by": 0, "leg_l": (-4, 0), "leg_r": (3, 0), "sword": (10, 18, 6, 8), "scarf": [(-2, -3), (-5, -4), (-8, -3)]},
        {"by": 0, "leg_l": (-5, 0), "leg_r": (4, 0), "sword": (18, 14, 30, 14), "scarf": [(-3, -2), (-7, -1), (-10, 0)]},
        {"by": 1, "leg_l": (-5, 0), "leg_r": (5, 0), "sword": (20, 20, 28, 26), "scarf": [(-2, -3), (-6, -4), (-9, -3)]},
        {"by": 0, "leg_l": (-3, 0), "leg_r": (3, 0), "sword": (16, 22, 14, 28), "scarf": [(-2, -4), (-5, -5), (-8, -4)]},
    ]
    for i in range(4):
        draw_player_frame(i, 3, attack_poses[i])
        # Add weapon slash arc effect on frame 1 and 2
        if i == 1:
            ox = i * W
            oy = 3 * H
            draw.arc([ox + 16, oy + 4, ox + 32, oy + 26], start=280, end=70, fill=(255, 255, 255, 220), width=2)
            draw.arc([ox + 18, oy + 6, ox + 30, oy + 24], start=290, end=60, fill=SCARF_REAL, width=2)

    # Row 4: Hurt & Death (4 frames)
    hurt_poses = [
        {"by": -1, "leg_l": (-2, 0), "leg_r": (4, 0), "facing": -1, "scarf": [(2, -3), (5, -4), (8, -2)]},
        {"by": 2, "leg_l": (-4, 0), "leg_r": (3, 0), "facing": -1, "scarf": [(3, -2), (6, -2), (9, 0)]},
        {"by": 6, "leg_l": (-6, 0), "leg_r": (2, 0), "facing": -1, "scarf": [(4, 0), (7, 2), (10, 3)]},
        {"by": 10, "leg_l": (-8, 0), "leg_r": (-2, 0), "facing": -1, "scarf": [(4, 2), (8, 3), (12, 3)]},
    ]
    for i in range(4):
        draw_player_frame(i, 4, hurt_poses[i], scarf_col=(255, 100, 100, 255))

    # Row 5: Veil Transition & Surge (4 frames)
    for i in range(4):
        scarf_glow = SCARF_VEIL if i >= 2 else SCARF_REAL
        blade_glow = BLADE_VEIL if i >= 2 else BLADE_REAL
        pose = {
            "by": -2 if i % 2 == 1 else 0,
            "leg_l": (-3, 0),
            "leg_r": (3, 0),
            "scarf": [(-3, -5 - i), (-6, -8 - i * 2), (-9, -12 - i * 2)],
            "sword": (18, 14, 26, 6) if i >= 2 else None
        }
        draw_player_frame(i, 5, pose, scarf_col=scarf_glow, blade_col=blade_glow)
        # Runic flare
        ox = i * W + 16
        oy = 5 * H + 16
        r = 6 + i * 3
        draw.ellipse([ox - r, oy - r, ox + r, oy + r], outline=(180, 100, 255, 180 - i * 30), width=1)

    img.save("/home/ferrianes/Code/VEIL/assets/characters/player_sheet.png")
    print("Saved player_sheet.png (256x192)")

def create_enemy_sheets():
    # 1. Stalker Sheet: 32x32 per frame, 4 rows (Idle 4f, Run 4f, Attack 4f, Death 4f) -> 128x128
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    BODY = (40, 35, 50, 255)
    BODY_ACC = (90, 40, 80, 255)
    EYE = (255, 40, 80, 255)
    CLAW = (200, 180, 220, 255)

    for row in range(4):
        for col in range(4):
            ox = col * 32
            oy = row * 32
            bx, by = ox + 16, oy + 24
            
            if row == 0: # Idle
                off = -1 if (col == 1 or col == 2) else 0
                draw.ellipse([bx - 8, by - 12 + off, bx + 8, by - 2 + off], fill=BODY)
                draw.polygon([(bx + 4, by - 10 + off), (bx + 11, by - 6 + off), (bx + 4, by - 2 + off)], fill=BODY_ACC)
                draw.point((bx + 8, by - 7 + off), fill=EYE)
                # 4 legs
                draw.line([bx - 6, by - 4, bx - 8, by], fill=BODY, width=2)
                draw.line([bx - 2, by - 4, bx - 3, by], fill=BODY, width=2)
                draw.line([bx + 3, by - 4, bx + 4, by], fill=BODY, width=2)
                draw.line([bx + 7, by - 4, bx + 9, by], fill=BODY, width=2)
            elif row == 1: # Run
                leg_shift = [(4, -2, -4, 2), (-3, 2, 4, -2), (-5, -2, 3, 2), (2, 2, -5, -2)][col]
                draw.ellipse([bx - 9, by - 13, bx + 7, by - 3], fill=BODY)
                draw.polygon([(bx + 3, by - 11), (bx + 12, by - 7), (bx + 3, by - 3)], fill=BODY_ACC)
                draw.point((bx + 9, by - 8), fill=EYE)
                draw.line([bx - 6, by - 4, bx - 6 + leg_shift[0], by + leg_shift[1]], fill=BODY, width=2)
                draw.line([bx + 6, by - 4, bx + 6 + leg_shift[2], by + leg_shift[3]], fill=BODY, width=2)
            elif row == 2: # Attack / Pounce
                pounce_x = [0, 4, 8, 2][col]
                pounce_y = [0, -3, 2, 0][col]
                draw.ellipse([bx - 8 + pounce_x, by - 12 + pounce_y, bx + 8 + pounce_x, by - 2 + pounce_y], fill=BODY)
                draw.polygon([(bx + 4 + pounce_x, by - 11 + pounce_y), (bx + 14 + pounce_x, by - 7 + pounce_y), (bx + 4 + pounce_x, by - 3 + pounce_y)], fill=BODY_ACC)
                draw.point((bx + 11 + pounce_x, by - 7 + pounce_y), fill=EYE)
                # Claw swipe
                if col >= 1:
                    draw.line([bx + 10 + pounce_x, by - 10, bx + 15 + pounce_x, by + 2], fill=CLAW, width=2)
            elif row == 3: # Death
                fade = 255 - col * 60
                draw.ellipse([bx - 8 - col * 2, by - 6 + col * 2, bx + 8 + col * 2, by + 2], fill=(BODY[0], BODY[1], BODY[2], fade))
                draw.point((bx + 4, by - 2), fill=(EYE[0], EYE[1], EYE[2], fade))

    img.save("/home/ferrianes/Code/VEIL/assets/enemies/stalker_sheet.png")

    # 2. Wisp Sheet (Veil Entity): 32x32 per frame, 4 rows (Hover 4f, Dash/Attack 4f, GlowPulse 4f, Dissipate 4f) -> 128x128
    img_w = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_w = ImageDraw.Draw(img_w)
    CORE_V = (220, 140, 255, 255)
    RING_V = (140, 60, 230, 200)
    FLAME_V = (60, 220, 255, 220)

    for row in range(4):
        for col in range(4):
            ox = col * 32
            oy = row * 32
            bx, by = ox + 16, oy + 16
            pulse = math.sin(col * math.pi / 2) * 2
            
            if row == 0: # Hover
                draw_w.ellipse([bx - 7 - pulse, by - 7 - pulse, bx + 7 + pulse, by + 7 + pulse], fill=RING_V)
                draw_w.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=CORE_V)
                draw_w.point((bx + 1, by - 1), fill=(255, 255, 255, 255))
                # Tail flames
                draw_w.line([bx, by + 4, bx - 3 + col, by + 12], fill=FLAME_V, width=2)
            elif row == 1: # Dash
                draw_w.ellipse([bx - 9, by - 5, bx + 9, by + 5], fill=RING_V)
                draw_w.ellipse([bx - 4 + col * 2, by - 3, bx + 4 + col * 2, by + 3], fill=CORE_V)
                draw_w.line([bx - 10, by, bx - 18, by], fill=FLAME_V, width=2)
            elif row == 2: # GlowPulse (Telegraph Attack)
                r = 10 + col * 2
                draw_w.ellipse([bx - r, by - r, bx + r, by + r], outline=FLAME_V, width=1)
                draw_w.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=CORE_V)
            elif row == 3: # Dissipate
                fade = 255 - col * 60
                r = 4 + col * 3
                draw_w.ellipse([bx - r, by - r, bx + r, by + r], outline=(CORE_V[0], CORE_V[1], CORE_V[2], fade), width=1)

    img_w.save("/home/ferrianes/Code/VEIL/assets/enemies/wisp_sheet.png")

    # 3. Guardian Sheet: 48x48 per frame, 4 rows (Idle 4f, Walk 4f, Slam 4f, Break 4f) -> 192x192
    img_g = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
    draw_g = ImageDraw.Draw(img_g)
    G_STONE = (75, 80, 95, 255)
    G_STONE_DARK = (45, 50, 62, 255)
    G_RUNE = (80, 240, 210, 255)
    G_MOSS = (55, 95, 60, 255)

    for row in range(4):
        for col in range(4):
            ox = col * 48
            oy = row * 48
            bx, by = ox + 24, oy + 42
            
            if row == 0: # Idle
                breath = -1 if (col == 1 or col == 2) else 0
                # Legs
                draw_g.rectangle([bx - 10, by - 10, bx - 3, by], fill=G_STONE_DARK)
                draw_g.rectangle([bx + 3, by - 10, bx + 10, by], fill=G_STONE_DARK)
                # Torso
                draw_g.rectangle([bx - 14, by - 30 + breath, bx + 14, by - 10 + breath], fill=G_STONE)
                draw_g.rectangle([bx - 10, by - 26 + breath, bx + 10, by - 14 + breath], fill=G_STONE_DARK)
                # Core Rune
                draw_g.rectangle([bx - 3, by - 22 + breath, bx + 3, by - 16 + breath], fill=G_RUNE)
                # Head
                draw_g.rectangle([bx - 6, by - 38 + breath, bx + 6, by - 30 + breath], fill=G_STONE)
                draw_g.point((bx + 2, by - 34 + breath), fill=G_RUNE)
                # Shoulder / Hammer
                draw_g.rectangle([bx - 18, by - 32 + breath, bx - 13, by - 24 + breath], fill=G_MOSS)
                draw_g.rectangle([bx + 13, by - 32 + breath, bx + 18, by - 24 + breath], fill=G_MOSS)
                draw_g.line([bx + 16, by - 24 + breath, bx + 16, by - 2], fill=(120, 100, 80, 255), width=3)
                draw_g.rectangle([bx + 11, by - 8, bx + 21, by + 2], fill=G_STONE)
            elif row == 1: # Walk
                step = [(-2, 2), (0, 0), (2, -2), (0, 0)][col]
                draw_g.rectangle([bx - 10 + step[0], by - 10, bx - 3 + step[0], by], fill=G_STONE_DARK)
                draw_g.rectangle([bx + 3 + step[1], by - 10, bx + 10 + step[1], by], fill=G_STONE_DARK)
                draw_g.rectangle([bx - 14, by - 30, bx + 14, by - 10], fill=G_STONE)
                draw_g.rectangle([bx - 3, by - 22, bx + 3, by - 16], fill=G_RUNE)
                draw_g.rectangle([bx - 6, by - 38, bx + 6, by - 30], fill=G_STONE)
                draw_g.line([bx + 16, by - 24, bx + 16, by - 2], fill=(120, 100, 80, 255), width=3)
                draw_g.rectangle([bx + 11, by - 8, bx + 21, by + 2], fill=G_STONE)
            elif row == 2: # Slam attack
                hammer_poses = [
                    (bx + 14, by - 36, bx + 24, by - 44), # Windup up
                    (bx + 10, by - 40, bx + 26, by - 48), # Top peak
                    (bx + 12, by - 10, bx + 28, by),      # Slam down!
                    (bx + 12, by - 6, bx + 28, by + 2),   # Impact hold
                ]
                draw_g.rectangle([bx - 14, by - 28, bx + 14, by - 10], fill=G_STONE)
                draw_g.rectangle([bx - 3, by - 20, bx + 3, by - 14], fill=(255, 120, 40, 255) if col >= 2 else G_RUNE)
                draw_g.rectangle([bx - 6, by - 36, bx + 6, by - 28], fill=G_STONE)
                hx1, hy1, hx2, hy2 = hammer_poses[col]
                draw_g.line([bx + 10, by - 20, hx1, hy1], fill=(120, 100, 80, 255), width=3)
                draw_g.rectangle([hx1 - 4, hy1 - 6, hx2 + 4, hy2 + 6], fill=G_STONE)
                if col == 2: # Shockwave
                    draw_g.arc([bx + 15, by - 10, bx + 45, by + 10], start=180, end=360, fill=(255, 200, 80, 255), width=3)
            elif row == 3: # Break / Crumble
                fade = 255 - col * 60
                draw_g.rectangle([bx - 16, by - 16 + col * 4, bx - 2, by], fill=(G_STONE[0], G_STONE[1], G_STONE[2], fade))
                draw_g.rectangle([bx + 2, by - 12 + col * 3, bx + 16, by], fill=(G_STONE_DARK[0], G_STONE_DARK[1], G_STONE_DARK[2], fade))

    img_g.save("/home/ferrianes/Code/VEIL/assets/enemies/guardian_sheet.png")

    # 4. Warden Boss Sheet: 64x64 per frame, 4 rows (Float/Idle 4f, RiftSlash 4f, DualBeam 4f, Defeated 4f) -> 256x256
    img_b = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw_b = ImageDraw.Draw(img_b)
    W_ARMOR = (30, 25, 42, 255)
    W_GOLD = (230, 180, 60, 255)
    W_REAL_RUNE = (80, 230, 180, 255)
    W_VEIL_RUNE = (200, 80, 255, 255)

    for row in range(4):
        for col in range(4):
            ox = col * 64
            oy = row * 64
            bx, by = ox + 32, oy + 42
            hover = int(math.sin(col * math.pi / 2) * 3)

            if row == 0: # Float / Hover Idle
                # Wings
                draw_b.polygon([(bx - 12, by - 24 + hover), (bx - 28, by - 40 + hover), (bx - 24, by - 12 + hover)], fill=(120, 60, 180, 180))
                draw_b.polygon([(bx + 12, by - 24 + hover), (bx + 28, by - 40 + hover), (bx + 24, by - 12 + hover)], fill=(60, 180, 160, 180))
                # Body / Robe
                draw_b.polygon([(bx - 14, by - 28 + hover), (bx + 14, by - 28 + hover), (bx + 8, by + 12 + hover), (bx - 8, by + 12 + hover)], fill=W_ARMOR)
                # Split mask
                draw_b.rectangle([bx - 8, by - 40 + hover, bx - 1, by - 28 + hover], fill=(220, 220, 230, 255))
                draw_b.rectangle([bx, by - 40 + hover, bx + 7, by - 28 + hover], fill=(60, 40, 80, 255))
                draw_b.point((bx - 4, by - 34 + hover), fill=W_REAL_RUNE)
                draw_b.point((bx + 3, by - 34 + hover), fill=W_VEIL_RUNE)
                # Floating scythe / catalyst
                draw_b.line([bx + 18, by - 36 + hover, bx + 22, by + 4 + hover], fill=W_GOLD, width=2)
                draw_b.arc([bx + 14, by - 46 + hover, bx + 32, by - 28 + hover], start=160, end=340, fill=W_VEIL_RUNE, width=2)
            elif row == 1: # Rift Slash
                draw_b.polygon([(bx - 14, by - 28), (bx + 14, by - 28), (bx + 8, by + 12), (bx - 8, by + 12)], fill=W_ARMOR)
                draw_b.rectangle([bx - 8, by - 40, bx + 7, by - 28], fill=W_ARMOR)
                # Scythe swing arc
                if col >= 1:
                    draw_b.arc([bx - 26, by - 40, bx + 30, by + 16], start=200 - col * 30, end=40 + col * 30, fill=W_VEIL_RUNE, width=3)
            elif row == 2: # Dual Beam Attack
                draw_b.polygon([(bx - 14, by - 28), (bx + 14, by - 28), (bx + 8, by + 12), (bx - 8, by + 12)], fill=W_ARMOR)
                # Beams shooting left & right
                beam_w = 4 + col * 4
                draw_b.rectangle([ox + 2, by - 16, bx - 14, by - 16 + beam_w], fill=W_REAL_RUNE)
                draw_b.rectangle([bx + 14, by - 16, ox + 62, by - 16 + beam_w], fill=W_VEIL_RUNE)
            elif row == 3: # Defeated
                fade = 255 - col * 60
                draw_b.polygon([(bx - 12, by - 18 + col * 4), (bx + 12, by - 18 + col * 4), (bx + 6, by + 12), (bx - 6, by + 12)], fill=(W_ARMOR[0], W_ARMOR[1], W_ARMOR[2], fade))

    img_b.save("/home/ferrianes/Code/VEIL/assets/bosses/warden_sheet.png")
    print("Saved all enemy and boss sheets")

def create_tiles_and_environments():
    # Tile size: 16x16, Tilemap texture: 128x128 (8x8 tiles)
    # 1. Real World Tiles
    img_real = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_r = ImageDraw.Draw(img_real)
    STONE_TOP = (110, 145, 105, 255)
    STONE_MID = (90, 85, 75, 255)
    STONE_DARK = (65, 60, 52, 255)
    GRASS_HIGHLIGHT = (160, 205, 115, 255)

    for ty in range(8):
        for tx in range(8):
            ox, oy = tx * 16, ty * 16
            if ty == 0: # Top Grass / Moss Platforms
                draw_r.rectangle([ox, oy + 4, ox + 15, oy + 15], fill=STONE_MID)
                draw_r.rectangle([ox, oy + 2, ox + 15, oy + 6], fill=STONE_TOP)
                # Grass blades
                for gx in range(0, 16, 3):
                    draw_r.line([ox + gx, oy + 4, ox + gx + 1, oy], fill=GRASS_HIGHLIGHT)
            elif ty == 1: # Solid Under-Stone
                draw_r.rectangle([ox, oy, ox + 15, oy + 15], fill=STONE_MID)
                draw_r.rectangle([ox + 1, oy + 1, ox + 7, oy + 7], fill=STONE_DARK)
                draw_r.rectangle([ox + 9, oy + 9, ox + 14, oy + 14], fill=STONE_DARK)
            elif ty == 2: # Ancient Pillar / Ruin Brick
                draw_r.rectangle([ox + 2, oy, ox + 13, oy + 15], fill=(130, 120, 105, 255))
                draw_r.line([ox + 2, oy + 5, ox + 13, oy + 5], fill=STONE_DARK)
                draw_r.line([ox + 2, oy + 11, ox + 13, oy + 11], fill=STONE_DARK)
            elif ty == 3: # Wooden / Vine Bridge
                draw_r.rectangle([ox, oy + 5, ox + 15, oy + 10], fill=(120, 85, 55, 255))
                draw_r.line([ox + 3, oy + 5, ox + 3, oy + 10], fill=(70, 45, 25, 255))
                draw_r.line([ox + 11, oy + 5, ox + 11, oy + 10], fill=(70, 45, 25, 255))

    img_real.save("/home/ferrianes/Code/VEIL/assets/environments/real_tiles.png")

    # 2. Veil World Tiles
    img_veil = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_v = ImageDraw.Draw(img_veil)
    V_CRYSTAL_TOP = (160, 70, 230, 255)
    V_CRYSTAL_MID = (35, 25, 50, 255)
    V_CRYSTAL_DARK = (20, 15, 30, 255)
    V_GLOW = (70, 240, 255, 255)

    for ty in range(8):
        for tx in range(8):
            ox, oy = tx * 16, ty * 16
            if ty == 0: # Corrupted Top Crystalline Platform
                draw_v.rectangle([ox, oy + 4, ox + 15, oy + 15], fill=V_CRYSTAL_MID)
                draw_v.rectangle([ox, oy + 2, ox + 15, oy + 5], fill=V_CRYSTAL_TOP)
                # Glowing cracks
                draw_v.line([ox + 2, oy + 4, ox + 6, oy + 2], fill=V_GLOW)
                draw_v.line([ox + 10, oy + 3, ox + 14, oy + 5], fill=V_GLOW)
            elif ty == 1: # Solid Obsidian
                draw_v.rectangle([ox, oy, ox + 15, oy + 15], fill=V_CRYSTAL_MID)
                draw_v.polygon([(ox + 2, oy + 2), (ox + 8, oy + 4), (ox + 4, oy + 10)], fill=V_CRYSTAL_DARK)
                draw_v.line([ox + 6, oy + 6, ox + 12, oy + 12], fill=V_CRYSTAL_TOP)
            elif ty == 2: # Astral Obelisk
                draw_v.rectangle([ox + 2, oy, ox + 13, oy + 15], fill=(45, 30, 65, 255))
                draw_v.line([ox + 7, oy, ox + 7, oy + 15], fill=V_GLOW)
            elif ty == 3: # Floating Astral Bridge
                draw_v.rectangle([ox + 1, oy + 6, ox + 14, oy + 9], fill=(90, 40, 140, 220))
                draw_v.line([ox, oy + 7, ox + 15, oy + 7], fill=V_GLOW)

    img_veil.save("/home/ferrianes/Code/VEIL/assets/environments/veil_tiles.png")

    # 3. Parallax Backgrounds (640x360 each)
    # Real Far: Warm gradient sky with distant golden mountains and ancient canopy
    bg_rf = Image.new("RGB", (640, 360), (35, 55, 65))
    draw_rf = ImageDraw.Draw(bg_rf)
    for y in range(360):
        t = y / 360.0
        # Warm golden-blue gradient
        r = int(35 + (240 - 35) * (t ** 2) * 0.7)
        g = int(55 + (180 - 55) * (t ** 1.5) * 0.8)
        b = int(75 + (120 - 75) * t)
        draw_rf.line([(0, y), (639, y)], fill=(r, g, b))
    # Sun disk
    draw_rf.ellipse([450, 60, 530, 140], fill=(255, 245, 200))
    # Distant mountain silhouettes (seamless loop at y=200)
    draw_rf.polygon([(0, 200), (120, 160), (280, 250), (420, 140), (560, 230), (640, 200), (640, 360), (0, 360)], fill=(70, 95, 90))
    bg_rf.save("/home/ferrianes/Code/VEIL/assets/environments/real_bg_far.png")

    # Real Mid: Forest trees, ancient arches
    bg_rm = Image.new("RGBA", (640, 360), (0, 0, 0, 0))
    draw_rm = ImageDraw.Draw(bg_rm)
    # Trees & foliage
    for tx in range(0, 640, 90):
        draw_rm.rectangle([tx + 20, 120, tx + 45, 360], fill=(45, 65, 55, 230))
        draw_rm.ellipse([tx - 10, 60, tx + 75, 180], fill=(55, 95, 70, 230))
        draw_rm.ellipse([tx + 5, 80, tx + 60, 160], fill=(75, 125, 85, 200))
    # Ancient stone arch in midground
    draw_rm.arc([220, 140, 420, 360], start=180, end=360, fill=(70, 75, 70, 240), width=16)
    bg_rm.save("/home/ferrianes/Code/VEIL/assets/environments/real_bg_mid.png")

    # Veil Far: Deep violet sky with swirling cosmic rift and jagged dark spires
    bg_vf = Image.new("RGB", (640, 360), (12, 8, 22))
    draw_vf = ImageDraw.Draw(bg_vf)
    for y in range(360):
        t = y / 360.0
        r = int(15 + 60 * t)
        g = int(8 + 20 * t)
        b = int(28 + 90 * t)
        draw_vf.line([(0, y), (639, y)], fill=(r, g, b))
    # Cosmic rift
    draw_vf.ellipse([260, 40, 380, 160], outline=(180, 80, 255), width=4)
    draw_vf.ellipse([290, 70, 350, 130], fill=(70, 240, 255))
    # Jagged dark spires (seamless loop at y=240)
    draw_vf.polygon([(0, 240), (90, 140), (170, 280), (310, 110), (450, 270), (540, 130), (640, 240), (640, 360), (0, 360)], fill=(32, 20, 48))
    bg_vf.save("/home/ferrianes/Code/VEIL/assets/environments/veil_bg_far.png")

    # Veil Mid: Floating monoliths, corrupted tendrils
    bg_vm = Image.new("RGBA", (640, 360), (0, 0, 0, 0))
    draw_vm = ImageDraw.Draw(bg_vm)
    for mx in range(30, 640, 120):
        # Floating diamond shards
        draw_vm.polygon([(mx, 100), (mx + 20, 60), (mx + 40, 100), (mx + 20, 140)], fill=(50, 30, 75, 230))
        draw_vm.line([(mx + 20, 60), (mx + 20, 140)], fill=(120, 240, 255, 200), width=2)
        # Twisted tendrils
        draw_vm.arc([mx - 10, 180, mx + 50, 360], start=220, end=350, fill=(40, 20, 60, 220), width=10)
    bg_vm.save("/home/ferrianes/Code/VEIL/assets/environments/veil_bg_mid.png")

    # 4. Interactive Props & Hazards (64x64 sheet)
    # Checkpoint (Real & Veil), Spikes (Real & Veil), Dimension Crystal, Portal Goal
    img_props = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_p = ImageDraw.Draw(img_props)
    
    # Checkpoint Inactive / Active (32x32 at 0,0 and 32,0)
    # Inactive totem
    draw_p.rectangle([12, 10, 20, 30], fill=(80, 80, 85, 255))
    draw_p.polygon([(16, 2), (24, 10), (8, 10)], fill=(60, 60, 65, 255))
    # Active totem (glowing)
    draw_p.rectangle([44, 10, 52, 30], fill=(90, 100, 110, 255))
    draw_p.polygon([(48, 2), (56, 10), (40, 10)], fill=(70, 240, 200, 255))
    draw_p.ellipse([45, 14, 51, 20], fill=(255, 255, 255, 255))

    # Spikes Real (32x16 at 0, 32) & Spikes Veil (32x16 at 32, 32)
    for i in range(4):
        sx = i * 8
        draw_p.polygon([(sx, 48), (sx + 4, 34), (sx + 8, 48)], fill=(130, 130, 135, 255), outline=(90, 90, 95, 255))
        draw_p.polygon([(32 + sx, 48), (32 + sx + 4, 32), (32 + sx + 8, 48)], fill=(160, 60, 210, 255), outline=(70, 240, 255, 255))

    # Dimension Crystal (32x32 at 64, 0)
    draw_p.polygon([(80, 4), (92, 16), (80, 28), (68, 16)], fill=(180, 90, 255, 230), outline=(240, 210, 255, 255))
    draw_p.polygon([(80, 8), (87, 16), (80, 24), (73, 16)], fill=(255, 255, 255, 240))

    # Portal Goal (32x48 at 0, 64)
    draw_p.ellipse([4, 68, 28, 110], fill=(40, 20, 60, 240), outline=(80, 240, 220, 255), width=2)
    draw_p.ellipse([8, 74, 24, 104], fill=(70, 220, 255, 200), outline=(220, 140, 255, 255), width=2)

    img_props.save("/home/ferrianes/Code/VEIL/assets/environments/props.png")
    print("Saved all tiles, backgrounds, and props")

def create_ui_assets():
    # Touch buttons (64x64 each, translucent with clean glowing iconography)
    # Left, Right, Jump, Veil, Attack, Pause
    def make_btn(name, symbol_fn, bg_col=(30, 35, 48, 180), border_col=(100, 200, 240, 220)):
        img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        # Rounded box / circle
        draw.ellipse([3, 3, 60, 60], fill=bg_col, outline=border_col, width=3)
        symbol_fn(draw)
        img.save(f"/home/ferrianes/Code/VEIL/assets/ui/{name}.png")

    # Left Arrow
    make_btn("touch_left", lambda d: d.polygon([(42, 18), (20, 32), (42, 46)], fill=(240, 245, 255, 240)))
    # Right Arrow
    make_btn("touch_right", lambda d: d.polygon([(22, 18), (44, 32), (22, 46)], fill=(240, 245, 255, 240)))
    # Jump (Up Arrow / Spring)
    make_btn("touch_jump", lambda d: (
        d.polygon([(32, 16), (18, 34), (46, 34)], fill=(120, 240, 180, 240)),
        d.rectangle([28, 34, 36, 46], fill=(120, 240, 180, 240))
    ), border_col=(120, 240, 180, 240))
    # Attack (Sword blade)
    make_btn("touch_attack", lambda d: (
        d.line([(20, 44), (44, 20)], fill=(255, 220, 100, 240), width=4),
        d.line([(24, 48), (16, 40)], fill=(255, 180, 80, 240), width=4),
        d.line([(40, 16), (48, 24)], fill=(255, 255, 255, 255), width=2)
    ), border_col=(255, 200, 80, 240))
    # Veil Dimension Switch (Dual Yin-Yang / Astral Core)
    make_btn("touch_veil", lambda d: (
        d.ellipse([18, 18, 46, 46], fill=(180, 80, 255, 200), outline=(240, 160, 255, 255), width=2),
        d.ellipse([26, 26, 38, 38], fill=(70, 240, 255, 240))
    ), bg_col=(45, 20, 60, 200), border_col=(200, 90, 255, 255))
    # Pause Button (smaller 48x48)
    img_p = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    draw_p = ImageDraw.Draw(img_p)
    draw_p.ellipse([2, 2, 45, 45], fill=(25, 25, 35, 180), outline=(160, 170, 190, 200), width=2)
    draw_p.rectangle([16, 14, 20, 34], fill=(240, 245, 255, 240))
    draw_p.rectangle([28, 14, 32, 34], fill=(240, 245, 255, 240))
    img_p.save("/home/ferrianes/Code/VEIL/assets/ui/touch_pause.png")

    # UI Panel 9-patch base (64x64)
    img_panel = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    dp = ImageDraw.Draw(img_panel)
    dp.rectangle([2, 2, 61, 61], fill=(20, 22, 32, 235), outline=(70, 140, 180, 220), width=2)
    dp.rectangle([6, 6, 57, 57], outline=(40, 70, 95, 160), width=1)
    img_panel.save("/home/ferrianes/Code/VEIL/assets/ui/ui_panel.png")

    # UI Button 9-patch base (64x32)
    img_btn = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    db = ImageDraw.Draw(img_btn)
    db.rectangle([1, 1, 62, 30], fill=(35, 45, 65, 240), outline=(80, 190, 230, 240), width=2)
    db.line([2, 2, 61, 2], fill=(140, 220, 255, 200))
    img_btn.save("/home/ferrianes/Code/VEIL/assets/ui/ui_button.png")

    # Health Bar Frame and Fill (96x16)
    img_hf = Image.new("RGBA", (96, 16), (0, 0, 0, 0))
    dhf = ImageDraw.Draw(img_hf)
    dhf.rectangle([0, 0, 95, 15], fill=(15, 18, 25, 220), outline=(90, 110, 140, 240), width=2)
    img_hf.save("/home/ferrianes/Code/VEIL/assets/ui/ui_bar_frame.png")

    img_hfill = Image.new("RGBA", (92, 12), (0, 0, 0, 0))
    dhfill = ImageDraw.Draw(img_hfill)
    dhfill.rectangle([0, 0, 91, 11], fill=(60, 220, 140, 255))
    dhfill.line([0, 0, 91, 0], fill=(160, 255, 200, 255))
    img_hfill.save("/home/ferrianes/Code/VEIL/assets/ui/ui_bar_fill.png")

    print("Saved all UI assets")

if __name__ == "__main__":
    create_player_sheet()
    create_enemy_sheets()
    create_tiles_and_environments()
    create_ui_assets()
