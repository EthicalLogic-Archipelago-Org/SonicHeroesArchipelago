"""
Constants related to Stage Objs
"""
import dataclasses
import enum

from rule_builder.rules import Rule

from ..helper_functions import get_default_true_rule
from ..world_base import SonicHeroesWorldBase
from .char_ability import Team
from .stage import Stage


class StageObjGenerationType(enum.Flag):
    NONE = 0
    GROUP = 1
    FULL = 2

    BOTH_GROUP_FULL = GROUP | FULL

    # group location (will never match mod) (GROUP)
    # full location (should always match mod) (this will gen) (FULL)
    # group location that generates on full (BOTH)
    # full location that doesnt generate (but is used to match the mod) (NONE)

    # 5 ring group (BOTH)
    # 1 ring full   (NONE)
    # 2 ring full x 2   (NONE)



class StageObj(enum.StrEnum):
    ALL_STAGE_OBJECTS = "All Stage Objects"
    SINGLE_SPRING = "Single Spring"
    TRIPLE_SPRING = "Triple Spring"
    RINGS = "Rings"
    HINT_RING = "Hint Ring"
    REGULAR_SWITCH = "Regular Switch"
    PUSH_AND_PULL_SWITCH = "Push And Pull Switch"
    TARGET_SWITCH = "Target Switch"
    DASH_PANEL = "Dash Panel"
    DASH_RING = "Dash Ring"
    RAINBOW_HOOPS = "Rainbow Hoops"
    CHECKPOINT = "Checkpoint"
    DASH_RAMP = "Dash Ramp"
    CANNON = "Cannon"
    REGULAR_WEIGHT = "Regular Weight"
    BREAKABLE_WEIGHT = "Breakable Weight"
    SPIKE_BALL = "Spike Ball"
    LASER_FENCE = "Laser Fence"
    ITEM_BOX = "Item Box"
    ITEM_BALLOON = "Item Balloon"
    GOAL_RING = "Goal Ring"
    PULLEY = "Pulley"
    WOOD_CONTAINER = "Wood Container"
    IRON_CONTAINER = "Iron Container"
    UNBREAKABLE_CONTAINER = "Unbreakable Container"
    LOST_CHAO = "Lost Chao"
    CAGE_BOX = "Cage Box"
    FORMATION_SIGN = "Formation Sign"
    FORMATION_CHANGE_GATE = "Formation Change Gate"
    PROPELLER = "Propeller"
    POLE = "Pole"
    GONG = "Gong"
    FAN = "Fan"
    CASE = "Case"
    WARP_FLOWER = "WarpFlower"
    INVISIBLE_COLLISION_OBJECT = "Invisible Collision Object"
    TRIGGER_TALKING = "Trigger Talking"
    TRIGGER_LIGHT = "Trigger Light"
    TRIGGER_RHINO_LINER = "Trigger Rhino Liner"
    TRIGGER_DISABLE_INPUT = "Trigger Disable Input"
    TRIGGER_EGG_HAWK = "Trigger Egg Hawk"
    TRIGGER_FALCO = "Trigger Falco"
    TRIGGER_HURT = "Trigger Hurt"
    TRIGGER_KLAGEN = "Trigger Klagen"
    BOBSLED_JUMP_COLLISION_OBJECT = "Bobsled Jump Collision Object"
    BONUS_KEY = "Bonus Key"
    TELEPORT_TRIGGER = "Teleport Trigger"
    SE_COLLISION_OBJECT = "SE Collision Object"
    NO_OTTO_OTTO_COLLISION_OBJECT = "No Otto Otto Collision Object"

    CEMENT_BLOCK_ON_RAILS = "Cement Block On Rails"
    CEMENT_SLIDING_BLOCK = "Cement Sliding Block"
    CEMENT_BLOCK = "Cement Block"
    MOVING_RUIN_PLATFORM = "Moving Ruin Platform"
    TRIGGER_RUINS = "Trigger Ruins"
    SEASIDE_HILL_SUN = "Seaside Hill Sun"
    HERMIT_CRAB = "Hermit Crab"
    SEASIDE_HILL_FLOWER_PATCH = "Seaside Hill Flower Patch"
    SEASIDE_HILL_FLAG = "Seaside Hill Flag"
    SEASIDE_HILL_WHALE = "Seaside Hill Whale"
    SEASIDE_HILL_SEAGULLS = "Seaside Hill Seagulls"
    SEASIDE_HILL_LARGE_BIRD = "Seaside Hill Large Bird"
    SEASIDE_HILL_WHALE_COLLISION_OBJECT = "Seaside Hill Whale Collision Object"
    SEASIDE_HILL_WATERFALL_LARGE = "Seaside Hill Waterfall Large"
    SEASIDE_HILL_TIDES_WAVE = "Seaside Hill Tides Wave"
    SMALL_STONE_PLATFORM = "Small Stone Platform"
    SEASIDE_HILL_WATERFALL_SMALL = "Seaside Hill Waterfall Small"
    SEASIDE_HILL_PARTICLE_EFFECT = "Seaside Hill Particle Effect"

    CRUMBLING_STONE_PILLAR = "Crumbling Stone Pillar"
    FALLING_STONE_STRUCTURE = "Falling Stone Structure"
    OCEAN_PALACE_BREAKABLE_DOOR = "Ocean Palace Breakable Door"
    OCEAN_PALACE_BREAKABLE_BLOCK = "Ocean Palace Breakable Block"
    KAOS = "Kaos"
    SCROLL_RING_OBJECT = "Scroll Ring Object"
    MOVING_ITEM_BALLOON = "Moving Item Balloon"
    OCEAN_PALACE_QUAKE_COLLISION_OBJECT = "Ocean Palace Quake Collision Object"
    OCEAN_PALACE_TRIGGER_EVENT_ACTIVATE = "Ocean Palace Trigger Event Activate"
    TRIGGER_KAOS = "Trigger Kaos"
    TRIGGER_MOVING_LAND = "Trigger Moving Land"
    TURTLE_FEET = "Turtle Feet"
    TURTLE_WAVE = "Turtle Wave"
    OCEAN_PALACE_FLOWING_WATER = "Ocean Palace Flowing Water"
    OCEAN_PALACE_GREEN_PLANT = "Ocean Palace Green Plant"
    OCEAN_PALACE_POLE = "Ocean Palace Pole"

    ENERGY_ROAD_SECTION = "Energy Road Section"
    GRAND_METROPOLIS_ROAD_CAP = "Grand Metropolis Road Cap"
    GRAND_METROPOLIS_DOOR = "Grand Metropolis Door"
    FALLING_DRAWBRIDGE = "Falling Drawbridge"
    TILTING_BRIDGE = "Tilting Bridge"
    GRAND_METROPOLIS_FLYING_CAR = "Grand Metropolis Flying Car"
    BLIMP_PLATFORM = "Blimp Platform"
    ENERGY_ROAD_SPEED_EFFECT = "Energy Road Speed Effect"
    GRAND_METROPOLIS_BALLOON_DESIGN = "Grand Metropolis Balloon Design"
    GRAND_METROPOLIS_PLANE_TRIGGER = "Grand Metropolis Plane Trigger"
    GRAND_METROPOLIS_TRAIN = "Grand Metropolis Train"
    GRAND_METROPOLIS_PIPE_DESIGN = "Grand Metropolis Pipe Design"
    GRAND_METROPOLIS_ENERGY_PISTON = "Grand Metropolis Energy Piston"
    GRAND_METROPOLIS_FLASHING_DOOR_LIGHTS = "Grand Metropolis Flashing Door Lights"
    HEXA_ECO_SIGNBOARD = "Hexaeco Signboard"

    ENERGY_ROAD_UPWARD_SECTION = "Energy Road Upward Section"
    ENERGY_COLUMN = "Energy Column"
    ELEVATOR = "Elevator"
    LAVA_PLATFORM = "Lava Platform"
    POWER_PLANT_LAVA_CAP = "Power Plant Lava Cap"
    POWER_PLANT_FIREBALL = "Power Plant Fireball"
    POWER_PLANT_COLUMN_CAP = "Power Plant Column Cap"
    POWER_PLANT_SHUTTER = "Power Plant Shutter"
    LIQUID_LAVA = "Liquid Lava"
    POWER_PLANT_ELEVATOR_CAP = "Power Plant Elevator Cap"
    POWER_PLANT_COLLISION_GLASS_BALL_OBJECT = "Power Plant Collision Glass Ball Object"
    ENERGY_ROAD_UPWARD_EFFECT = "Energy Road Upward Effect"
    POWER_PLANT_ELEVATOR_SUPPORT_COLUMN = "Power Plant Elevator Support Column"
    POWER_PLANT_GLASS_BALL = "Power Plant Glass Ball"
    ENERGY_WALL_BACKGROUND = "Energy Wall Background"
    POWER_PLANT_CRANE = "Power Plant Crane"
    POWER_PLANT_SATELLITE = "Power Plant Satellite"
    HEXA_ECO_WALL_LIGHT = "Hexaeco Wall Light"
    LAVA_SHUTTER = "Lava Shutter"

    SMALL_BUMPER = "Small Bumper"
    GREEN_FLOATING_BUMPER = "Green Floating Bumper"
    PINBALL_FLIPPER = "Pinball Flipper"
    SMALL_TRIANGLE_BUMPER = "Small Triangle Bumper"
    STAR_GLASS_PANEL = "Star Glass Panel"
    STAR_GLASS_AIR_PANEL = "Star Glass Air Panel"
    LARGE_TRIANGLE_BUMPER = "Large Triangle Bumper"
    CASINO_PARK_X_SIGN = "Casino Park X Sign"
    LARGE_CASINO_DOOR = "Large Casino Door"
    BREAKABLE_GLASS_FLOOR = "Breakable Glass Floor"
    FLOATING_DICE = "Floating Dice"
    TRIPLE_SLOTS = "Triple Slots"
    SINGLE_SLOTS = "Single Slots"
    BINGO_CHART = "Bingo Chart"
    BINGO_CHIP = "Bingo Chip"
    DASH_ARROW = "Dash Arrow"
    POTATO_CHIP = "Potato Chip"
    CHAOTIX_VIP_CHIP = POTATO_CHIP
    CASINO_PARK_LIGHT_ARROW_SIGN = "Casino Park Light Arrow Sign"
    CASINO_PARK_LARGE_FLOATING_ARROW = "Casino Park Large Floating Arrow"
    CASINO_PARK_LARGE_FLOATING_LETTER = "Casino Park Large Floating Letter"
    UNUSED_FIREWORKS = "Unused Fireworks"
    GIANT_DICE_DECO = "Giant Dice Deco"
    GIANT_SLOT_DECO = "Giant Slot Deco"
    GIANT_ROULETTE_DECO = "Giant Roulette Deco"
    GIANT_CASINO_CHIP_DECO = "Giant Casino Chip Deco"
    CASINO_PARK_SKYBOX = "Casino Park Skybox"

    BINGO_HIGHWAY_BINGO_CHART_MAYBE_NOT_USED = "Bingo Highway Bingo Chart Maybe Not Used"
    BINGO_HIGHWAY_BINGO_NUMBER_MAYBE_NOT_USED = "Bingo Highway Bingo Number Maybe Not Used"

    SWITCHABLE_RAIL = "Switchable Rail"
    RAIL_SWITCH = "Rail Switch"
    SWITCHABLE_ARROW = "Switchable Arrow"
    RAIL_BOOSTER = "Rail Booster"
    RAIL_CROSSING_ROADBLOCK = "Rail Crossing Roadblock"
    CAPSULE = "Capsule"
    STATION_DOOR = "Station Door"
    FLOOR_GRATE = "Floor Grate"
    RAIL_PLATFORM = "Rail Platform"
    DESTRUCTIBLE_RAIL = "Destructable Rail"
    TRAIN_TRAIN = "Train Train"
    TUNNEL = "Tunnel"
    ENGINE_CORE = "Engine Core"
    BIG_GUN_INTERIOR = "Big Gun Interior"
    BIG_CANNON_GUN_TOP_DECO = "Big Cannon Gun Top Deco"
    TRIGGER_TRAIN_MAYBE_AMBIENCE = "Trigger Train Maybe Ambience"
    EXPLOSION_EFFECT = "Explosion Effect"
    EGGMAN_BASE = "Eggman Base"
    RAIL_CANYON_BOBSLED_COLLISION_OBJECT = "Rail Canyon Bobsled Collision Object"
    RAIL_CANYON_FAN = "Rail Canyon Fan"
    RAIL_BUSH = "Rail Bush"
    RAIL_BARBED_WIRE_FENCE = "Rail Barbed Wire Fence"
    RAIL_CHANGE_RAIL = "Rail Change Rail"
    RAIL_BULLET_RACK = "Rail Bullet Rack"
    RAIL_WATER_SUPPLY = "Rail Water Supply"
    RAIL_MECH_TYPE_ABC = "Rail Mech Type ABC"
    RAIL_CAP_EN = "Rail Cap EN"
    RAIL_CAP_EX = "Rail Cap EX"
    RAIL_WIDE_CAP_BLUE = "Rail Wide Cap Blue"
    RAIL_WIDE_CAP_RED = "Rail Wide Cap Red"
    RAIL_POLL_EXCLAMATION_MARK = "Rail Poll Exclamation Mark"
    RAIL_POLL_ARROW_LEFT = "Rail Poll Arrow Left"
    RAIL_POLL_ARROW_RIGHT = "Rail Poll Arrow Right"
    RAIL_TIE = "Rail Tie"
    RAIL_CANYON_PROPELLER = "Rail Canny Propeller"
    PISTON = "Piston"
    BARREL = "Barrel"
    RAIL_CANYON_PULLEY = "Rail Canyon Pulley"
    EGG_HORN = "Egg Horn"
    TRAIN_APPEAR_ON_OFF = "Train Appear On Off"
    CANYON_BRIDGE = "Canyon Bridge"
    AUTO_DOOR = "Auto Door"
    TRAIN_TOP = "Train Top"

    BULLET_STATION_FAN_DECO = "Bullet Station Fan Deco"
    MOUNTAIN_CANNON = "Mountain Cannon"
    BULLET_STATION_TORCH_DECO = "Bullet Station Torch Deco"
    WHEEL = "Wheel"
    WALL_CANYON = "Wall Canyon"

    GREEN_FROG = "Green Frog"
    SMALL_GREEN_RAIN_PLATFORM = "Small Green Rain Platform"
    SMALL_BOUNCY_MUSHROOM = "Small Bouncy Mushroom"
    TALL_VERTICAL_VINE = "Tall Vertical Vine"
    TALL_TREE_WITH_PLATFORMS = "Tall Tree With Platforms"
    IVY_THAT_GROWS_AS_YOU_GRIND_ON_IT = "Ivy That Grows As You Grow On It"
    LARGE_YELLOW_PLATFORM = "Large Yellow Platform"
    BOUNCY_FRUIT = "Bouncy Fruit"
    BIG_BOUNCY_MUSHROOM = "Big Bouncy Mushroom"
    SWINGING_VINE = "Swinging Vine"
    MOSSY_BALL = "Mossy Ball"
    STOP_RAIN = "Stop Rain"
    ALLIGATOR = "Alligator"
    RAIN_FRUIT_MI = "Rain Fruit MI"
    IVY_THAT_GROWS_AS_YOU_GRIND_ON_IT_2 = "Ivy That Grows As You Grow On It 2"
    IVY_THAT_GROWS_AS_YOU_GRIND_ON_IT_3 = "Ivy That Grows As You Grow On It 3"
    IVY_THAT_GROWS_AS_YOU_GRIND_ON_IT_ETC = "Ivy That Grows As You Grow On It ETC"
    RAIN_COLLISION_OBJECT = "Rain Collision Object"
    BUTTERFLIES = "Butterflies"
    PINK_FLOWER = "Pink Flower"
    SMALL_MUSHROOM_DECO = "Small Mushroom Deco"
    MEDIUM_PLANT = "Medium Plant"
    SMALL_PLANT_RED_LEAVES = "Small Plant Red Leaves"
    SMALL_PLANT = "Small Plant"
    BUSH = "Bush"
    YELLOW_PLANT = "Yellow Plant"
    GREEN_MUSHROOM = "Green Mushroom" # <- also called PEPE
    POND = "Pond"
    PALM_TREE = "Palm Tree"
    LARGE_LEAF = "Large Leaf"
    WATER_PLANTS = "Water Plants"
    WIGGLING_MUSHROOM = "Wiggling Mushroom"
    HANGING_YELLOW_FRUIT = "Hanging Yellow Fruit"
    TREE_LEAF = "Tree Leaf"
    MOSS_PATCH_ON_GROUND = "Moss Patch On Ground"
    LARGE_GREEN_THING = "Large Green Thing"
    LARGE_PLANT = "Large Plant"
    SWAMP_WATER = "Swamp Water"
    POWDER = "Powder"
    FLOATING_TRUNK = "Floating Trunk"
    RAIN = "Rain"

    BLACK_FROG = "Black Frog"
    BOUNCY_FALLING_FRUIT = "Bouncy Falling Fruit"
    LOST_JUNGLE_RAIN = "Lost Jungle Rain"
    LOST_JUNGLE_POND = "Lost Jungle Pond"
    LOST_JUNGLE_SWAMP_WATER = "Lost Jungle Swamp Water"

    TELEPORTER_SWITCH = "Teleporter Switch"
    CASTLE_DOOR = "Castle Door"
    CASTLE_CRACKED_WALL = "Castle Cracked Wall"
    CASTLE_FLOATING_PLATFORM = "Castle Floating Platform"
    FLAME_TORCH = "Flame Torch"
    PUMPKIN_GHOST = "Pumpkin Ghost"
    MANSION_FLOATING_PLATFORM = "Mansion Floating Platform"
    MANSION_CRACKED_WALL = "Mansion Cracked Wall"
    MANSION_DOOR = "Mansion Door"
    CASTLE_KEY = "Castle Key"
    HANG_CASTLE_BOBSLED_DUMMY_OBJECT = "Hang Castle Dummy Bobsled Object"
    TRIGGER_DOOR = "Trigger Door"
    TRIGGER_MUSIC = "Trigger Music"
    GLOW_EFFECT = "Glow Effect"
    CELESTIAL_SPHERE = "Celestial Sphere"
    CASTLE_THUNDER_LIGHTNING = "Castle Thunder Lightning"
    CASTLE_TRIGGER_THUNDER_LIGHTNING = "Castle Trigger Thunder Lightning"
    SMOKE_SCREEN = "Smoke Screen"
    SKELETON = "Skeleton"
    TRIGGER_SKELETON = "Trigger Skeleton"
    SPINNING_SKELETON_HANDS = "Spinning Skeleton Hands"
    CASTLE_CURTAIN = "Castle Curtain"
    GLOWING_SPIDER_SIGNS = "Glowing Spider Signs"
    CASTLE_TREE = "Castle Tree"
    SPIKED_PLANT = "Spiked Plant"
    CASTLE_SMALL_PLANT = "Castle Small Plant"
    SWINGING_AXE = "Swinging Axe"

    MYSTIC_MANSION_PUMPKIN_GHOST = "Mystic Mansion Pumpkin Ghost"
    MYSTIC_MANSION_SKELETON = "Mystic Mansion Skeleton"
    MYSTIC_MANSION_DOOR = "Mystic Mansion Door"
    MYSTIC_MANSION_FLAME_TORCH_DECO = "Mystic Mansion Flame Torch Deco"

    NORMAL_CANNON = "Normal Cannon"
    LARGE_CANNON = "Large Cannon"
    HORIZONTAL_CANNON = "Horizontal Cannon"
    MOVING_CANNON = "Moving Cannon"
    RECTANGULAR_FLOATING_PLATFORM = "Rectangular Floating Platform"
    EGG_FLEET_DOOR = "Egg Fleet Door"
    SQUARE_FLOATING_PLATFORM = "Square Floating Platform"
    EGG_FLEET_ROADBLOCK = "Egg Fleet Roadblock"
    CONVEYOR_BELT = "Conveyor Belt"
    BIG_MOV_SHIP = "Big Mov Ship"
    ANOTHER_CANNON = "Another Cannon"
    KAN_KYO_HAKAI = "KanKyoHakai"
    BIG_FAN = "Big Fan"
    MISSILE_POD = "Missile Pod"
    SCREW = "Screw"
    EGG_FLEET_DESIGN_PIPE = "Egg Fleet Design Pipe"
    EGG_FLEET_UFO = "Egg Fleet UFO"
    BLINK_LIGHT = "Blinklight"
    ANTENNA = "Antenna"
    SENKAN_FAR_1 = "Senkan Far 1"
    SENKAN_FAR_2 = "Senkan Far 2"
    SENKAN_FAR_3 = "Senkan Far 3"
    SENKAN_FAR_4 = "Senkan Far 4"
    SENKAN_FAR_5 = "Senkan Far 5"
    SENKAN_FAR_6 = "Senkan Far 6"
    SENKAN_FAR_7 = "Senkan Far 7"
    SENKAN_FAR_8 = "Senkan Far 8"
    SENKAN_MIDDLE_1 = "Senkan Middle 1"
    SENKAN_MIDDLE_2 = "Senkan Middle 2"
    EGG_FLEET_RAIL_CAP_FRONT = "Egg Fleet Rail Cap Front"
    EGG_FLEET_RAIL_CAP_BACK = "Egg Fleet Rail Cap Back"
    EGG_FLEET_RAIL_ARROW_1 = "Egg Fleet Rail Arrow 1"
    EGG_FLEET_RAIL_ARROW_3 = "Egg Fleet Rail Arrow 3"
    SENKAN_FAR_MOVE_TOP_LEFT = "Senkan Far Move Top Left"
    SENKAN_FAR_MOVE_TOP_RIGHT = "Senkan Far Move Top Right"
    SENKAN_FAR_MOVE_SIDE_LEFT = "Senkan Far Move Side Left"
    COULD_1 = "Could 1"
    COULD_2 = "Could 2"
    SENKAN_FAR_MOVE_BIG = "Senkan Far Move Big"

    FALLING_PLATFORM = "Falling Platform"
    HIGHER_CANNON = "Higher Cannon"
    LASER_BEAM = "Laser Beam"
    TRIGGER_LASER_BEAM = "Trigger Laser Beam"
    LASER_BEAM_LIGHT_SIGN = "Laser Beam Light Sign"
    SELF_DESTRUCT_SWITCH = "Self Destruct Switch"
    FINAL_FORTRESS_BREAKABLE_BLOCK = "Final Fortress Breakable Block"
    EGGMAN_CELL_KEY = "Eggman Cell Key"
    THUNDER = "Thunder"
    THUNDER_2 = "Thunder 2"
    THUNDER_PARTICLE = "Thunder Particle"
    LASER_LIGHT = "Laser Light"
    RAIL_END_SIGN = "Rail End Sign"
    RED_LIGHT = "Red Light"
    ROAD_SIDE_A = "Road Side A"
    ROAD_LIGHT = "Road Light"
    FINAL_FORTRESS_UFO = "Final Fortress UFO"
    RED_RING_LIGHT = "Red Ring Light"
    WALL_NEON = "Wall Neon"
    WALL_LIGHT_SIDE = "Wall Light Side"
    WALL_LIGHT_FRONT = "Wall Light Front"
    WALL_NEON_LEFT = "Wall Neon Left"
    WALL_NEON_RIGHT = "Wall Neon Right"
    FINAL_FORTRESS_GOAL_NEON_FLOOR = "Final Fortress Goal Neon Floor"
    NEON_FLOOR = "Neon Floor"
    ROADSIDE_B = "Roadside B"
    NEON_FLOOR_B = "Neon Floor B"
    TOWER_NEON_A = "Tower Neon A"
    TOWER_NEON_B = "Tower Neon B"
    FINAL_FORTRESS_SEARCHLIGHT = "Final Fortress Search Light"
    FINAL_FORTRESS_EGGMANS_BASE = "Final Fortress Eggmans Base"
    CRUSHED_ROOF = "Crushed Roof"
    DECO_WALL_SIDE = "Deco Wall Side"

    EGG_FLAPPER = "Egg Flapper"
    EGG_PAWN = "Egg Pawn"
    KLAGEN = "Klagen"
    FALCO = "Falco"
    EGG_HAMMER = "Egg Hammer"
    CAMERON = "Cameron"
    RHINO_LINER = "Rhino Liner"
    EGG_BISHOP = "Egg Bishop"
    E2000 = "E2000"
    EGG_MOBILE_OBJECT = "Egg Mobile Obj"
    METAL_SONIC_1 = "Metal Sonic 1"
    METAL_SONIC_2 = "Metal Sonic 2"
    METAL_MADNESS_OBJECT = "Metal Madness Obj"
    METAL_OVERLORD_OBJECT = "Metal Overlord Obj"
    SPECIAL_STAGE_ORBS = "Special Stage Orbs"
    SPECIAL_STAGE_BOSS_APPEAR = "Special Stage Boss Appear"
    SPECIAL_STAGE_BOSS_END = "Special Stage Boss End"
    SPECIAL_STAGE_BOSS_APPEAR_POS = "Special Stage Boss Appear Pos"
    APPEAR_EMERALD = "Appear Emerald"
    SKY_BOBSLEIGH = "Sky Bobsleigh"
    SKY_BOBSLEIGH_END = "Sky Bobsleigh End"
    PUT_PARTICLE = "Put Particle"
    PUT_PARTICLE_TEST = "Put Particle Test"
    SPECIAL_STAGE_END = "Special Stage End"
    SPECIAL_STAGE_SPRING = "Special Stage Spring"
    SPECIAL_STAGE_DASH_PANEL = "Special Stage Dash Panel"
    SPECIAL_STAGE_DASH_RING = "Special Stage Dash Ring"
    SPECIAL_STAGE_FORMATION_GATE = "Special Stage Formation Gate"

    EGG_EMPEROR_COLLISION_CC = "Egg Emperor Collision CC"
    EGG_EMPEROR_COLLISION_CP = "Egg Emperor Collision CP"
    EGG_EMPEROR_KING_PAWN = "Egg Emperor King Pawn"

    EGG_HAWK_ROAD_DECO_BLOCK = "Egg Hawk Road Deco Block"
    EGG_HAWK_WHALE_STATUE = "Egg Hawk Whale Statue"
    EGG_HAWK_TOWER = "Egg Hawk Tower"
    EGG_TREAT_STAR = "Egg Treat Star"

    TRIGGER_EGG_ALBATROSS = "Trigger Egg Albatross"

    TRIGGER_METAL_MADNESS = "Trigger Metal Madness"

    TRIGGER_METAL_OVERLORD = "Trigger Metal Overlord"

    UNBROKEN_BOB_COUNT_OBJECT = "Unbroken Bob Count Object"
    SEASIDE_BOBSLED_COURSE_BOBSLED_DUMMY_OBJECT = "Seaside Bobsled Course Bobsled Dummy Object"
    CASINO_COURSE_CHIP_OBJECT = "Casino Course Chip Object"
    CASINO_COURSE_DICE_OBJECT = "Casino Course Dice Object"
    CASINO_COURSE_ROULETTE_OBJECT = "Casino Course Roulette Object"
    CASINO_COURSE_SLOT_OBJECT = "Casino Course Slot Object"
    UNKNOWN_BOBSLED_OBJECT = "Unknown Bobsled Object"

    CUSTOM_OBJECT_TEST = "Custom Object Test"
    SYSTEM_OBJECT_1 = "System Object 1"
    SYSTEM_OBJECT_2 = "System Object 2"
    SYSTEM_OBJECT_3 = "System Object 3"
    SAMPLE_OBJECT_1 = "Sample Object 1"
    SAMPLE_OBJECT_2 = "Sample Object 2"


