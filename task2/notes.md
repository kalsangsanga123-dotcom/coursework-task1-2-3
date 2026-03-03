# Task 2 Notes

## Brute Force
- Tries every possible seating arrangement.
- Guaranteed to find a valid answer if one exists.
- Very slow for larger classes because permutations grow as n!.

## Heuristic
- Places the most constrained students first.
- Much faster in practice.
- May fail even when a valid arrangement exists.

## Validation Rule
For every adjacent pair:
- They must not be friends.
- They must not come from the same city.