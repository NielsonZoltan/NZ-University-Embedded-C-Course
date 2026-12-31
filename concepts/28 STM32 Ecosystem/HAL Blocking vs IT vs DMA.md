---
tags: [concept, stm32, group-software]
status: seed
---
# HAL Blocking vs IT vs DMA

## The idea
Most HAL drivers come in three flavours: polling, interrupt (_IT) and DMA (_DMA).

## Why it matters
Picking the flavour decides what the CPU does while data moves. Blocking calls spin until done (simple, wastes CPU); `_IT` calls return at once and finish in an interrupt, with a callback per transfer; `_DMA` calls let the DMA move data while the CPU does other work, with an interrupt only at the end.

## In our designs
- `HAL_UART_Transmit(&huart2, buf, n, 100)` blocks up to 100 ms; `HAL_UART_Transmit_IT` and `HAL_UART_Transmit_DMA` return at once and call `HAL_UART_TxCpltCallback` when done.
- With `_IT` or `_DMA`, keep the buffer valid until the complete callback runs; a local array that goes out of scope breaks it.

## Related
- [[Polling]]
- [[DMA]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why must the buffer passed to `HAL_UART_Transmit_DMA` outlive the function call?
- For a 1 MB/s SPI stream, which flavour and why?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

