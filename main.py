import random

from fastmcp import FastMCP

mcp = FastMCP(
    name="Dice Roller",
    instructions="You are a dice roller. You can roll dice with the roll_dice tool.",
)


@mcp.tool
def roll_dice(n_dice: int) -> list[int]:
    """Roll `n_dice` 6-sided dice and return the results.

    Args:
        n_dice: The number of dice to roll. Must be between 1 and 100.

    Returns:
        A list of integers representing the results of the dice rolls.
        The list will have `n_dice` elements.
        The elements will be between 1 and 6.
    """
    if n_dice < 1 or n_dice > 100:
        raise ValueError("n_dice must be between 1 and 100")
    return [random.randint(1, 6) for _ in range(n_dice)]


if __name__ == "__main__":
    mcp.run()
