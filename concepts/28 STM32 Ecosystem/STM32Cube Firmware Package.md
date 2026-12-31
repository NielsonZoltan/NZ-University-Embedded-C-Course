---
tags: [concept, stm32, group-software]
status: seed
---
# STM32Cube Firmware Package

## The idea
A series' HAL, LL, CMSIS, middleware and examples (STM32CubeL4).

## Why it matters
One download per series (STM32CubeL4 here) with everything ST provides in software: CMSIS headers, HAL and LL drivers, middleware and many example projects for ST boards. The examples are often the fastest way to see a peripheral working.

## In our designs
- CubeIDE downloads it on first use into its repository folder; `Projects/` holds examples for boards in the series.
- Note the package version in your project; HAL behaviour sometimes changes between versions.

## Related
- [[HAL (Hardware Abstraction Layer)]]
- [[LL (Low-Layer) Drivers]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What four kinds of content does an STM32Cube package contain?
- Why record the Cube package version used by a project?

## My notes


## Sources
- ST, *STM32CubeL4* firmware package release notes and `Drivers/`, `Middlewares/`, `Projects/` folders.

