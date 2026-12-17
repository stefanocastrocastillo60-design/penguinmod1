#!/usr/bin/env python3
"""Genera texturas PNG, estructuras NBT y datos JSON del mod (solo librería estándar)."""
import json, os, random, struct, zlib, gzip, math

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources")
MOD = "penguinmod"
A = os.path.join(ROOT, "assets", MOD)
D = os.path.join(ROOT, "data", MOD)

def out(path, data, mode="w"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if mode == "w":
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
    else:
        with open(path, "wb") as f:
            f.write(data)

def jsn(path, obj):
    out(path, json.dumps(obj, indent=2, ensure_ascii=False))

# ---------------------------------------------------------------- PNG
def write_png(path, w, h, px):
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in px)
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    out(path, png, "wb")

def canvas(w, h, c=(0, 0, 0, 0)):
    return [[c for _ in range(w)] for _ in range(h)]

def shade(c, k):
    return tuple(max(0, min(255, int(v + k))) for v in c[:3]) + (255,)

# ------------------------------------------------ textura de bloques
def glacial_ice():
    rng = random.Random(11)
    img = canvas(16, 16)
    for y in range(16):
        for x in range(16):
            base = (120, 190, 235)
            img[y][x] = shade(base, rng.randint(-14, 14) + (8 if (x + y) % 7 == 0 else 0))
    for _ in range(5):  # vetas claras
        x, y = rng.randint(0, 15), rng.randint(0, 15)
        for i in range(rng.randint(3, 6)):
            img[(y + i) % 16][(x + i) % 16] = shade((200, 235, 255), rng.randint(-6, 6))
    for _ in range(3):  # grietas oscuras
        x, y = rng.randint(0, 15), rng.randint(0, 15)
        for i in range(rng.randint(3, 5)):
            img[(y + i) % 16][(x - i // 2) % 16] = shade((70, 130, 190), 0)
    return img

def ice_bricks():
    rng = random.Random(23)
    img = canvas(16, 16)
    mortar = (225, 241, 250)
    for y in range(16):
        row = y // 4
        offset = 0 if row % 2 == 0 else 4
        for x in range(16):
            if y % 4 == 3 or (x + offset) % 8 == 7:
                img[y][x] = shade(mortar, rng.randint(-5, 5))
            else:
                img[y][x] = shade((150, 205, 238), rng.randint(-12, 12))
    return img

def penguin_feather():
    img = canvas(16, 16)
    for i in range(12):
        x, y = 3 + i, 12 - i
        img[y][x] = (40, 44, 60, 255)
        for dx, dy, col in ((-1, 0, (235, 238, 245, 255)), (0, -1, (200, 205, 220, 255)),
                            (1, 1, (235, 238, 245, 255)), (-1, -1, (60, 66, 85, 255))):
            nx, ny = x + dx, y + dy
            if 0 <= nx < 16 and 0 <= ny < 16 and img[ny][nx][3] == 0 and i > 1:
                img[ny][nx] = col
    img[13][2] = (40, 44, 60, 255)
    img[14][1] = (40, 44, 60, 255)
    return img

write_png(f"{A}/textures/block/glacial_ice.png", 16, 16, glacial_ice())
write_png(f"{A}/textures/block/ice_bricks.png", 16, 16, ice_bricks())
write_png(f"{A}/textures/item/penguin_feather.png", 16, 16, penguin_feather())

# ------------------------------------------------ textura del pingüino (64x64)
DARK = (30, 34, 48)
WHITE = (240, 240, 246)
ORANGE = (245, 160, 40)
YELLOW = (250, 205, 70)

def box(img, u, v, w, h, d, painter):
    regions = {
        "top": (u + d, v, w, d), "bottom": (u + d + w, v, w, d),
        "right": (u, v + d, d, h), "front": (u + d, v + d, w, h),
        "left": (u + d + w, v + d, d, h), "back": (u + 2 * d + w, v + d, w, h),
    }
    for face, (x0, y0, fw, fh) in regions.items():
        for j in range(fh):
            for i in range(fw):
                img[y0 + j][x0 + i] = painter(face, i, j, fw, fh)

rng = random.Random(5)
def n(c, k=4):
    return shade(c, rng.randint(-k, k))

def body_p(face, i, j, fw, fh):
    if face == "front":
        cx, cy = (fw - 1) / 2, (fh - 1) / 2 + 0.5
        if ((i - cx) / (fw / 2 - 0.2)) ** 2 + ((j - cy) / (fh / 2 + 0.3)) ** 2 <= 1:
            return n(WHITE, 3)
    return n(DARK)

def head_p(face, i, j, fw, fh):
    if face == "front":
        if j == 2 and i in (1, 4):
            return (255, 255, 255, 255)
        if j == 3 and i in (1, 4):
            return (10, 10, 14, 255)
        if j == 5 and 1 <= i <= 4:
            return n(WHITE, 3)
    if face in ("left", "right") and j >= 2:
        return n(YELLOW, 5)
    return n(DARK)

def beak_p(face, i, j, fw, fh):
    return n(ORANGE, 6)

def flipper_p(face, i, j, fw, fh):
    if face in ("front", "back") and j > fh * 0.6:
        return n((60, 66, 90), 3)
    return n(DARK)

def foot_p(face, i, j, fw, fh):
    return n(ORANGE, 8)

ent = canvas(64, 64)
box(ent, 0, 0, 8, 12, 6, body_p)
box(ent, 0, 18, 6, 6, 6, head_p)
box(ent, 24, 18, 2, 2, 3, beak_p)
box(ent, 32, 0, 1, 8, 4, flipper_p)
box(ent, 44, 0, 1, 8, 4, flipper_p)
box(ent, 0, 30, 3, 1, 4, foot_p)
box(ent, 16, 30, 3, 1, 4, foot_p)
write_png(f"{A}/textures/entity/penguin.png", 64, 64, ent)

# ------------------------------------------------ blockstates / modelos / lang
for b in ("glacial_ice", "ice_bricks"):
    jsn(f"{A}/blockstates/{b}.json", {"variants": {"": {"model": f"{MOD}:block/{b}"}}})
    jsn(f"{A}/models/block/{b}.json", {"parent": "minecraft:block/cube_all",
                                       "textures": {"all": f"{MOD}:block/{b}"}})
    jsn(f"{A}/models/item/{b}.json", {"parent": f"{MOD}:block/{b}"})
jsn(f"{A}/models/item/penguin_feather.json", {"parent": "minecraft:item/generated",
                                              "textures": {"layer0": f"{MOD}:item/penguin_feather"}})
jsn(f"{A}/models/item/penguin_spawn_egg.json", {"parent": "minecraft:item/template_spawn_egg"})

jsn(f"{A}/lang/en_us.json", {
    f"entity.{MOD}.penguin": "Penguin",
    f"block.{MOD}.glacial_ice": "Glacial Ice",
    f"block.{MOD}.ice_bricks": "Ice Bricks",
    f"item.{MOD}.penguin_feather": "Penguin Feather",
    f"item.{MOD}.penguin_spawn_egg": "Penguin Spawn Egg",
    f"biome.{MOD}.frozen_coast": "Frozen Coast",
})
jsn(f"{A}/lang/es_es.json", {
    f"entity.{MOD}.penguin": "Pingüino",
    f"block.{MOD}.glacial_ice": "Hielo glacial",
    f"block.{MOD}.ice_bricks": "Ladrillos de hielo",
    f"item.{MOD}.penguin_feather": "Pluma de pingüino",
    f"item.{MOD}.penguin_spawn_egg": "Huevo generador de pingüino",
    f"biome.{MOD}.frozen_coast": "Costa Helada",
})
jsn(f"{A}/lang/es_mx.json", json.load(open(f"{A}/lang/es_es.json", encoding="utf-8")))

# ------------------------------------------------ datos: loot, tags
jsn(f"{D}/loot_table/entities/penguin.json", {
    "type": "minecraft:entity",
    "pools": [{"rolls": 1, "entries": [{
        "type": "minecraft:item", "name": f"{MOD}:penguin_feather",
        "functions": [{"function": "minecraft:set_count",
                       "count": {"type": "minecraft:uniform", "min": 0, "max": 2}}]}]}]})
for b in ("glacial_ice", "ice_bricks"):
    jsn(f"{D}/loot_table/blocks/{b}.json", {
        "type": "minecraft:block",
        "pools": [{"rolls": 1, "conditions": [{"condition": "minecraft:survives_explosion"}],
                   "entries": [{"type": "minecraft:item", "name": f"{MOD}:{b}"}]}]})
jsn(f"{ROOT}/data/minecraft/tags/block/mineable/pickaxe.json",
    {"replace": False, "values": [f"{MOD}:glacial_ice", f"{MOD}:ice_bricks"]})
jsn(f"{D}/tags/worldgen/biome/has_penguin_colony.json", {
    "replace": False,
    "values": [f"{MOD}:frozen_coast", "minecraft:snowy_plains", "minecraft:snowy_beach"]})

# ------------------------------------------------ bioma Costa Helada
spawn = lambda t, w, a, b: {"type": t, "weight": w, "minCount": a, "maxCount": b}
features = [[] for _ in range(11)]
features[6] = ["minecraft:ore_dirt", "minecraft:ore_gravel", "minecraft:ore_coal_upper",
               "minecraft:ore_coal_lower", "minecraft:ore_iron_upper", "minecraft:ore_iron_middle",
               "minecraft:ore_iron_small", "minecraft:ore_gold", "minecraft:ore_redstone",
               "minecraft:ore_diamond", "minecraft:ore_lapis", "minecraft:ore_copper",
               f"{MOD}:glacial_ice_patch"]
features[8] = ["minecraft:spring_water", "minecraft:spring_lava"]
features[9] = ["minecraft:trees_snowy"]
features[10] = ["minecraft:freeze_top_layer"]
jsn(f"{D}/worldgen/biome/frozen_coast.json", {
    "has_precipitation": True,
    "temperature": -0.3,
    "downfall": 0.4,
    "creature_spawn_probability": 0.2,
    "effects": {
        "sky_color": 0xA9D9FF, "fog_color": 0xDDF1FF,
        "water_color": 0x4FB6F0, "water_fog_color": 0x1B6FA8,
        "grass_color": 0x9CC9B4, "foliage_color": 0x7FB6A0,
        "mood_sound": {"sound": "minecraft:ambient.cave", "tick_delay": 6000,
                       "block_search_extent": 8, "offset": 2.0}},
    "carvers": {"air": ["minecraft:cave", "minecraft:cave_extra_underground", "minecraft:canyon"]},
    "features": features,
    "spawn_costs": {},
    "spawners": {
        "ambient": [], "axolotls": [], "misc": [], "underground_water_creature": [],
        "water_ambient": [], "water_creature": [],
        "creature": [spawn(f"{MOD}:penguin", 25, 3, 6), spawn("minecraft:rabbit", 4, 2, 3),
                     spawn("minecraft:polar_bear", 1, 1, 2)],
        "monster": [spawn("minecraft:spider", 100, 4, 4), spawn("minecraft:zombie", 95, 4, 4),
                    spawn("minecraft:skeleton", 20, 4, 4), spawn("minecraft:stray", 80, 4, 4),
                    spawn("minecraft:creeper", 100, 4, 4), spawn("minecraft:slime", 100, 4, 4),
                    spawn("minecraft:enderman", 10, 1, 4), spawn("minecraft:witch", 5, 1, 1)]}})

# parches de hielo glacial sobre la superficie del bioma
jsn(f"{D}/worldgen/configured_feature/glacial_ice_patch.json", {
    "type": "minecraft:disk",
    "config": {
        "state_provider": {"fallback": {"type": "minecraft:simple_state_provider",
                                        "state": {"Name": f"{MOD}:glacial_ice"}}, "rules": []},
        "target": {"type": "minecraft:matching_blocks",
                   "blocks": ["minecraft:dirt", "minecraft:grass_block", "minecraft:snow_block",
                              "minecraft:sand", "minecraft:gravel"]},
        "radius": {"type": "minecraft:uniform", "min_inclusive": 2, "max_inclusive": 5},
        "half_height": 1}})
jsn(f"{D}/worldgen/placed_feature/glacial_ice_patch.json", {
    "feature": f"{MOD}:glacial_ice_patch",
    "placement": [{"type": "minecraft:count", "count": 2},
                  {"type": "minecraft:in_square"},
                  {"type": "minecraft:heightmap", "heightmap": "OCEAN_FLOOR_WG"},
                  {"type": "minecraft:biome"}]})

# ------------------------------------------------ estructuras (NBT)
def s(v): b = v.encode(); return struct.pack(">H", len(b)) + b
def named(t, name, payload): return bytes([t]) + s(name) + payload
def i32(v): return struct.pack(">i", v)
def lst(tid, items): return bytes([tid]) + i32(len(items)) + b"".join(items)
def comp(entries): return b"".join(entries) + b"\x00"

def build_nbt(path, size, palette, blocks):
    pal = []
    for e in palette:
        name, props = e if isinstance(e, tuple) else (e, None)
        entries = [named(8, "Name", s(name))]
        if props:
            entries.append(named(10, "Properties", comp([named(8, k, s(v)) for k, v in props.items()])))
        pal.append(comp(entries))
    blk = [comp([named(9, "pos", lst(3, [i32(c) for c in pos])), named(3, "state", i32(st))])
           for pos, st in blocks]
    root = comp([
        named(3, "DataVersion", i32(3955)),
        named(9, "size", lst(3, [i32(c) for c in size])),
        named(9, "palette", lst(10, pal)),
        named(9, "blocks", lst(10, blk)),
        named(9, "entities", lst(0, [])),
    ])
    out(path, gzip.compress(bytes([10]) + s("") + root), "wb")

AIR, BRICK, SNOW, GLACIAL, LANTERN, WATER, BLUE = range(7)
PALETTE = ["minecraft:air", f"{MOD}:ice_bricks", "minecraft:snow_block", f"{MOD}:glacial_ice",
           "minecraft:sea_lantern", ("minecraft:water", {"level": "0"}), "minecraft:blue_ice"]

# Cabaña iglú de ladrillos de hielo (9x6x9)
hut = []
for y in range(6):
    for x in range(9):
        for z in range(9):
            dx, dz = x - 4, z - 4
            if y == 0:
                h = math.hypot(dx, dz)
                if h <= 3: hut.append(((x, y, z), GLACIAL))
                elif h <= 4.5: hut.append(((x, y, z), BRICK))
                continue
            d = math.sqrt(dx * dx + y * y + dz * dz)
            if d <= 3.5: hut.append(((x, y, z), AIR))
            elif d <= 4.5: hut.append(((x, y, z), SNOW if y >= 3 else BRICK))
hut = [(p, (AIR if (p[0] == 4 and p[2] == 0 and p[1] in (1, 2)) else st)) for p, st in hut]
hut = [(p, (LANTERN if p == (4, 4, 4) else (WATER if p in ((5, 0, 4), (5, 0, 5)) else st))) for p, st in hut]
build_nbt(f"{ROOT}/data/{MOD}/structure/penguin_hut.nbt", (9, 6, 9), PALETTE, hut)

# Aguja glaciar (5x9x5)
spire = []
for y in range(9):
    r = 2.3 if y < 3 else (1.5 if y < 6 else 0.7)
    for x in range(5):
        for z in range(5):
            if math.hypot(x - 2, z - 2) <= r:
                st = BLUE if y == 8 else (BRICK if y % 4 == 0 else GLACIAL)
                spire.append(((x, y, z), st))
build_nbt(f"{ROOT}/data/{MOD}/structure/glacier_spire.nbt", (5, 9, 5), PALETTE, spire)

# Estanque helado con borde de ladrillos (9x2x9)
pond = []
for x in range(9):
    for z in range(9):
        h = math.hypot(x - 4, z - 4)
        if h <= 3.5: pond.append(((x, 0, z), WATER))
        elif h <= 4.5:
            pond.append(((x, 0, z), BRICK))
            if (x + z) % 2 == 0: pond.append(((x, 1, z), BRICK))
build_nbt(f"{ROOT}/data/{MOD}/structure/frozen_pond.nbt", (9, 2, 9), PALETTE, pond)

def pool_el(name, weight):
    return {"weight": weight, "element": {
        "element_type": "minecraft:single_pool_element", "location": f"{MOD}:{name}",
        "processors": "minecraft:empty", "projection": "rigid"}}
jsn(f"{D}/worldgen/template_pool/penguin_colony/start.json", {
    "fallback": "minecraft:empty",
    "elements": [pool_el("penguin_hut", 4), pool_el("glacier_spire", 2), pool_el("frozen_pond", 3)]})

jsn(f"{D}/worldgen/structure/penguin_colony.json", {
    "type": "minecraft:jigsaw",
    "biomes": f"#{MOD}:has_penguin_colony",
    "step": "surface_structures",
    "terrain_adaptation": "beard_thin",
    "start_pool": f"{MOD}:penguin_colony/start",
    "size": 1,
    "start_height": {"absolute": 0},
    "project_start_to_heightmap": "WORLD_SURFACE_WG",
    "max_distance_from_center": 80,
    "use_expansion_hack": False,
    "spawn_overrides": {"creature": {"bounding_box": "full",
                                     "spawns": [spawn(f"{MOD}:penguin", 1, 2, 4)]}}})
jsn(f"{D}/worldgen/structure_set/penguin_colony.json", {
    "structures": [{"structure": f"{MOD}:penguin_colony", "weight": 1}],
    "placement": {"type": "minecraft:random_spread", "spacing": 20, "separation": 8, "salt": 1928374}})
print("Assets generados OK")
