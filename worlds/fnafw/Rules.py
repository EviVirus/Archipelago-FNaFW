from ..generic.Rules import set_rule
from BaseClasses import MultiWorld, CollectionState
from .Options import FNaFWOptions
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from . import FNaFWWorld


def _fnaf_world_can_access_chara_area(state: CollectionState, player: int, this_world: FNaFWOptions, name: str, fnafwworld: "FNaFWWorld"):
    result = False
    temp_name = name
    if temp_name == "Fazbear Hills":
        result = True
    if temp_name == "Choppy's Woods":
        result = True
    if temp_name == "Dusting Fields":
        result = result or _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld)
        temp_name = "Lilygear Lake"
    if temp_name == "Lilygear Lake":
        result = result or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
        temp_name = "Mysterious Mine"
    if temp_name == "Mysterious Mine":
        result = result or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld)
        temp_name = "Blacktomb Yard"
    if temp_name == "Blacktomb Yard":
        result = result or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld)
        temp_name = "Deep-Metal Mine"
    if temp_name == "Deep-Metal Mine":
        result = result or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld)
        temp_name = "Top Layer"
    if temp_name == "Top Layer":
        result = result or (_fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
        result = result or (_fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
        result = result or (_fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld))
        result = result or _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld)
        temp_name = "Pinwheel Circus"
    if temp_name == "Pinwheel Circus":
        result = result or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld)
        result = result or _fnaf_world_can_access(state, player, this_world, "Pinwheel Circus", fnafwworld)
        temp_name = "Pinwheel Funhouse"
    if temp_name == "Pinwheel Funhouse":
        result = result or _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld)
    result = result and (not this_world.require_find_char or state.has("Find Characters", player))
    return result


def _fnaf_world_can_access(state: CollectionState, player: int, this_world: FNaFWOptions, name: str, fnafwworld: "FNaFWWorld"):
    result = False
    if (this_world.area_warping.current_key == "warp_item" and state.has("Warp Access", player)) or this_world.area_warping.current_key == "always":
        if this_world.progressive_areas:
            if name == "Choppy's Woods":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Choppy's Woods Access Switch")+1)
            elif name == "Lilygear Lake":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1)
            elif name == "Dusting Fields":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Dusting Fields Access")+1)
            elif name == "Blacktomb Yard":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Blacktomb Yard Access Switch")+1)
            elif name == "Pinwheel Funhouse":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Pinwheel Circus Access Switch")+1)
            elif name == "Pinwheel Circus":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1) or state.has("Progressive Area", player, fnafwworld.all_areas.index("Pinwheel Circus Access Switch")+1)
        else:
            if name == "Choppy's Woods":
                result = state.has("Choppy's Woods Access Switch", player)
            elif name == "Lilygear Lake":
                result = state.has("Lilygear Lake Access Switch", player)
            elif name == "Dusting Fields":
                result = state.has("Dusting Fields Access", player)
            elif name == "Blacktomb Yard":
                result = state.has("Blacktomb Yard Access Switch", player)
            elif name == "Pinwheel Funhouse":
                result = state.has("Pinwheel Circus Access Switch", player)
            elif name == "Pinwheel Circus":
                result = state.has("Pinwheel Circus Access Switch", player) or state.has("Lilygear Lake Access Switch", player)
    if not result:
        if this_world.progressive_areas:
            if name == "Choppy's Woods":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Choppy's Woods Access Switch")+1)
            elif name == "Lilygear Lake":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1)
            elif name == "Dusting Fields":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Choppy's Woods Access Switch")+1) and state.has("Progressive Area", player, fnafwworld.all_areas.index("Dusting Fields Access")+1)
            elif name == "Blacktomb Yard":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1) and state.has("Progressive Area", player, fnafwworld.all_areas.index("Blacktomb Yard Access Switch")+1)
            elif name == "Pinwheel Funhouse":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1) and state.has("Progressive Area", player, fnafwworld.all_areas.index("Pinwheel Circus Access Switch")+1)
            elif name == "Pinwheel Circus":
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Lilygear Lake Access Switch")+1)
        else:
            if name == "Choppy's Woods":
                result = state.has("Choppy's Woods Access Switch", player)
            elif name == "Lilygear Lake":
                result = state.has("Lilygear Lake Access Switch", player)
            elif name == "Dusting Fields":
                result = _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld) and state.has("Dusting Fields Access", player)
            elif name == "Blacktomb Yard":
                result = state.has("Blacktomb Yard Access Switch", player) and _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
            elif name == "Pinwheel Funhouse":
                result = state.has("Pinwheel Circus Access Switch", player) and _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
            elif name == "Pinwheel Circus":
                result = _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)
    return result

