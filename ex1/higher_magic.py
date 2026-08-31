#!/usr/bin/env python3

from collections.abc import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str],
) -> Callable[[str, int], tuple[str, str]]:

    def combined_spell(
        target: str,
        power: int,
    ) -> tuple[str, str]:
        result1 = spell1(target, power)
        result2 = spell2(target, power)

        return (result1, result2)

    return combined_spell


def power_amplifier(
    base_spell: Callable[[str, int], str],
    multiplier: int,
) -> Callable[[str, int], str]:

    def amplified_spell(
        target: str,
        power: int,
    ) -> str:
        return base_spell(
            target,
            power * multiplier,
        )

    return amplified_spell


def conditional_caster(
    condition: Callable[[str, int], bool],
    spell: Callable[[str, int], str],
) -> Callable[[str, int], str]:

    def conditional_spell(
        target: str,
        power: int,
    ) -> str:
        if condition(target, power):
            return spell(target, power)

        return "Spell fizzled"

    return conditional_spell


def spell_sequence(
    spells: list[Callable[[str, int], str]],
) -> Callable[[str, int], list[str]]:

    def sequence(
        target: str,
        power: int,
    ) -> list[str]:
        results = []

        for spell in spells:
            results.append(
                spell(target, power)
            )

        return results

    return sequence


def fireball(
    target: str,
    power: int,
) -> str:
    return f"Fireball hits {target} with {power} power"


def heal(
    target: str,
    power: int,
) -> str:
    return f"Heal restores {target} for {power} HP"


def shield(
    target: str,
    power: int,
) -> str:
    return f"Shield protects {target} with {power} power"


def strong_enough(
    target: str,
    power: int,
) -> bool:
    return power >= 20


def main() -> None:
    print("Testing spell combiner...")

    combined = spell_combiner(
        fireball,
        heal,
    )

    print(combined("Dragon", 50))

    print("\nTesting power amplifier...")

    mega_fireball = power_amplifier(
        fireball,
        3,
    )

    print(fireball("Dragon", 10))
    print(mega_fireball("Dragon", 10))

    print("\nTesting conditional caster...")

    safe_fireball = conditional_caster(
        strong_enough,
        fireball,
    )

    print(safe_fireball("Dragon", 30))
    print(safe_fireball("Dragon", 5))

    print("\nTesting spell sequence...")

    sequence = spell_sequence(
        [
            fireball,
            heal,
            shield,
        ]
    )

    results = sequence(
        "Dragon",
        25,
    )

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
