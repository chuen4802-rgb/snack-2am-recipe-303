#!/usr/bin/env python3
"""Space 303: The 2 AM Three-Ingredient Snack Recipe Contest.

Judging lens, applied to every candidate below: (1) truly only three
ingredients, with salt, oil, butter and seasonings counted honestly rather
than smuggled in; (2) how good the combination actually sounds to eat;
(3) whether the ingredients plausibly sit in a home kitchen at 2 AM;
(4) whether the steps can be written plainly and followed half-asleep;
(5) whether the idea is memorable enough to survive a long entry list.
Each candidate is scored out of 5 per criterion, 25 total.

Candidates considered and eliminated:

 1. Pickle grilled cheese -- sandwich bread, sharp cheddar, dill pickle
    chips. 5/5/5/5/5 = 25. Exactly three, nothing for the pan and no
    seasoning hiding offstage. Cheese and pickle is a proven pairing:
    rich and gooey against salty, acidic crunch. Bread, sliced cheese and
    a pickle jar are classic fridge-door residents. The only technique is
    drying the pickles so the toast stays crisp, which is also the detail
    that makes it feel like a real recipe instead of a sandwich description.
    WINNER.
 2. Kimchi cheese toast -- bread, cheese, kimchi. 5/4/3/4/5 = 21. Funky,
    spicy and memorable, but a kimchi jar is far less universal at 2 AM
    than pickles, and its liquid fights the crisp toast.
 3. Egg and cheese tortilla melt -- tortilla, egg, cheese. 4/4/4/4/2 = 18.
    Tasty and plain, but the egg wants fat for the pan, which breaks the
    count, and a breakfast quesadilla is too generic to remember.
 4. Banana oat pancakes -- banana, egg, rolled oats. 5/3/4/3/4 = 19.
    A neat three-ingredient trick, yet the texture can turn gummy, the
    cakes stick without fat, and it reads more like breakfast prep than a
    2 AM craving.
 5. Crispy rice with egg and soy sauce -- leftover rice, egg, soy sauce.
    5/4/3/3/4 = 19. Savoury and clever, but it assumes leftover rice is
    waiting, and crisping it well without oil is fiddly when half-asleep.
 6. Peanut butter banana toast -- bread, peanut butter, banana.
    5/4/4/5/2 = 20. Dead simple and genuinely good, but it is assembly,
    not cooking, and almost everyone has already thought of it.
 7. Instant ramen with egg and frozen peas -- ramen pack, egg, peas.
    3/4/4/4/2 = 17. The seasoning packet makes the ingredient count
    arguable, and dressed-up instant ramen is the most obvious 2 AM answer
    in the field.
 8. Garlic butter pasta -- spaghetti, butter, garlic. 5/3/4/3/2 = 17.
    Honest three, but with no salt or cheese allowed it risks blandness,
    and boiling pasta is a bigger production than the hour deserves.
 9. Buttered popcorn -- kernels, butter, salt. 5/4/3/3/2 = 17. Counting
    the salt is honest, yet kernels and a popping setup are not in every
    kitchen, and the result is a bowl of popcorn, not an idea.
10. Apple slices with peanut butter and cinnamon -- apple, peanut butter,
    cinnamon. 5/3/4/5/2 = 19. Fresh and easy, but a snack plate rather
    than a recipe, and cinnamon spends the third slot on a whisper.
11. Cheese quesadilla with salsa -- tortilla, cheese, salsa.
    5/4/3/4/2 = 18. Salsa inside turns the tortilla soggy, a salsa jar is
    less certain than pickles, and the idea itself is well worn.
12. Buttered peas with parmesan -- frozen peas, butter, parmesan.
    5/3/3/4/3 = 18. Sweet, salty and oddly elegant, but it eats like a
    side dish and parmesan is a less reliable fridge resident.
13. Scrambled egg cheese toast -- bread, egg, cheese. 4/4/5/3/2 = 18.
    Everything is on hand, but scrambling without butter or oil is a
    compromise, and the result is plain breakfast at the wrong hour.
14. Peanut butter pickle sandwich -- bread, peanut butter, pickles.
    5/2/4/5/5 = 21. Unforgettable, certainly, but polarising in the wrong
    way: the judge has to believe it tastes good, and many will not.

The winner keeps the pickle's memorability, pairs it with melted cheddar
so the flavour claim is easy to believe, needs no pan fat or seasoning
beyond the three named ingredients, and turns on one plain, useful step:
dry the pickles first. That is the entry written below.
"""

import os
from pathlib import Path

ENTRY = (
    "Pickle Grilled Cheese, exactly three ingredients: 2 slices sandwich "
    "bread, 2 slices sharp cheddar, and 6 dill pickle chips. Pat the "
    "pickles dry with a "
    "paper towel so the bread stays crisp. Put one cheddar slice on each "
    "bread slice, arrange the pickles over one slice, and close the "
    "sandwich with the cheese facing inward. Toast it in a dry nonstick "
    "skillet over medium-low heat for 3 minutes per side, pressing gently, "
    "until both sides are deep golden and the cheese fully melts around "
    "the pickles. Rest 1 minute, cut diagonally, and eat hot: crisp, "
    "gooey, salty, and bright enough to wake you up just a little."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 450 <= len(ENTRY) <= 700, f"entry length out of range: {len(ENTRY)}"
    encoded = ENTRY.encode("utf-8")
    assert encoded.decode("utf-8") == ENTRY, "entry must round-trip as UTF-8"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
