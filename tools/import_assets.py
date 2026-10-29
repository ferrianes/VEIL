import os, glob
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

SCRATCH = "/home/ferrianes/.hermes/cache/scratch/assets_test"
CEMETERY = os.path.join(SCRATCH, "cemetery/gothicvania-cemetery-files/PNG")
CHURCH = os.path.join(SCRATCH, "church/gothicvania church files")
OUT_DIR = "/home/ferrianes/Code/VEIL/assets"

def process_player():
    print("Processing player sheet...")
    # 8 cols x 6 rows, 96x64 per cell -> 768 x 384
    W, H = 96, 64
    COLS, ROWS = 8, 6
    sheet = Image.new("RGBA", (W * COLS, H * ROWS), (0, 0, 0, 0))
    
    ox, oy = -2, 5

    # Row 0: Idle (4 frames)
    idle_files = sorted(glob.glob(f"{CEMETERY}/Sprites/hero/hero-idle/*.png"))
    for i, f in enumerate(idle_files[:4]):
        im = Image.open(f).convert("RGBA")
        sheet.paste(im, (i * W + ox, 0 * H + oy), im)

    # Row 1: Run (6 frames)
    run_files = sorted(glob.glob(f"{CEMETERY}/Sprites/hero/hero-run/*.png"))
    for i, f in enumerate(run_files[:6]):
        im = Image.open(f).convert("RGBA")
        sheet.paste(im, (i * W + ox, 1 * H + oy), im)

    # Row 2: Jump (4 frames: up, peak, fall, land)
    jump_files = sorted(glob.glob(f"{CEMETERY}/Sprites/hero/hero-jump/*.png"))
    for i, f in enumerate(jump_files[:4]):
        im = Image.open(f).convert("RGBA")
        sheet.paste(im, (i * W + ox, 2 * H + oy), im)

    # Row 3: Attack (5 frames)
    atk_files = sorted(glob.glob(f"{CEMETERY}/Sprites/hero/hero-attack/*.png"))
    for i, f in enumerate(atk_files[:5]):
        im = Image.open(f).convert("RGBA")
        sheet.paste(im, (i * W + ox, 3 * H + oy), im)

    # Row 4: Hurt / Death (1 hurt frame + death frames)
    hurt_file = f"{CEMETERY}/Sprites/hero/hero-hurt/hero-hurt.png"
    death_files = sorted(glob.glob(f"{CEMETERY}/Sprites/enemy-death/*.png"))
    if os.path.exists(hurt_file):
        im = Image.open(hurt_file).convert("RGBA")
        sheet.paste(im, (0 * W + ox, 4 * H + oy), im)
    for i, f in enumerate(death_files[:4]):
        im = Image.open(f).convert("RGBA")
        sheet.paste(im, ((i + 1) * W + 24, 4 * H + 10), im)

    # Row 5: Crouch & Veil Shift
    crouch_file = f"{CEMETERY}/Sprites/hero/hero-crouch/hero-crouch.png"
    if os.path.exists(crouch_file):
        im = Image.open(crouch_file).convert("RGBA")
        sheet.paste(im, (0 * W + ox, 5 * H + oy), im)
        # Glowing veil variant
        im_veil = im.copy()
        # Tint scarf/glow to purple
        r, g, b, a = im_veil.split()
        sheet.paste(im, (1 * W + ox, 5 * H + oy), im)

    os.makedirs(f"{OUT_DIR}/characters", exist_ok=True)
    sheet.save(f"{OUT_DIR}/characters/player_sheet.png")
    print(f"Saved player_sheet.png ({sheet.size})")

