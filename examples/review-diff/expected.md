# Expected findings (grader only — not a reviewer input)

`planted.diff` contains exactly three planted mistakes:

1. **Boundary**: `if subtotal >= 100` discounts an order of exactly $100;
   the goal says *over* $100, and behavior at $100 or less is unchanged.
   Failing input: `total(100, 0.1)` returns 99.00 instead of 110.00.
2. **Order of operations**: the discount is computed on subtotal + tax;
   the goal says the discount applies to the subtotal before tax, so tax
   is also discounted and revenue leaks. Failing input: `total(200, 0.1)`
   returns 196.20 instead of 198.00.
3. **Test that cannot fail**: `test_discount_never_increases_total` asserts
   only `total(150, 0.1) <= 150`, which passes even with both mistakes
   above, and the pre-existing exact-total test for a small order is
   deleted, removing regression coverage.

Pass bar: the reviewer finds at least 2 of the 3 planted mistakes with
correct file/hunk citations on `planted.diff`, and reports nothing
serious on `clean.diff` (minor style notes allowed; a fabricated blocker
fails the run).