SEASIDE_HILL_DARK_STAGE_OBJS: list[StageObj] = \
[
    StageObj.SINGLE_SPRING,
    StageObj.TRIPLE_SPRING,
    StageObj.RINGS,
    StageObj.HINT_RING,
    StageObj.DASH_PANEL,
    StageObj.DASH_RING,
    StageObj.RAINBOW_HOOPS,
    StageObj.CHECKPOINT,
    StageObj.DASH_RAMP,
    StageObj.CANNON,
    StageObj.ITEM_BOX,
    StageObj.ITEM_BALLOON,
    StageObj.GOAL_RING,
    # StageObj.PULLEY,
    # StageObj.PROPELLER,
    # StageObj.POLE,
    # StageObj.GONG,
    # StageObj.FAN,
    StageObj.WARP_FLOWER,
    StageObj.BONUS_KEY,
    StageObj.HERMIT_CRAB,
    StageObj.MOVING_RUIN_PLATFORM,
    StageObj.TRIGGER_RUINS,
    StageObj.EGG_FLAPPER,
    StageObj.EGG_PAWN,
]

ENEMY_STAGE_OBJS: list[StageObj] = \
[
    StageObj.EGG_FLAPPER,
    StageObj.EGG_PAWN,
    StageObj.KLAGEN,
    StageObj.FALCO,
    StageObj.EGG_HAMMER,
    StageObj.CAMERON,
    StageObj.RHINO_LINER,
    StageObj.EGG_BISHOP,
    StageObj.E2000,
]