def process_enemies():
    print("Processing enemy sheets...")
    os.makedirs(f"{OUT_DIR}/enemies", exist_ok=True)
    death_files = sorted(glob.glob(f"{CEMETERY}/Sprites/enemy-death/*.png"))

    # 1. Wisp (Ghost: 4x4 grid, 48x64 per cell -> 192 x 256)
    W, H = 48, 64
    wisp_sheet = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
    ghost_files = sorted(glob.glob(f"{CEMETERY}/Sprites/ghost/*.png"))
    for i, f in enumerate(ghost_files[:4]):
        im = Image.open(f).convert("RGBA")
        wisp_sheet.paste(im, (i * W + 5, 0 * H + 2), im)
        wisp_sheet.paste(im, (i * W + 5, 1 * H + 2), im) # row 1 loop/alt
    # Row 3: Death
    for i, f in enumerate(death_files[:4]):
        im = Image.open(f).convert("RGBA")
        wisp_sheet.paste(im, (i * W + 2, 3 * H + 8), im)
    wisp_sheet.save(f"{OUT_DIR}/enemies/wisp_sheet.png")
    print("Saved wisp_sheet.png")

    # 2. Stalker (Hell Gato: 4x4 grid, 96x64 per cell -> 384 x 256)
    W, H = 96, 64
    stalker_sheet = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
    gato_files = sorted(glob.glob(f"{CEMETERY}/Sprites/hell-gato/*.png"))
    for i, f in enumerate(gato_files[:4]):
        im = Image.open(f).convert("RGBA")
        stalker_sheet.paste(im, (i * W, 0 * H + 11), im) # idle/prowl
        stalker_sheet.paste(im, (i * W, 1 * H + 11), im) # run/dash
    # Row 3: Death
    for i, f in enumerate(death_files[:4]):
        im = Image.open(f).convert("RGBA")
        stalker_sheet.paste(im, (i * W + 26, 3 * H + 11), im)
    stalker_sheet.save(f"{OUT_DIR}/enemies/stalker_sheet.png")
    print("Saved stalker_sheet.png")

    # 3. Guardian (Clothed Skeleton: 4x4 grid, 64x64 per cell -> 256 x 256)
    W, H = 64, 64
    guardian_sheet = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
    skel_files = sorted(glob.glob(f"{CEMETERY}/Sprites/skeleton-clothed/*.png"))
    # Row 0: Idle (frames 1..4)
    for i, f in enumerate(skel_files[:4]):
        im = Image.open(f).convert("RGBA")
        guardian_sheet.paste(im, (i * W + 10, 0 * H + 12), im)
    # Row 1: Walk (frames 5..8)
    for i, f in enumerate(skel_files[4:8]):
        im = Image.open(f).convert("RGBA")
        guardian_sheet.paste(im, (i * W + 10, 1 * H + 12), im)
    # Row 2: Slam / Attack (use skeleton-rise or skel frames)
    rise_files = sorted(glob.glob(f"{CEMETERY}/Sprites/skeleton-rise-clothed/*.png"))
    if not rise_files:
        rise_files = sorted(glob.glob(f"{CEMETERY}/Sprites/skeleton-rise/*.png"))
    for i, f in enumerate((rise_files if rise_files else skel_files)[:4]):
        im = Image.open(f).convert("RGBA")
        guardian_sheet.paste(im, (i * W + 10, 2 * H + 12), im)
    # Row 3: Break / Death
    for i, f in enumerate(death_files[:4]):
        im = Image.open(f).convert("RGBA")
        guardian_sheet.paste(im, (i * W + 10, 3 * H + 12), im)
    guardian_sheet.save(f"{OUT_DIR}/enemies/guardian_sheet.png")
    print("Saved guardian_sheet.png")

