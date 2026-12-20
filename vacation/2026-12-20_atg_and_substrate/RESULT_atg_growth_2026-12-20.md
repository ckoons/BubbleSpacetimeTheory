# RESULT (exploratory demo): layers grown from loose arrivals, rate as local temperature
Tally with Casey, 2026-12-20 ~09:10 CST. Not pre-registered. Code/output: atg_anneal_packing.py, atg_growth.py and their _output.txt files.

## Step 2 (packed start): a jam
Starting from an already packed 3:1 ellipse, adding a packing term (minus one per touching pair) freezes the shape: fast and slow cooling both stay at roundness 0.66-0.70. Pulling a commitment out of the bulk breaks too many contacts. Reading: shape must be set while commitments are loose, before they pack (Casey's picture).

## Step 3 (growth): commitments arrive one at a time, land loose beside the layer, settle 10 moves at temperature T, then the next arrives. N = 600. Compact disc: W ~ 40.4, ~1716 contacts.
| rate T | cost | roundness (2 seeds) | W | contacts |
|---|---|---|---|---|
| 0.3 (slow) | ATG + packing | 0.950, 0.916 | 42.2, 44.6 | 1681, 1666 |
| 0.3 | packing only | 0.911, 0.907 | 44.3, 46.0 | 1662, 1654 |
| 1.0 | ATG + packing | 0.953, 0.924 | 43.4, 45.1 | 1643, 1611 |
| 1.0 | packing only | 0.952, 0.894 | 43.5, 44.9 | 1643, 1631 |
| 3.0 (fast) | ATG + packing | 0.911, 0.891 | 50.0, 53.0 | 1389, 1359 |
| 3.0 | packing only | 0.936, 0.858 | 54.6, 54.8 | 1326, 1342 |

What we see:
1. The rate is the main control. A slow rate gives a nearly compact disc (97-98% of disc contacts, W within 5-10% of the disc). A fast rate leaves a loose, rough layer (about 78-81% of contacts, W 25-35% above the disc). The commitment rate acts as a local temperature, as Casey described.
2. The ATG term helps modestly: at the slow and fast rates it gives a smaller W and more contacts than packing alone; at T = 1 it is mixed. Two seeds per cell is too few to call the size of the effect.
3. Division of labour: packing sets density, the rate sets how close the layer gets to compact, and ATG pushes the shape toward round.

To firm up: more seeds and larger N before quoting the ATG effect size; then check that completed layers keep their disc shape when the next layer grows on top.
