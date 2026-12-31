---
tags: [concept, stm32, group-software]
status: seed
---
# STM32CubeMonitor

## The idea
ST's tool for plotting variables from a running target.

## Why it matters
Plots and logs variables from a running target over ST-LINK without stopping the CPU, using a browser dashboard you build from flow blocks. Useful for watching a control loop or sensor value over time.

## In our designs
- It reads variables by address from the ELF file, so they must be global or static, not local.
- For simple cases, CubeIDE's Live Expressions do the same without another tool.

## Related
- [[Live Expressions]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why can't CubeMonitor plot a local variable?
- When would you use CubeMonitor instead of Live Expressions?

## My notes


## Sources
- ST, *STM32CubeMonitor* product page and getting-started wiki (wiki.st.com).