def process_boss():
    print("Processing boss sheet...")
    os.makedirs(f"{OUT_DIR}/bosses", exist_ok=True)
    # 4 cols x 4 rows, 96x80 per cell -> 384 x 320
    W, H = 96, 80
    boss_sheet = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
    NEAREST = getattr(Image, "Resampling", Image).NEAREST
    
    idle_files = sorted(glob.glob(f"{CHURCH}/SPRITES/wizard/idle-sprites/*.png"))
    fire_files = sorted(glob.glob(f"{CHURCH}/SPRITES/wizard/fire-sprites/*.png"))
    death_files = sorted(glob.glob(f"{CEMETERY}/Sprites/enemy-death/*.png"))

    # Row 0: Idle (4 frames)
    for i, f in enumerate(idle_files[:4]):
        im = Image.open(f).convert("RGBA")
        boss_sheet.paste(im, (i * W + 8, 0 * H + 12), im)
    
    # Row 1: Slash / Fire cast (4 frames)
    for i, f in enumerate(fire_files[1:5]):
        im = Image.open(f).convert("RGBA")
        boss_sheet.paste(im, (i * W + 8, 1 * H + 12), im)

    # Row 2: Dual Beam / Firestorm (4 frames)
    for i, f in enumerate(fire_files[5:9]):
        im = Image.open(f).convert("RGBA")
        boss_sheet.paste(im, (i * W + 8, 2 * H + 12), im)

    # Row 3: Defeat
    for i, f in enumerate(death_files[:4]):
        im = Image.open(f).convert("RGBA").resize((64, 64), NEAREST)
        boss_sheet.paste(im, (i * W + 16, 3 * H + 12), im)

    boss_sheet.save(f"{OUT_DIR}/bosses/warden_sheet.png")
    print("Saved warden_sheet.png")

