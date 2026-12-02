---
tags: [concept, electronics, group-measurement]
status: seed
---
# Oscilloscope

## The idea
Shows voltage over time, so you can see edges, noise and timing.

The screen is voltage (vertical, volts/division) against time (horizontal, seconds/division). The
**trigger** is the key control: it tells the scope which event to line up on (e.g. "a falling
edge on channel 1 crossing 1.6 V"), so a repeating signal stands still and a one-off event can be
caught with single-shot mode.

Things to get right:
- **Ground clip short and connected.** A long ground lead adds ringing that isn't really there.
- **Probe 10×** for most digital work; it loads the circuit less than 1×.
- **Bandwidth and sample rate** at least a few times the fastest edge you care about.

## Why it matters
Firmware often "works" in the debugger but the hardware doesn't do what you think. The scope
answers questions code can't: is the pin really toggling? How long does the ISR take? Is the
supply dipping when the motor starts? Is the I2C edge too slow?

## In our designs
- **Timing an ISR**: set a GPIO at the start of the interrupt handler, clear it at the end, and
  measure the pulse width. Cheap and exact.
- Checking PWM frequency and duty from a timer (Module 4), and [[Dead Time]] between
  complementary outputs.
- For protocols with many lines (SPI, I2C), a [[Logic Analyzer]] decodes the bytes; use the scope
  when the *analog* shape (edges, levels, noise) is the question.

## Related
- [[Logic Analyzer]]
- [[Probe]]
- [[Electronics Fundamentals - Index]]

## Check yourself
- What does the trigger do, and why does the trace "roll" without one?
- How would you measure how long `HAL_UART_Transmit()` blocks for, using a GPIO and a scope?
- Why can a long ground lead show ringing that isn't really on the board?

## My notes


## Sources
- Probe and trigger practice: general practice, not checked against a source.
- Module 4: [04_timers_interrupts/README.md](../../04_timers_interrupts/README.md)
