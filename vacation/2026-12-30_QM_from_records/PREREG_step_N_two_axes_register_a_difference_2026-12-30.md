# PREREG step N: a record registers on exactly two axes, as a difference between the two
(2026-12-30 21:01 by the clock, Tally. Frozen and pushed before computing.)

## Casey 21:00 (verbatim)
"We have a 'null word' saying nothing when 'both see in the same direction'. To me that
means 2 axies measure a difference."

## Frozen statements (worked by hand; nothing computed yet)
N1 For each axis i: (the pair's total spin along i) squared = (1 + J_i)/2, J_i the joint
   record. It is 1 where the two sites' spins agree on that axis and 0 where they differ.
N2 Every written word registers 1 on exactly TWO axes and 0 on the third. The null word
   registers on none. Registering on all three is impossible (the handedness ties the
   product). So the count is 0 or 2, never 1 or 3.
N3 Two unshared sites with spins a, b: the word that does not register on axis k has
   weight (1 + a.b - 2 a_k b_k)/4; the null has (1 - a.b)/4.
N4 The two particles of a decay have opposite handedness, so at v = c "spins agree on an
   axis" = "motions opposite along it". Then: both moving the same way along axis 3:
   null 1/2, and the only written word is the one registering on the two axes ACROSS the
   motion (1/2). Moving oppositely along axis 3: null 0; each written word registers on
   axis 3 and one axis across (1/2 each).
## Fail
Any of N1-N4 false to rounding.
## Disclosure
Identities of the pair algebra (steps C, H, I). I expect a pass.
