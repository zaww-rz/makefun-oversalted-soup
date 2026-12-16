"""Save the Oversalted Soup — writes the rescue plan to /output/entry.txt."""

import os

ENTRY = """1. Ladle 4 cups of broth into a container to freeze as salty stock — nothing wasted.
2. Pour 4 cups hot water into the pot. Add 2 small diced potatoes, 1 cup frozen peas or corn, and no salt.
3. Boil, then simmer 10 minutes until the potato is tender. Stir twice.
4. Taste. Still harsh? Swap 2 more cups of broth for 2 cups hot water; simmer 3 minutes.
5. Off the heat, stir in 1 teaspoon lemon juice or vinegar and 1 tablespoon butter or olive oil. Serve with plain bread or rice.
Why it works: replacing salty broth lowers the salt in every spoonful; unsalted bulk, acid, and fat round out what remains.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
