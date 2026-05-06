import random
from fastmcp import FastMCP

mcp = FastMCP("Demo Server")

@mcp.tool
async def get_random_number(min: int, max: int) -> int:
    """Get a random number between min and max."""
    return random.randint(min, max)

@mcp.tool
async def roll_dice(n_dice:int=1,n_sides:int=6)->list[int]:
    """Rolls a number of dice with a specified number of sides."""
    return [random.randint(1,n_sides) for _ in range(n_dice)]

@mcp.tool
async def flip_coin(n_flips:int=1)->list[str]:
    """Flips a coin a specified number of times."""
    return [random.choice(["heads","tails"]) for _ in range(n_flips)]

@mcp.tool
async def add_number(a:int,b:int)->int:
    """Adds two numbers."""
    return a+b

if __name__ == "__main__":
    mcp.run()