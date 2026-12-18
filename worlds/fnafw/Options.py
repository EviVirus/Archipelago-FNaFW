from Options import Range, Toggle, Choice, OptionSet, PerGameCommonOptions, DeathLink
from dataclasses import dataclass


class FNaFWVanillaHalloween(Toggle):
    """Makes the Halloween Land minigames give the vanilla stuff"""
    display_name = "Vanilla Halloween Land"
    default = 1


class FNaFWFazcoinChests(Range):
    """How many Fazcoin chests per area will be give out Checks"""
    display_name = "Randomized Fazcoin Chests"
    default = 3
    range_start = 3
    range_end = 5


class FNaFWInitialCharacters(Choice):
    """Decides your starting characters"""
    display_name = "Initial Characters"
    option_vanilla = 0
    option_limited_random = 1
    option_true_random_no_halloween = 2
    option_true_random = 3
    option_halloween = 4
    default = 1


class FNaFWLogicDiff(Choice):
    """Decides how difficult the logic is:
    Easy: Every Boss requires a strong Animatronic, Late Game checks are only in logic with certain characters (Garuntees good characters early on)
    Normal (recommended): Late Game requires certain characters and/or attacks (Higher chance of good characters earlier)
    Hard: Only certain Bosses require characters with Neon Wall or Gift Boxes
    Insane: Everything is expected to be done without any strong characters, including every Bosses
    """
    display_name = "Logic Difficulty"
    option_easy = 0
    option_normal = 1
    option_hard = 2
    option_insane = 3
    default = 1


class FNaFWRequireFindChar(Toggle):
    """Makes every character location logically require the Find Characters chip
    This means you can still find characters, but they are not logically intended to be found yet."""
    display_name = "Require Find Char"
    default = 1


class FNaFWProgressiveAnims(Toggle):
    """Makes you get animatronics in a randomized set order, but with stronger animatronics later in the order"""
    display_name = "Progressive Animatronics"
    default = 0


class FNaFWProgressiveBytes(Toggle):
    """Makes you get bytes in a randomized set order, but with stronger bytes later in the order"""
    display_name = "Progressive Bytes"
    default = 0


class FNaFWProgressiveChips(Toggle):
    """Makes you get chips in a randomized set order, but with stronger chips later in the order (Some chips may be excluded)"""
    display_name = "Progressive Chips"
    default = 0

class FNaFWProgressiveAreas(Toggle):
    """Makes you get areas in randomized set order, but with more progression into one direction of the map.
    e.g.:
    Choppy's Woods -> Dusting Fields 
    Lilygear Lake -> Blacktomb Yard -> Pinwheel Circus
    Halloween Land -> Geist Lair
    """
    display_name = "Progressive Areas"
    default = 0


class FNaFWVanillaLasers(Toggle):
    """Makes the laser switches always be found in their vanilla locations"""
    display_name = "Vanilla Lasers"
    default = 0


class FNaFWCheapShop(Toggle):
    """Halves the price of every Item in every Shop"""
    display_name = "Cheaper Shop Prices"
    default = 1


class FNaFWVanillaPearl(Toggle):
    """Makes the pearl always be found in its vanilla location"""
    display_name = "Vanilla Pearl"
    default = 0


class FNaFWGoal(Choice):
    """Which ending do you want to be the goal."""
    display_name = "Ending Goal"
    option_scott = 0
    option_clock = 1
    option_fourth_glitch = 2
    option_universe_end = 3
    option_chipper = 4
    option_magic_rainbow = 5
    option_any = 6
#    option_multiple = 7
    default = 0

#class FNaFWMutliGoals(OptionSet):
#    """
#    !!!WARNING!!! 
#    THIS CURRENTLY DOES NOT WORK, DO NOT USE IT!
#    !!!WARNING!!! 
#
#    Put all goals here that you want to do when choosing "multiple"!
#    Type "Any2", "Any3" or "Any4" to do multiple but any goals, only type one of these with nothing else or else you'll not be able to generate.
#    (Valid Keys: ['Scott', 'Clock', 'Fourth Gltich', 'Universe End', 'Chipper', 'Magic Rainbow', 'Any2', 'Any3', 'Any4'])
#    """
#    display_name = "Multiple Goals"
#
#    valid_keys = frozenset({
#        "Scott",
#        "Clock",
#        "Fourth Glitch",
#        "Universe End",
#        "Chipper",
#        "Magic Rainbow",
#        "Any2",
#        "Any3",
#        "Any4"
#    })
#    default = frozenset({"Scott", "Clock", "Fourth Glitch", "Universe End", "Chipper", "Magic Rainbow"})


class FNaFWAreaWarping(Choice):
    """How do the warp buttons function?
    visit_area: You have to trigger the warp the same way as vanilla.
    always: You only need the Access Switch/Access item for that area to warp there.
    warp_item: Similar to always, but you need an additional item for warping."""
    display_name = "Warp Access"
    option_visit_area = 0
    option_always = 1
    option_warp_item = 2
    default = 0

class FNaFWHalloweenMinigames(Toggle):
    """If the minigames from Update 2 in Halloween Land should be shuffled into the pool:
    true: Randomizes the Accesses for the Minigames into the pool, you'll need an Item for each Minigame
    false: Minigames are Accessible as soon as you can enter Halloween Land"""
    display_name = "Halloween Minigame Lock"
    default = 1


@dataclass
class FNaFWOptions(PerGameCommonOptions):
    ending_goal:                                  FNaFWGoal
#    multi_goal:                                   FNaFWMutliGoals
    initial_characters:                           FNaFWInitialCharacters
    vanilla_halloween:                            FNaFWVanillaHalloween
    vanilla_lasers:                               FNaFWVanillaLasers
    vanilla_pearl:                                FNaFWVanillaPearl
    logic_diff:                                   FNaFWLogicDiff
    cheap_shop:                                   FNaFWCheapShop
    require_find_char:                            FNaFWRequireFindChar
    progressive_anims:                            FNaFWProgressiveAnims
    progressive_bytes:                            FNaFWProgressiveBytes
    progressive_chips:                            FNaFWProgressiveChips
    progressive_areas:                            FNaFWProgressiveAreas
    area_warping:                                 FNaFWAreaWarping
    fazcoin_chests:                               FNaFWFazcoinChests
    halloween_minigame:                           FNaFWHalloweenMinigames
    death_link:                                   DeathLink