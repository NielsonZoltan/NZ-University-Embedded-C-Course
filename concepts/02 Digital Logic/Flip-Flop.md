---
tags: [concept, logic, group-sequential-logic]
status: seed
---
# Flip-Flop

## The idea
An edge-triggered memory element: samples its input on a clock edge. Registers are rows of flip-flops.

The most common one, the D flip-flop, has an input D, a clock and an output Q. On each rising
clock edge Q takes whatever D was just before the edge, and then holds it until the next edge,
no matter what D does in between. So one flip-flop stores one bit, and changes only on the clock.

For this to work, D has to be steady for a short time before the edge (setup time) and after it
(hold time). If it changes inside that window the flip-flop can go "metastable": undecided for a
while before falling one way.

## Why it matters
- Every register you write in C (`GPIOB->ODR`, a timer's ARR) is a row of 32 flip-flops. Your
  write lands on a clock edge of the peripheral's bus clock, which is why a peripheral with no
  clock enabled ignores writes (see [[Peripheral Clock Enable]]).
- Signals from outside the chip (buttons, other chips' outputs) aren't synchronised to the MCU's
  clock. The STM32 passes inputs through synchroniser flip-flops so firmware reads a clean 0 or 1.

## In our designs
- A GPIO output pin holds its level after you write ODR because a flip-flop is holding it; the
  CPU can go on doing other things.
- A timer counter is flip-flops plus an adder: each clock edge loads "count + 1".

## Related
- [[D Flip-Flop]]
- [[Register (hardware)]]
- [[Digital Logic - Index]]

## Check yourself
- What happens to Q if D changes halfway between two clock edges?
- What are setup and hold time, and what goes wrong if they are violated?
- Why does writing to a peripheral register do nothing if the peripheral's clock is off?

## My notes


## Sources
- D flip-flop behaviour, setup/hold and metastability: general practice, not checked against a source.
- Peripheral clock gating on the STM32L412: RM0394, RCC section.