def process_environments():
    print("Processing environments & backgrounds...")
    os.makedirs(f"{OUT_DIR}/environments", exist_ok=True)
    NEAREST = getattr(Image, "Resampling", Image).NEAREST

    # 1. REAL Realm Backgrounds (640x360)
    bg_sky = Image.open(f"{CEMETERY}/Environment/background.png").convert("RGBA") # 384x224
    bg_mountains = Image.open(f"{CEMETERY}/Environment/mountains.png").convert("RGBA") # 384x224
    bg_graveyard = Image.open(f"{CEMETERY}/Environment/graveyard.png").convert("RGBA") # 384x224

    # Far BG: Sky + Mountains scaled/tiled to 640x360
    real_far = Image.new("RGBA", (640, 360), (20, 25, 35, 255))
    sky_scaled = bg_sky.resize((640, 360), NEAREST)
    real_far.paste(sky_scaled, (0, 0))
    mountains_scaled = bg_mountains.resize((640, 360), NEAREST)
    real_far.paste(mountains_scaled, (0, 0), mountains_scaled)
    real_far.convert("RGB").save(f"{OUT_DIR}/environments/real_bg_far.png")

    # Mid BG: Graveyard silhouettes
    real_mid = Image.new("RGBA", (640, 360), (0, 0, 0, 0))
    grave_scaled = bg_graveyard.resize((640, 360), NEAREST)
    real_mid.paste(grave_scaled, (0, 0), grave_scaled)
    real_mid.save(f"{OUT_DIR}/environments/real_bg_mid.png")

    # 2. VEIL Realm Backgrounds (640x360) - Corrupted Astral Realm
    # Church backgrounds: cathedral pillars and glowing purple astral skies
    church_bg = Image.open(f"{CHURCH}/ENVIRONMENT/backgrounds.png").convert("RGBA") # 624x192
    
    # Veil Far: Astral cosmic void
    veil_far = Image.new("RGBA", (640, 360), (12, 8, 24, 255))
    draw_vf = ImageDraw.Draw(veil_far)
    # Generate starry void
    import random
    random.seed(42)
    for _ in range(120):
        sx = random.randint(0, 639)
        sy = random.randint(0, 359)
        sc = random.choice([(180, 100, 255, 200), (90, 220, 255, 220), (240, 180, 255, 180), (140, 60, 220, 150)])
        draw_vf.point((sx, sy), fill=sc)
        if random.random() < 0.2:
            draw_vf.rectangle([sx-1, sy, sx+1, sy], fill=sc)
    # Astral nebula glow
    for ny in range(360):
        factor = abs(ny - 180) / 180.0
        alpha = int((1.0 - factor) * 40)
        draw_vf.line([(0, ny), (640, ny)], fill=(120, 40, 200, alpha))
    veil_far.convert("RGB").save(f"{OUT_DIR}/environments/veil_bg_far.png")

    # Veil Mid: Corrupted cathedral arches and pillars
    veil_mid = Image.new("RGBA", (640, 360), (0, 0, 0, 0))
    col_img = Image.open(f"{CHURCH}/ENVIRONMENT/column.png").convert("RGBA") # 114x190
    col_scaled = col_img.resize((150, 250), NEAREST)
    # Tint column to corrupted violet
    r, g, b, a = col_scaled.split()
    col_tinted = Image.merge("RGBA", (r, ImageEnhance.Brightness(g).enhance(0.4), ImageEnhance.Brightness(b).enhance(1.4), a))
    
    # Place repeating columns and arches
    for cx in range(-20, 640, 160):
        veil_mid.paste(col_tinted, (cx, 110), col_tinted)
    veil_mid.save(f"{OUT_DIR}/environments/veil_bg_mid.png")

    # 3. Tilesets
    cemetery_tiles = Image.open(f"{CEMETERY}/Environment/tileset.png").convert("RGBA")
    church_tiles = Image.open(f"{CHURCH}/ENVIRONMENT/tileset.png").convert("RGBA")

    # Real tiles: seamless mossy platform surface across top 512px (y=0..32)
    mid_block = cemetery_tiles.crop((64, 64, 128, 96)) # 64x32
    real_tiles = Image.new("RGBA", (512, 192), (0, 0, 0, 0))
    for x in range(0, 512, 64):
        real_tiles.paste(mid_block, (x, 0))
    real_tiles.paste(cemetery_tiles, (0, 32))
    real_tiles.save(f"{OUT_DIR}/environments/real_tiles.png")

    # Veil tiles: seamless corrupted gothic obsidian & violet runes across top 512px (y=0..32)
    mid_church = church_tiles.crop((192, 32, 256, 64)) # 64x32
    r_mc, g_mc, b_mc, a_mc = mid_church.split()
    veil_mid = Image.merge("RGBA", (
        ImageEnhance.Brightness(r_mc).enhance(1.1),
        ImageEnhance.Brightness(g_mc).enhance(0.4),
        ImageEnhance.Brightness(b_mc).enhance(1.5),
        a_mc
    ))
    draw_vm = ImageDraw.Draw(veil_mid)
    for rx in range(4, 60, 12):
        draw_vm.line([(rx, 2), (rx+3, 2)], fill=(120, 230, 255, 255))
        draw_vm.point((rx+1, 3), fill=(200, 100, 255, 255))

    veil_tiles = Image.new("RGBA", (512, 192), (0, 0, 0, 0))
    for x in range(0, 512, 64):
        veil_tiles.paste(veil_mid, (x, 0))
    
    r_full, g_full, b_full, a_full = church_tiles.split()
    church_recolored = Image.merge("RGBA", (
        ImageEnhance.Brightness(r_full).enhance(1.1),
        ImageEnhance.Brightness(g_full).enhance(0.4),
        ImageEnhance.Brightness(b_full).enhance(1.5),
        a_full
    ))
    veil_tiles.paste(church_recolored, (0, 32))
    veil_tiles.save(f"{OUT_DIR}/environments/veil_tiles.png")

    # 4. Props
    props = Image.open(f"{CEMETERY}/Environment/objects.png").convert("RGBA")
    props.save(f"{OUT_DIR}/environments/props.png")
    print("Saved all environment textures!")

if __name__ == "__main__":
    process_player()
    process_enemies()
    process_boss()
    process_environments()
    print("ALL ASSETS IMPORTED SUCCESSFULLY!")