def _fnaf_world_halloween(state: CollectionState, player: int, this_world: FNaFWOptions, name: str, fnafwworld: "FNaFWWorld"):
    result = False
    if name == "HL":
        if this_world.progressive_areas:
            result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Halloween Land Access")+1)
        else:
            result = state.has("Halloween Land Access", player)
    if name == "GL":
        if this_world.progressive_areas:
            result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Halloween Land Access")+1) and state.has("Progressive Area", player, fnafwworld.all_areas.index("Geist Lair Access")+1)
        else:
            result = state.has("Halloween Land Access", player) and state.has("Geist Lair Access", player)
    return result

def _fnaf_world_difficulty(state: CollectionState, player: int, this_world: FNaFWOptions, name: str, fnafwworld: "FNaFWWorld"):
    result = False
    if this_world.logic_diff.current_key == "insane":
        result = True
    elif this_world.logic_diff.current_key == "hard":
        if name == "Neon_Wall":
            if this_world.progressive_anims and this_world.progressive_chips:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endo 02")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endoplush")+1) or state.has("Progressive Chip", player, fnafwworld.all_chips.index("Auto Shield")+1) 
            elif this_world.progressive_anims and not this_world.progressive_chips:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endo 02")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endoplush")+1) or state.has("Auto Shield", player)
            elif this_world.progressive_chips and not this_world.progressive_anims:
                result = state.has("Endo 02", player) or state.has("Endoplush", player) or state.has("Progressive Chip", player, fnafwworld.all_chips.index("Auto Shield")+1)
            else:
                result = state.has("Endo 02", player) or state.has("Endoplush", player) or state.has("Auto Shield", player)
        elif name == "Rainbow":
            if this_world.vanilla_halloween:
                if this_world.halloween_minigame:
                    state.has("Foxy.exe Access", player) and state.has("Freddy in Space Access", player) or state.has("Foxy Fighters Access", player) and state.has("Freddy in Space Access", player) or state.has("Foxy.exe Access", player) and state.has("Chica's Magic Rainbow Access", player) or state.has("Foxy Fighters Access", player) or state.has("Chica's Magic Rainbow Access", player)
                else:
                    result = True
            elif this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1)
            else:
                result = state.has("Nightmarionne", player) and state.has("Purpleguy", player) or state.has("Nightmare BB", player) and state.has("Purpleguy", player) or state.has("Nightmarionne", player) and state.has("Jack-O-Bonnie", player) or state.has("Nightmare BB", player) and state.has("Jack-O-Bonnie", player)
        else:
            result = True
    elif this_world.logic_diff.current_key == "normal":
        if name == "Neon_Wall":
            if this_world.progressive_anims and this_world.progressive_chips:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endo 02")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endoplush")+1) or state.has("Progressive Chip", player, fnafwworld.all_chips.index("Auto Shield")+1) 
            elif this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endo 02")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Endoplush")+1) or state.has("Auto Shield", player)
            elif this_world.progressive_chips:
                result = state.has("Endo 02", player) or state.has("Endoplush", player) or state.has("Progressive Chip", player, fnafwworld.all_chips.index("Auto Shield")+1)
            else:
                result = state.has("Endo 02", player) or state.has("Endoplush", player) or state.has("Auto Shield", player)
        elif name == "Rainbow":
            if this_world.vanilla_halloween:
                if this_world.halloween_minigame:
                    state.has("Foxy.exe Access", player) and state.has("Freddy in Space Access", player) or state.has("Foxy Fighters Access", player) and state.has("Freddy in Space Access", player)
                else:
                    result = True
            elif this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Purpleguy")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1)
            else:
                result = state.has("Nightmarionne", player) and state.has("Purpleguy", player) and state.has("Coffee", player) or state.has("Nightmare BB", player) and state.has("Purpleguy", player) and state.has("Coffee", player) or state.has("Nightmarionne", player) and state.has("Jack-O-Bonnie", player) and state.has("Coffee", player) or state.has("Nightmare BB", player) and state.has("Jack-O-Bonnie", player) and state.has("Coffee", player) or state.has("Nightmarionne", player) and state.has("Purpleguy", player) and state.has("Animdude", player) or state.has("Nightmare BB", player) and state.has("Purpleguy", player) and state.has("Animdude", player) or state.has("Nightmarionne", player) and state.has("Jack-O-Bonnie", player) and state.has("Animdude", player) or state.has("Nightmare BB", player) and state.has("Jack-O-Bonnie", player) and state.has("Animdude", player)
        elif name == "Late_Shop":
            if this_world.progressive_areas:
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Blacktomb Yard Access Switch")) or state.has("Progressive Area", player, fnafwworld.all_areas.index("Pinwheel Circus Access Switch"))
            else:
                result = state.has("Blacktomb Yard Access Switch", player) or state.has("Pinwheel Circus Access Switch", player)
        elif name == "Gift_Boxes":
            if this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("RWQFSFASXC")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Crying Child")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Funtime Foxy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1)
            else:
                result = state.has("RWQFSFASXC", player) or state.has("Crying Child", player) or state.has("Funtime Foxy", player) or state.has("Coffee", player)
        elif name == "Strong_Anim":
            if this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Springtrap")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Funtime Foxy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Spring Bonnie")+1)
            else:
                result = state.has("Springtrap", player) or state.has("Funtime Foxy", player) or state.has("Spring Bonnie", player)
        else:
            result = True
    elif this_world.logic_diff.current_key == "easy":
        if name == "Neon_Wall":
            if this_world.progressive_chips:
                result = state.has("Progressive Chip", player, fnafwworld.all_chips.index("Auto Shield")+1)
            else:
                result = state.has("Auto Shield", player)
        elif name == "Rainbow":
            if this_world.vanilla_halloween:
                if this_world.halloween_minigame:
                    state.has("Foxy.exe Access", player) and state.has("Freddy in Space Access", player) and state.has("Foxy Fighters Access", player) and state.has("Chica's Magic Rainbow Access", player)
                else:
                    result = True
            elif this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Chica")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmare BB")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Jack-O-Bonnie")+1) and state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1)
            else:
                result = state.has("Nightmarionne", player) and state.has("Coffee", player) and state.has("Jack-O-Chica", player) and state.has("Nightmare BB", player) and state.has("Jack-O-Bonnie", player) and state.has("Animdude", player)
        elif name == "Late_Shop":
            if this_world.progressive_areas:
                result = state.has("Progressive Area", player, fnafwworld.all_areas.index("Pinwheel Circus Access Switch"))
            else:
                result = state.has("Pinwheel Circus Access Switch", player)
        elif name == "Gift_Boxes":
            if this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("RWQFSFASXC")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Crying Child")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Funtime Foxy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Coffee")+1)
            else:
                result = state.has("RWQFSFASXC", player) or state.has("Crying Child", player) or state.has("Funtime Foxy", player) or state.has("Coffee", player)
        elif name == "Strong_Anim":
            if this_world.progressive_anims:
                result = state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Nightmarionne")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Funtime Foxy")+1) or state.has("Progressive Animatronic", player, fnafwworld.all_anims.index("Animdude")+1)
            else:
                result = state.has("Nightmarionne", player) or state.has("Funtime Foxy", player) or state.has("Animdude", player)
        else:
            result = True
    return result
    

