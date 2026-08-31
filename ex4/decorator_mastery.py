#!/usr/bin/env python3

import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")

        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"Spell completed in {end - start:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[-1]

            if power < min_power:
                return "Insufficient power for this spell"

            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )

            return (
                f"Spell casting failed after "
                f"{max_attempts} attempts"
            )

        return wrapper

    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return (
            len(name) >= 3
            and all(
                char.isalpha() or char.isspace()
                for char in name
            )
        )

    @power_validator(min_power=10)
    def cast_spell(
        self,
        spell_name: str,
        power: int,
    ) -> str:
        return (
            f"Successfully cast {spell_name} "
            f"with {power} power"
        )


@spell_timer
def timed_spell(
    target: str,
    power: int,
) -> str:
    time.sleep(0.1)
    return f"Spell hit {target} with {power} power"


@retry_spell(max_attempts=3)
def unstable_spell() -> str:
    raise RuntimeError("Spell failed")


def main() -> None:
    print("Testing spell timer...")
    print(timed_spell("Dragon", 50))

    print("\nTesting power validator...")

    guild = MageGuild()

    print(guild.cast_spell("Fireball", 50))
    print(guild.cast_spell("Fireball", 5))

    print("\nTesting mage name validator...")

    print(MageGuild.validate_mage_name("Merlin"))
    print(MageGuild.validate_mage_name("Al"))
    print(MageGuild.validate_mage_name("Mage123"))

    print("\nTesting retry spell...")

    print(unstable_spell())


if __name__ == "__main__":
    main()