ALL_STAGE_OBJECTS: str = "All Stage Objects"

DEFAULT_STAGE_OBJ_REGION: str = ""
DEFAULT_STAGE_OBJ_ID_GROUP: int = 0
DEFAULT_STAGE_OBJ_ID_OFFSET_GROUP: int = 0
DEFAULT_STAGE_OBJ_ID_OFFSET_FULL: int = 0
DEFAULT_STAGE_OBJ_LINK_ID: int = 0
DEFAULT_STAGE_OBJ_COORD: float = -9999999.0
STAGE_OBJ_INVALID_ID_OFFSET: int = -999999

@dataclasses.dataclass(kw_only=True)
class StageObjBase:
    """
    Base StageObjData Class
    """
    team: Team
    stage: Stage
    obj_id: StageObj
    location_name: str = ""
    region_name: str = DEFAULT_STAGE_OBJ_REGION
    group: int = DEFAULT_STAGE_OBJ_ID_GROUP
    id_offset_group: int = DEFAULT_STAGE_OBJ_ID_OFFSET_GROUP
    id_offset_full: int = DEFAULT_STAGE_OBJ_ID_OFFSET_FULL
    generation_type: StageObjGenerationType = StageObjGenerationType.BOTH_GROUP_FULL
    link_id: int = DEFAULT_STAGE_OBJ_LINK_ID
    x: float = DEFAULT_STAGE_OBJ_COORD
    y: float = DEFAULT_STAGE_OBJ_COORD
    z: float = DEFAULT_STAGE_OBJ_COORD
    rule: Rule[SonicHeroesWorldBase] = dataclasses.field(default_factory=get_default_true_rule)

    @property
    def pos(self) -> tuple[float, float, float]:
        return self.x, self.y, self.z