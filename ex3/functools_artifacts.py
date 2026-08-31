#!/usr/bin/env python3

import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operations = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": operator.gt,
        "min": operator.lt,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")

    if operation == "max":
        return functools.reduce(
            lambda a, b: a if operations[operation](a, b) else b,
            spells,
        )

    if operation == "min":
        return functools.reduce(
            lambda a, b: a if operations[operation](a, b) else b,
            spells,
        )

    return functools.reduce(operations[operation], spells)


def partial_enchanter(
    base_enchantment: Callable,
) -> dict[str, Callable]:

    fire_enchantment = functools.partial(
        base_enchantment,
        power=50,
        element="fire",
    )

    ice_enchantment = functools.partial(
        base_enchantment,
        power=50,
        element="ice",
    )

    lightning_enchantment = functools.partial(
        base_enchantment,
        power=50,
        element="lightning",
    )

    return {
        "fire_enchant": fire_enchantment,
        "ice_enchant": ice_enchantment,
        "lightning_enchant": lightning_enchantment,
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n

    return (
        memoized_fibonacci(n - 1)
        + memoized_fibonacci(n - 2)
    )


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def dispatch(value: Any) -> str:
        return "Unknown spell type"

    @dispatch.register
    def _(value: int) -> str:
        return f"Damage spell: {value} damage"

    @dispatch.register
    def _(value: str) -> str:
        return f"Enchantment: {value}"

    @dispatch.register
    def _(value: list) -> str:
        return f"Multi-cast spell: {len(value)} spells"

    return dispatch


def base_enchantment(
    power: int,
    element: str,
    target: str,
) -> str:
    return (
        f"{element} enchantment on {target} "
        f"with {power} power"
    )


def main() -> None:
    print("Testing spell reducer...")

    spells = [10, 20, 30]

    print(f"Add: {spell_reducer(spells, 'add')}")
    print(f"Multiply: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Min: {spell_reducer(spells, 'min')}")

    print("\nTesting partial enchanter...")

    enchantments = partial_enchanter(base_enchantment)

    print(enchantments["fire_enchant"](target="Sword"))
    print(enchantments["ice_enchant"](target="Shield"))
    print(enchantments["lightning_enchant"](target="Staff"))

    print("\nTesting memoized fibonacci...")

    print(f"Fibonacci(10): {memoized_fibonacci(10)}")
    print(memoized_fibonacci.cache_info())

    print("\nTesting spell dispatcher...")

    dispatcher = spell_dispatcher()

    print(dispatcher(50))
    print(dispatcher("Flaming Sword"))
    print(dispatcher(["fireball", "heal", "shield"]))
    print(dispatcher(3.14))


if __name__ == "__main__":
    main()
