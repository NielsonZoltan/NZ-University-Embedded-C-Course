---
tags: [concept, gpio, group-inputs]
status: seed
---
# Keypad Scanning

## The idea
Driving one row at a time and reading the columns.

For a [[Button Matrix]] with column inputs pulled up:

1. Drive one row low; leave the other rows not driven (high impedance, or high).
2. Wait a few microseconds for the lines to settle.
3. Read the columns: a column reading 0 means the key at (this row, that column) is pressed.
4. Release the row and move to the next one. Repeat for every row, every few milliseconds.

```c
for (int r = 0; r < 4; r++) {
    ROW_PORT->BSRR = ROW_PIN(r) << 16;              // row r low; the other rows stay released (open-drain)
    delay_us(5);                                    // let the lines settle
    uint32_t cols = ~COL_PORT->IDR & COL_MASK;      // pressed columns read 0
    keys[r] = cols;
    ROW_PORT->BSRR = ROW_PIN(r);                    // row r released
}
```

(The macros stand for whichever pins you choose.)

## Why it matters
- **Use open-drain rows** (or switch unused rows to input). With push-pull rows, two keys pressed in
  the same column connect a row driven low to a row driven high: a short between two outputs.
- **Debounce each key**: scanning gives raw samples, so apply [[Software Debounce]] per key; the
  scan period itself is a convenient sample clock.
- Scanning every 5-10 ms is fast enough for humans and costs little CPU.
- To wake from sleep on a key press, drive all rows low and enable edge interrupts on the columns;
  any press then pulls a column low.

## In our designs
- Not used in the course modules yet. A scan fits naturally in a timer interrupt (module 4) or a
  main-loop task with `HAL_GetTick()` timing.
- On the STM32L412 the rows would be outputs with `OTYPER = 1` (open-drain) and the columns inputs
  with `PUPDR = 01` (pull-up).

## Related
- [[Button Matrix]]
- [[Open-Drain Output]]
- [[Software Debounce]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why wait a few microseconds after changing the active row before reading the columns?
- What goes wrong with push-pull rows when two keys in one column are pressed?
- How would you let a keypad wake the MCU from a low-power mode?

## My notes


## Sources
- Matrix scanning technique: general practice, not checked against a source.
- OTYPER/PUPDR settings: RM0394, GPIO registers.
