"""

"""
from typing import Callable

from ..constants.char_ability import Team
from ..constants.stage import Stage
from .matches_functions import get_func_str



PARSER_TRICK_MAPPING: dict[str, Callable[[Team, Stage], str]] = \
{
    "Medium": lambda team, stage: get_func_str(func_name="can_medium_diff_rule", params={}),

    "BadnikBounce": lambda team, stage: get_func_str(func_name="can_badnik_bounce_rule", params={}),
    "CollisAbuse": lambda team, stage: get_func_str(func_name="can_collis_abuse_rule", params={}),
    "SuperBounce": lambda team, stage: get_func_str(func_name="can_super_bounce_rule", params={"team": team, "stage": stage}),
    "HoverFrame": lambda team, stage: get_func_str(func_name="can_hover_frame_rule", params={"includes_homing_or_tornado": False}),
    "Homing0Hover": lambda team, stage: get_func_str(func_name="can_homing_hover_rule", params={"team": team, "stage": stage, "level": 0}),
    "Tornado0Hover": lambda team, stage: get_func_str(func_name="can_tornado_hover_rule", params={"team": team, "stage": stage, "level": 0}),
    "Parkour": lambda team, stage: get_func_str(func_name="can_parkour_rule", params={}),
    "FlyDepleteBoost": lambda team, stage: get_func_str(func_name="can_fly_deplete_boost_rule", params={"team": team, "stage": stage}),
    "FlyGroundBounce": lambda team, stage: get_func_str(func_name="can_fly_ground_bounce_rule", params={"team": team, "stage": stage, "needs_jump": False}),
    "FlyGroundBounceThundershoot": lambda team, stage: get_func_str(func_name="can_fly_ground_bounce_with_thundershoot_rule", params={"team": team, "stage": stage}),
    "HammerHoverReset": lambda team, stage: get_func_str(func_name="can_hammer_hover_reset_rule", params={"team": team, "stage": stage}),
    "BellyFlopChain": lambda team, stage: get_func_str(func_name="can_belly_flop_chain_rule", params={"team": team, "stage": stage}),
    "BellyFlopFly": lambda team, stage: get_func_str(func_name="can_belly_flop_chain_rule", params={"team": team, "stage": stage}),


}