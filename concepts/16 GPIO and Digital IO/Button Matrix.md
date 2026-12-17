---
tags: [concept, gpio, group-inputs]
status: seed
---
# Button Matrix

## The idea
Buttons wired in rows and columns, scanned to read many keys with few pins.

Put the buttons on a grid: each button connects one row wire to one column wire. With R rows and
C columns you read R × C buttons using only R + C pins. A 4 × 4 keypad needs 8 pins for 16 keys;
a 64-key keyboard as 8 × 8 needs 16 pins instead of 64. The firmware reads it by
[[Keypad Scanning|scanning]] one row at a time.

## Why it matters
- **Pin savings** grow with size, which is why every keypad and keyboard is built this way.
- **Ghosting**: if three buttons at three corners of a rectangle are pressed, current can flow
  through all three and make the fourth corner look pressed too. A diode in series with each button
  blocks the reverse path and fixes it; cheap keypads leave them out and only guarantee one or two
  keys at a time.
- **Masking**: without diodes some combinations can't be told apart at all.

## In our designs
- Not part of the course modules yet. On the NUCLEO-L412KB a 4 × 4 keypad would need 8 free GPIOs:
  4 row outputs and 4 column inputs with pull-ups.

## Related
- [[Keypad Scanning]]
- [[Diode]]
- [[Push Button]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- How many pins does a 5 × 6 matrix need, and how many buttons does it read?
- Draw three pressed keys that create a ghost, and show where a diode stops it.
- Why do cheap membrane keypads usually guarantee only one key at a time?

## My notes


## Sources
- Keyboard matrices, ghosting and per-key diodes: general practice, not checked against a source.
