# NOTE — does the centre axis precess in 3D? and what five directions do to the bands (2026-12-26 11:05)

Tally with Casey. Not corpus. Part A is exact mathematics. Part B is exact counting. Part C is
a POST HOC comparison with listings I already knew; it is an observation, not a test.

## Casey (10:48, verbatim)
"Yes, try to see when the axis begins to precess in 3D (ienergy level) or if it does precess
at all, 4D will be a bigger wobble and full precession at 5D. In fact if the axis is to
opposing points on the 3D sphere we may be able to find the echo of 4D and 5D that blurs 3D."

## Output
```
A. Which rotations move which axis (10 rotations of the five directions)
   3D rotations (s,s)     count 3   moves u: no   moves x0: no
   4D-only turns (s,u)    count 3   moves u: yes  moves x0: no
   5D-only turns (s,x0)   count 3   moves u: no   moves x0: yes
   internal turn (u,x0)   count 1   moves u: yes  moves x0: yes
   under 3D rotations, l(l+1) of: 4D-only turns [np.float64(2.0), np.float64(2.0), np.float64(2.0)] | 5D-only turns [np.float64(2.0), np.float64(2.0), np.float64(2.0)] | internal turn [np.float64(0.0)]

B. Five-direction vibration bands, split as (spatial quanta, internal quanta)
   band 1: 5 states (check C(N+4,4) = 5)
      spatial 1, internal 0: parity -, orbital L = [1], internal copies 1, states 3
      spatial 0, internal 1: parity +, orbital L = [0], internal copies 2, states 2
   band 2: 15 states (check C(N+4,4) = 15)
      spatial 2, internal 0: parity +, orbital L = [2, 0], internal copies 1, states 6
      spatial 1, internal 1: parity -, orbital L = [1], internal copies 2, states 6
      spatial 0, internal 2: parity +, orbital L = [0], internal copies 3, states 3
   band 3: 35 states (check C(N+4,4) = 35)
      spatial 3, internal 0: parity -, orbital L = [3, 1], internal copies 1, states 10
      spatial 2, internal 1: parity +, orbital L = [2, 0], internal copies 2, states 12
      spatial 1, internal 2: parity -, orbital L = [1], internal copies 3, states 9
      spatial 0, internal 3: parity +, orbital L = [0], internal copies 4, states 4

C. Same bands by parity:   five directions            | six directions (quark model)
   band 1:  +   2   -   3                    |  - 6 only
   band 2:  +   9   -   6                    |  + 21 only
   band 3:  +  16   -  19                    |  - 56 only

D. Listed states: energy above the ground state (nominal masses, MeV; PDG 2024 table fetched 10:50)
   N(1440) 1/2+ ****    +501
   N(1520) 3/2- ****    +581
   N(1535) 1/2- ****    +596
   N(1650) 1/2- ****    +711
   N(1675) 5/2- ****    +736
   N(1700) 3/2- ***     +761
   N(1710) 1/2+ ****    +771
   D(1600) 3/2+ ****    +368
   D(1620) 1/2- ****    +388
   D(1700) 3/2- ****    +468
   negative-parity states listed between 1850 and 2150: N(1875)3/2- ***, N(1895)1/2- ****, N(2060)5/2- ***, N(2120)3/2- ***, D(1900)1/2- ***, D(1930)5/2- ***, D(1940)3/2- **
```

## A. Precession: which rotations move which axis
Five directions: three spatial, the 4D axis u, the centre axis x0.
1. **In 3D the centre axis does not precess at all, at any energy.** The three ordinary
   rotations leave both u and x0 fixed. To 3D they are not directions; they are labels.
2. **4D wobble:** the three 4D-only turns move u and leave x0 fixed. So the 4D wobble is of
   the *second* axis, not the centre axis. (A refinement of Casey's sentence.)
3. **5D precession:** the three 5D-only turns move x0. Full precession of the centre axis is
   a 5D statement, as Casey said.
4. **One turn mixes the two axes with each other** (u into x0). It is a scalar under 3D
   rotations, so it is the only motion of the axes that 3D physics permits without any
   spatial direction being involved.
5. **The six turns that tip an axis into space each carry one unit of angular momentum**
   (checked: l(l+1) = 2). An isolated 3D state cannot do that by itself; it has to hand a
   unit of angular momentum to something leaving. **That is the form of a decay, and a decay
   rate is a line width.** So "the echo of 4D and 5D that blurs 3D" has an exact
   counterpart: three 4D operators and three 5D operators, each a spin-1 transition. This
   says what kind of thing the blur is. It does not compute a width.
6. "Two opposing points": the centre axis meets the sphere at two poles. A single quantum
   along the axis is odd between them. Under the boundary identification (x, θ) ~ (−x, θ+π)
   such a state must sit on an odd clock level (the rule p ≡ m mod 2 of 12-25).

## B. What five directions do to the vibration bands
Split each band by quanta in the three spatial directions and in the two internal ones.
**An internal quantum costs a step up the ladder but does not flip parity and adds no orbital
angular momentum.** So five-direction bands are parity-mixed; six-direction (quark model)
bands have one parity each (table C of the output).
- Band 1: three states with one spatial quantum (negative parity, L = 1) and **two with one
  internal quantum (positive parity, L = 0).**
- Band 2: L = 2 and L = 0 positive; **two copies of L = 1 negative**; three more L = 0
  positive.

## C. Observation against the listings (POST HOC)
These are three long-standing oddities, which I knew before doing B:
1. **The lowest excited nucleon has the "wrong" parity.** N(1440) 1/2+ sits 501 MeV above
   the proton, below the first negative-parity states (581 to 761). Six directions put it two
   steps up; it is found at one. Same for Δ(1600) 3/2+ (368 above Δ, against 388 and 468).
   In B these are exactly the band-1 internal-quantum states: positive parity, L = 0, one
   step up.
2. **Negative-parity states near 1.9 GeV** (seven listed, six of them established). Six
   directions have none at the second step; they are usually assigned to the third and come
   out too low. B has negative-parity L = 1 states in band 2.
3. **Parity doubling**: excited states of opposite parity lying close together. B produces
   it at every band.
**Honest weight:** B was built from Casey's centre axis and yesterday's ladder, not from
these oddities, and it is whole-number structure with nothing adjustable. But I recognised
the pattern as soon as the table printed, so this is not a prediction. It is a reason to
take the five-direction structure seriously enough to do it properly.

## D. What "properly" needs (not done)
1. **The spin-flavour rule.** Three identical quarks must be symmetric under exchange. In
   six directions the two relative coordinates carry that symmetry. In five, how the three
   spatial and two internal directions transform under exchange of quarks is undefined, and
   without it there is no list of states by spin, parity and type. Most natural guess,
   flagged as a guess: the two internal directions form the exchange doublet.
2. **The stiffness of the internal directions.** B assumes an internal quantum costs the
   same as a spatial one. The listings suggest slightly less (501 against 581 and up).
   BST would have to supply that ratio.
3. **A frozen forward test.** Once 1 is fixed: the list of second-band states five
   directions forbids and the list it adds. The sealed half (mesons) is still unopened and
   the same split by spatial and internal quanta applies there.

## E. Flags
- For Keeper/Lyra: the corpus has the three spatial directions and colour both as V₁₂
  (T2545). The five-direction reading uses 1 + 3 + 1. Whether the two "1"s can carry quanta
  for a three-quark state is a question for the Peirce structure.
- For Cal: C is post hoc by my own account; ruling requested on whether B alone (parity-mixed
  bands from 3 + 2) is new or already in the literature under another name. I have not
  searched.