def _fnaf_world_has_chip(state: CollectionState, player: int, name: str):
    return state.has(name, player)

# Sets rules on entrances and advancements that are always applied
def set_rules(fnafwworld: "FNaFWWorld"):
    this_world = fnafwworld.options
    player = fnafwworld.player
    world = fnafwworld.multiworld

    # Start with
    set_rule(world.get_location("Freddy", player), lambda state: True)
    set_rule(world.get_location("Bonnie", player), lambda state: True)
    set_rule(world.get_location("Chica", player), lambda state: True)
    set_rule(world.get_location("Foxy", player), lambda state: True)
    set_rule(world.get_location("Toy Bonnie", player), lambda state: True)
    set_rule(world.get_location("Toy Chica", player), lambda state: True)
    set_rule(world.get_location("Toy Freddy", player), lambda state: True)
    set_rule(world.get_location("Mangle", player), lambda state: True)

    # Always available
    set_rule(world.get_location("Balloon Boy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Fazbear Hills", fnafwworld))
    set_rule(world.get_location("JJ", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Fazbear Hills", fnafwworld))
    set_rule(world.get_location("Phantom Freddy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Fazbear Hills", fnafwworld))
    set_rule(world.get_location("Phantom Chica", player), lambda state:  _fnaf_world_can_access_chara_area(state, player, this_world, "Fazbear Hills", fnafwworld))
    set_rule(world.get_location("Phantom BB", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Fazbear Hills", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Endo Shop 1", player), lambda state: True)
    set_rule(world.get_location("Fazbear Hills: Auto Chipper Chest 1", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Auto Chipper Chest 2", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Choppy's Woods: Near Lolbit South Chest", player), lambda state: True)
    set_rule(world.get_location("Fazbear Hills: Lolbit Shop 1", player), lambda state: True)
    set_rule(world.get_location("Choppy's Woods: Switch", player), lambda state: True)
    set_rule(world.get_location("Choppy's Woods: Lolbit Shop 1", player), lambda state: True)
    set_rule(world.get_location("Fazbear Hills: Pearl", player), lambda state: True)
    set_rule(world.get_location("Withered Bonnie", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Choppy's Woods", fnafwworld))
    set_rule(world.get_location("Phantom Foxy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Choppy's Woods", fnafwworld))
    set_rule(world.get_location("Phantom Mangle", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Choppy's Woods", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Endo Shop 2", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Endo Shop 3", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Lolbit Shop 2", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Lolbit Shop 3", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Choppy's Woods: Lolbit Shop 2", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Choppy's Woods: Lolbit Shop 3", player), lambda state: _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))

    # Update 2 secret path stuff
    set_rule(world.get_location("Halloween Land: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
    set_rule(world.get_location("Geist Lair: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "GL", fnafwworld))
    if this_world.halloween_minigame:
        set_rule(world.get_location("Jack-O-Bonnie", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Freddy in Space Access", player))
        set_rule(world.get_location("Jack-O-Chica", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Foxy Fighters Access", player))
        set_rule(world.get_location("Animdude", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Chica's Magic Rainbow Access", player))
        set_rule(world.get_location("Mr. Chipper", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Chica's Magic Rainbow Access", player))
        set_rule(world.get_location("Nightmare BB", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Foxy Fighters Access", player))
        set_rule(world.get_location("Nightmarionne", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Foxy.exe Access", player))
        set_rule(world.get_location("Coffee", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Freddy in Space Access", player))
        set_rule(world.get_location("Purpleguy", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Freddy in Space Access", player))
        set_rule(world.get_location("Foxy Fighters: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Foxy Fighters Access", player))
        set_rule(world.get_location("Freddy in Space: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Freddy in Space Access", player))
        set_rule(world.get_location("Foxy.exe: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Foxy.exe Access", player))
        set_rule(world.get_location("Chica's Magic Rainbow: Enter", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld) and state.has("Chica's Magic Rainbow Access", player))
    else:
        set_rule(world.get_location("Jack-O-Bonnie", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Jack-O-Chica", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Animdude", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Mr. Chipper", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Nightmare BB", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Nightmarionne", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Coffee", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))
        set_rule(world.get_location("Purpleguy", player), lambda state: _fnaf_world_halloween(state, player, this_world, "HL", fnafwworld))

    # Requires "Choppy's Woods Access Switch"
    set_rule(world.get_location("Choppy's Woods: Auto Chipper Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Dusting Fields: False Tree Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Dusting Fields: Enter", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Lower Choppy's Woods Cave Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Dusting Fields Cave Entrance Bottom Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Dusting Fields Cave Entrance Top Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Dusting Fields: Lolbit Shop 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Dusting Fields: Lolbit Shop 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Dusting Fields: Lolbit Shop 3", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Lilygear Lake: Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Choppy's Woods: Near Lolbit North Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Lilygear Lake: Clip From Choppy's Woods Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Choppy's Woods", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Clip From Dusting Fields Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Withered Foxy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Withered Chica", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Withered Freddy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Dusting Fields", fnafwworld))
    set_rule(world.get_location("Golden Freddy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Mysterious Mine", fnafwworld))
    set_rule(world.get_location("Paperpals", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Mysterious Mine", fnafwworld))
    set_rule(world.get_location("Nightmare Freddy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Mysterious Mine", fnafwworld))
    set_rule(world.get_location("Shadow Freddy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Marionette", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Phantom Marionette", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Crying Child", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Top Layer", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Funtime Foxy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Top Layer", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Nightmare Fredbear", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Top Layer", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))

    # Requires "Lilygear Lake Access Switch"
    set_rule(world.get_location("Mysterious Mine: Upper Choppy's Woods Cave Entrance Chest 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Upper Choppy's Woods Cave Entrance Chest 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Lolbit Shop 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Lolbit Shop 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Lolbit Shop 3", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Pinwheel Circus: Lolbit Shop 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Pinwheel Circus: Lolbit Shop 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
    set_rule(world.get_location("Pinwheel Circus: Lolbit Shop 3", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Choppy's Woods: False Trees Near Tent Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Lilygear Lake False Wall To Blacktomb Yard Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Nightmare Bonnie", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Nightmare Chica", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Nightmare Foxy", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Deep-Metal Mine", fnafwworld))
    set_rule(world.get_location("Endo 01", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Deep-Metal Mine", fnafwworld))
    set_rule(world.get_location("Endo 02", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Deep-Metal Mine", fnafwworld))
    set_rule(world.get_location("Plushtrap", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Deep-Metal Mine", fnafwworld))
    set_rule(world.get_location("Endoplush", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Circus", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Springtrap", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Circus", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("RWQFSFASXC", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Circus", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Blacktomb Yard: Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))

    # Requires "Blacktomb Yard Access Switch"
    set_rule(world.get_location("Blacktomb Yard: Near Bottom Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Blacktomb Yard: Lolbit Shop 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Blacktomb Yard: Lolbit Shop 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Blacktomb Yard: Lolbit Shop 3", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Lolbit Shop 1", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Lolbit Shop 2", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Lolbit Shop 3", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Late_Shop", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Near Lolbit Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Mysterious Mine: Clip From Blacktomb Yard Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Pinwheel Circus: Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Tent Entrance before Browboy Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Pinwheel Circus: Past Browboy Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Pinwheel Funhouse: False Wall After Bubba Chest", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld))
    set_rule(world.get_location("Lilygear Lake: Key Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and (_fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key Shortcut Switch", player)))
    set_rule(world.get_location("Lilygear Lake: Key", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key Shortcut Switch", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Nightmare", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld))
    set_rule(world.get_location("Fredbear", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))
    set_rule(world.get_location("Spring Bonnie", player), lambda state: _fnaf_world_can_access_chara_area(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))

    # Requires "Key"
    set_rule(world.get_location("Dusting Fields: Laser Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld))
    set_rule(world.get_location("Fazbear Hills: Laser Switch", player), lambda state: state.has("Key", player))
    set_rule(world.get_location("Lilygear Lake: Laser Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld))
    set_rule(world.get_location("Deep-Metal Mine: Laser Switch", player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld))

    for i in range(this_world.fazcoin_chests.value):
        set_rule(world.get_location("Fazbear Hills: Fazcoin Chest " + str(i + 1), player), lambda state: True)
        set_rule(world.get_location("Choppy's Woods: Fazcoin Chest " + str(i + 1), player), lambda state: True)
        set_rule(world.get_location("Dusting Fields: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld))
        set_rule(world.get_location("Lilygear Lake: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
        set_rule(world.get_location("Mysterious Mine: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld))
        set_rule(world.get_location("Blacktomb Yard: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
        set_rule(world.get_location("Deep-Metal Mine: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld))
        set_rule(world.get_location("Pinwheel Circus: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld))
        set_rule(world.get_location("Pinwheel Funhouse: Fazcoin Chest " + str(i + 1), player), lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld))


# Sets rules on completion condition
def set_completion_rules(fnafwworld: "FNaFWWorld"):
    this_world = fnafwworld.options
    player = fnafwworld.player
    world = fnafwworld.multiworld


    completion_requirements = lambda state: True
    if this_world.ending_goal.current_key == "scott":
        completion_requirements = lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Circus", fnafwworld)\
                                                and state.has("Laser Switch 1", player)\
                                                and state.has("Laser Switch 2", player)\
                                                and state.has("Laser Switch 3", player)\
                                                and state.has("Laser Switch 4", player)\
                                                and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Neon_Wall", fnafwworld)
    elif this_world.ending_goal.current_key == "clock":
        completion_requirements = lambda state: _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld)\
                                                and _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld)\
                                                and _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld)\
                                                and _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld)\
                                                and state.has("Key", player)\
                                                and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld)
    elif this_world.ending_goal.current_key == "fourth_glitch":
        completion_requirements = lambda state: _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld)
    elif this_world.ending_goal.current_key == "universe_end":
        completion_requirements = lambda state: state.has("Fredbear", player)
    elif this_world.ending_goal.current_key == "chipper":
        completion_requirements = lambda state: _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Neon_Wall", fnafwworld)
    elif this_world.ending_goal.current_key == "magic_rainbow" and this_world.vanilla_halloween:
        completion_requirements = lambda state: _fnaf_world_difficulty(state, player, this_world, "Rainbow", fnafwworld) and _fnaf_world_halloween(state, player, this_world, "GL", fnafwworld)
    elif this_world.ending_goal.current_key == "any":
            completion_requirements = lambda state: _fnaf_world_difficulty(state, player, this_world, "Rainbow", fnafwworld) and _fnaf_world_halloween(state, player, this_world, "GL", fnafwworld)\
            or _fnaf_world_can_access(state, player, this_world, "Pinwheel Circus", fnafwworld) and state.has("Laser Switch 1", player) and state.has("Laser Switch 2", player) and state.has("Laser Switch 3", player) and state.has("Laser Switch 4", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Neon_Wall", fnafwworld)\
            or _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) or _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld)\
            or _fnaf_world_can_access(state, player, this_world, "Blacktomb Yard", fnafwworld) and _fnaf_world_can_access(state, player, this_world, "Dusting Fields", fnafwworld) and _fnaf_world_can_access(state, player, this_world, "Pinwheel Funhouse", fnafwworld) and _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Strong_Anim", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld)\
            or state.has("Fredbear", player)\
            or _fnaf_world_can_access(state, player, this_world, "Lilygear Lake", fnafwworld) and state.has("Key", player) and _fnaf_world_difficulty(state, player, this_world, "Gift_Boxes", fnafwworld) and _fnaf_world_difficulty(state, player, this_world, "Neon_Wall", fnafwworld)
    else:
        print(this_world.ending_goal.current_key)
    world.completion_condition[player] = lambda state: completion_requirements(state)