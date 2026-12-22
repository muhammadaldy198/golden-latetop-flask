# SPDX-License-Identifier: MIT
import os

# Golden Late-Top Decigram: 89g, 16.0g fragrance + 73g alcohol.
# Vanilla heaviest 3.2g, bergamot smallest 0.1g. Checkpoints 5.9/10.6/16.0.
RECIPE = (
    "Golden Late-Top Decigram, a J'adore-inspired perfume for "
    "one 89g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 73g perfumer's "
    "alcohol, base first: vanilla 3.2g, musk 1.6g, cedar 0.8g, "
    "blackberry 0.3g; scale checkpoint 5.9g, reweigh if it "
    "misses. Heart next: jasmine 1.9g, rose 1.2g, "
    "lily-of-the-valley 0.5g, tuberose 0.4g, freesia 0.3g, "
    "plum 0.2g, orchid 0.1g, violet 0.1g; checkpoint 10.6g. "
    "Cure base and heart 14 days, then add top: pear 2.1g, "
    "magnolia 1.0g, melon 0.8g, peach 0.7g, mandarin 0.7g, "
    "bergamot 0.1g, smallest because it shouts; checkpoint "
    "16.0g. If any supplier IFRA limit is lower, cut that note "
    "to the limit and top up alcohol. Shake daily week one, "
    "cure 14 more days cool dark; paper-test day 21 and 28, "
    "pear first, jasmine-rose heart, vanilla-musk trail. Patch "
    "test inner forearm 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
