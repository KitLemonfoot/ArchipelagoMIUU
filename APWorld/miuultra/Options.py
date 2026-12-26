from dataclasses import dataclass
from Options import Toggle, Choice, Range, DeathLink, PerGameCommonOptions, OptionGroup, OptionSet

class EnableBlast(Toggle):
    """
    Allow the ability to Blast behind a useful item.
    NOTE: Logic is NOT written with Blast in mind.
    """
    display_name = "Enable Blast"

class MIUUDeathLink(DeathLink):
    """
    When you die by falling out of bounds or being crushed, everyone dies. The reverse is also true.
    """

class DeathLinkAmnesty(Range):
    """
    How many deaths it takes to send a Death Link.
    """
    display_name = "Death Link Amnesty"
    range_start = 1
    range_end = 20
    default = 5

class TreasureBoxSanity(Toggle):
    """
    Enables collecting Treasure Boxes as checks.
    NOTE: Some Treasure Boxes require intentional death to collect. Be mindful of this if you are enabling Death Link.
    """
    display_name = "Treasureboxsanity"

class CheckPointSanity(Choice):
    """
    Enables checkpoints as checks.

    disabled: Disables this option.
    locations_only: Makes checkpoints locations only, without affecting respawning.
    items_per_chapter: Adds "Checkpoint Access" useful items that enable respawning at checkpoints across an entire chapter.
    items_per_level: Adds "Checkpoint Access" useful items that enable respawning at checkpoints from level-to-level.
    """
    display_name = "Checkpointsanity"
    option_disabled = 0
    option_locations_only = 1
    option_items_per_chapter = 2
    option_items_per_level = 3
    default = 0

class MedalsPerChapter(Range):
    """
    Determine how many Completion Medals are needed to unlock each chapter.
    (Chapter 2 will always require 5 medals to unlock.)
    """
    display_name = "Medals Per Chapter"
    range_start = 5
    range_end = 8
    default = 8

class ExtraMedals(Range):
    """
    Determine how many extra Completion Medals per enabled chapter to add to the item pool.
    """
    display_name = "Extra Medals"
    range_start = 0
    range_end = 5
    default = 3

class MedalTypes(OptionSet):
    """
    Choose which types of level completions to count as checks.
    NOTE: Unless Treasureboxsanity is enabled, at least two of the four medal checks MUST be enabled.

    Available values:
    - Bronze
    - Silver
    - Gold
    - Diamond
    """
    display_name = "Medal Types"
    valid_keys = {
        "Bronze",
        "Silver",
        "Gold",
        "Diamond",
    }
    default = {
        "Silver",
        "Bronze",
    }

class GoalArc(Choice):
    """
    Choose which arc or arcs you need to beat to satisfy the end goal.
    To beat an arc, you must beat the final level of the selected chapter. If both arcs are enabled, you must beat the final level of both selected chapters for Ultra Arc and Bonus Arc.
    """
    display_name = "Goal Type"
    option_ultra_arc = 0
    option_bonus_arc = 1
    option_both = 2
    default = 0

class UltraArcChapters(Choice):
    """
    Choose which chapters in the Ultra Arc should be part of your multiworld.
    Ultra Arc chapters will require normal Completion Medal items to access, which will be added to the multiworld if this option is enabled.
    NOTE: If Ultra Arc is included in the Goal Arc, you must select AT LEAST chapter 3 (Focus On Flow).
    """
    display_name = "Ultra Arc Chapters"
    option_disabled = 0
    option_get_moving = 1
    option_the_subtle_joy_of_rolling = 2
    option_focus_on_flow = 3
    option_kick_it_up_a_notch = 4
    option_show_me_what_you_got = 5
    option_play_for_keeps = 6
    default = 3

class FinalLevelAmount(Range):
    """
    Determine how many levels will be required in the final chapter(s) to goal.
    """
    display_name = "Final Level Amount"
    range_start = 1
    range_end = 12
    default = 1

class FinalLevelDistribution(Choice):
    """
    Determine how final levels are chosen.
    From Bottom: Levels are chosen from the bottom-up.
    Randomly: Levels are chosen randomly.
    """
    display_name = "Final Level Distribution"
    option_from_bottom = 0
    option_randomly = 1
    default = 0

class BonusArcChapters(Choice):
    """
    Choose which chapters in the Bonus Arc should be part of your multiworld.
    Bonus Arc chapters will require Gold Completion Medal items to access, which will be added to the multiworld if this option is enabled.
    All other unlock criteria, such as medals available and how many medals per chapter unlock, will be the same as chapters in the Ultra Arc.
    NOTE: If Bonus Arc is included in the Goal Arc, you must select AT LEAST chapter 2 (The Way of the Marble).
    """
    display_name = "Bonus Arc Chapters"
    option_disabled = 0
    option_keep_on_rolling = 1
    option_the_way_of_the_marble = 2
    option_keep_your_cool = 3
    option_challenge_accepted = 4
    default = 0

class TrapFillPercentage(Range):
    """
    Determine a percentage of junk items in the item pool to replace with traps.
    """
    display_name = "Trap Fill Percentage"
    range_start = 0
    range_end = 100
    default = 0

class AddTimeTrapWeight(Range):
    """
    This trap will instantly add 5 seconds to your current time.
    """
    display_name = "Add Time Trap Weight"
    range_start = 0
    range_end = 100
    default = 0

class CosmeticShuffleTrapWeight(Range):
    """
    This trap will randomly shuffle what cosmetics your marble is wearing.
    """
    display_name = "Add Cosmetic Shuffle Weight"
    range_start = 0
    range_end = 100
    default = 0

@dataclass
class MIUUltraOptions(PerGameCommonOptions):
    goal_arc: GoalArc
    ultra_arc_chapters: UltraArcChapters
    bonus_arc_chapters: BonusArcChapters
    final_level_amount: FinalLevelAmount
    final_level_dist: FinalLevelDistribution
    medal_types: MedalTypes
    medals_per_chapter: MedalsPerChapter
    extra_medals: ExtraMedals
    treasureboxsanity: TreasureBoxSanity
    checkpointsanity: CheckPointSanity
    enable_blast: EnableBlast
    death_link: MIUUDeathLink
    death_link_amnesty: DeathLinkAmnesty
    trap_percent: TrapFillPercentage
    addtimetrap_weight: AddTimeTrapWeight
    cosmetictrap_weight: CosmeticShuffleTrapWeight


miuu_option_groups = [
    OptionGroup("Chapter Settings", [
        MedalTypes,
        GoalArc,
        UltraArcChapters,
        BonusArcChapters,
        FinalLevelAmount,
        FinalLevelDistribution,
    ]),
    OptionGroup("Medal Settings", [
        MedalsPerChapter,
        ExtraMedals
    ]),
    OptionGroup("Trap Settings", [
        TrapFillPercentage,
        AddTimeTrapWeight,
        CosmeticShuffleTrapWeight
    ]),
    OptionGroup("Game Settings", [
        EnableBlast,
        TreasureBoxSanity,
        CheckPointSanity,
        MIUUDeathLink,
        DeathLinkAmnesty
    ]),

]
