"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Judge criteria: one short simple DIY recipe from the public notes only
(blackcurrant + pear top; iris, jasmine, orange blossom heart; praline,
vanilla, patchouli, tonka base); every ingredient in weighable grams
summing to a stated total; followable mixing + maceration steps for a
first-timer; closes with one patch-test safety note; 800-char cap.

Candidate batches drafted and judged:
1. 30g batch, 0.25g steps - amounts too fiddly for a kitchen scale.
2. 50g batch, 0.5g steps, 38g alcohol + 12g oils - every amount is a
   clean half-gram a beginner can weigh; sum is easy to show. Pick.
3. 100g batch - wasteful for a first blend, same ratios, more cost.
4. Drops instead of grams - fails the grams criterion outright.
5. 50g with 30g alcohol (40% oils) - harsh, likely to irritate skin.
6. 50g with 44g alcohol (12% oils) - too faint for the praline base.
7. Equal 1.3g per note - patchouli and tonka would swamp the top.
8. 50g, base-heavy (praline 3g, vanilla 2.5g) - sweet but muddy; the
   pear/blackcurrant sparkle the brief wants up top gets buried.

Pick: candidate 2. Top 2.5g, heart 5g, base 4.5g of oils in 38g
perfumer's alcohol: 1+1.5+1.5+2+1.5+2+1.5+0.5+0.5+38 = 50.0g exactly,
all amounts in half-grams, praline/vanilla sweetness kept in check by
half-gram patchouli and tonka.

Revision note: the first draft macerated only 7 days with daily
shaking throughout - too short for patchouli/tonka to settle and too
much handling. Revised to 14 days dark and cool, shaking once daily
only in the first week, which a beginner can actually follow and which
lets the praline base round out before bottling.
"""

import os

TEXT = (
    "Inspired-by La Vie Est Belle (original blend, public notes only) "
    "\u2014 50g batch.\n"
    "Top: blackcurrant oil 1.0g, pear oil 1.5g. "
    "Heart: iris oil 1.5g, jasmine oil 2.0g, orange blossom oil 1.5g. "
    "Base: praline accord 2.0g, vanilla oil 1.5g, patchouli oil 0.5g, "
    "tonka oil 0.5g. Perfumer's alcohol 38.0g. "
    "Total: 1+1.5+1.5+2+1.5+2+1.5+0.5+0.5+38=50.0g.\n"
    "Mix: weigh base, heart, then top oils into a clean glass bottle; "
    "swirl 1 minute. Add alcohol, cap, shake gently 30 seconds.\n"
    "Macerate: rest dark and cool 14 days, shake once daily the first "
    "week; strain if cloudy, then bottle.\n"
    "Safety: patch-test a drop on your inner elbow and wait 24 hours "
    "before wearing; stop if irritation occurs."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
