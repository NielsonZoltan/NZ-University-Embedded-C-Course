---
tags: [concept, stm32, group-software]
status: seed
---
# ioc File

## The idea
The CubeMX project file storing the pin and peripheral configuration.

## Why it matters
The `.ioc` file is the CubeMX project: pin assignments, clock tree and peripheral settings. The generated C code is rebuilt from it, so it is the source of truth for the hardware setup and belongs in version control.

## In our designs
- Commit the `.ioc` with the code; review changes to it like code, since one line can move a pin.
- It is plain text (key=value), so diffs are readable.

## Related
- [[STM32CubeMX]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why must the `.ioc` file be committed?
- What happens to hand edits in generated init code when someone regenerates from the `.ioc`?

## My notes


## Sources
- ST UM1718, *STM32CubeMX for STM32 configuration and initialization C code generation*.

