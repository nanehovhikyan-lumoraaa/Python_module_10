#!/usr/bin/env python3


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True,
    )


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(
        filter(
            lambda mage: mage["power"] >= min_power,
            mages,
        )
    )


def spell_transformer(spells: list[str]) -> list[str]:
    return list(
        map(
            lambda spell: f"* {spell} *",
            spells,
        )
    )


def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {
            "max_power": 0,
            "min_power": 0,
            "avg_power": 0.0,
        }

    max_mage = max(
        mages,
        key=lambda mage: mage["power"],
    )

    min_mage = min(
        mages,
        key=lambda mage: mage["power"],
    )

    powers = list(
        map(
            lambda mage: mage["power"],
            mages,
        )
    )

    return {
        "max_power": max_mage["power"],
        "min_power": min_mage["power"],
        "avg_power": round(sum(powers) / len(powers), 2),
    }


def main() -> None:
    artifacts = [
        {
            "name": "Crystal Orb",
            "power": 85,
            "type": "focus",
        },
        {
            "name": "Fire Staff",
            "power": 92,
            "type": "weapon",
        },
        {
            "name": "Ancient Wand",
            "power": 70,
            "type": "weapon",
        },
    ]

    mages = [
        {
            "name": "Aria",
            "power": 90,
            "element": "fire",
        },
        {
            "name": "Borin",
            "power": 45,
            "element": "earth",
        },
        {
            "name": "Lyra",
            "power": 75,
            "element": "water",
        },
    ]

    spells = [
        "fireball",
        "heal",
        "shield",
    ]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)

    for artifact in sorted_artifacts:
        print(
            f"{artifact['name']} "
            f"({artifact['power']} power)"
        )

    print("\nTesting power filter...")
    filtered_mages = power_filter(mages, 70)

    for mage in filtered_mages:
        print(
            f"{mage['name']} "
            f"({mage['power']} power)"
        )

    print("\nTesting spell transformer...")
    transformed_spells = spell_transformer(spells)
    print(" ".join(transformed_spells))

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(f"Maximum power: {stats['max_power']}")
    print(f"Minimum power: {stats['min_power']}")
    print(f"Average power: {stats['avg_power']}")


if __name__ == "__main__":
    main()
