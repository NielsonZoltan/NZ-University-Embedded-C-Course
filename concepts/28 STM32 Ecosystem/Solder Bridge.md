---
tags: [concept, stm32, group-documents]
status: seed
---
# Solder Bridge

## The idea
A pad pair on a board you bridge or open with solder to change connections.

## Why it matters
Solder bridges (SBxx) let a board be reconfigured without new parts: closing or opening them connects or separates signals, such as shared header pins or the ST-LINK's link to the target. A surprising pin behaviour on a dev board is often a closed bridge.

## In our designs
- On Nucleo-32 boards some Arduino pins are tied together by default; UM1956 lists each bridge and its default state.
- Bridges are tiny; use flux and a fine tip, and check with a meter afterwards.

## Related
- [[User Manual (board)]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- A pin you set as input reads the level of another pin. What board feature could cause that?
- Where do you find the default state of each solder bridge?

## My notes


## Sources
- ST UM1956, *STM32 Nucleo-32 boards user manual*.

