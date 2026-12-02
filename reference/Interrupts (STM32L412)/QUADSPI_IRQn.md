---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 1d813a5b4312
---
# QUADSPI_IRQn

**Quad SPI global interrupt**

| | |
|---|---|
| IRQ number | `71` |
| Vector table entry | 87 |
| Handler | `QUADSPI_IRQHandler` |
| Peripherals | [[STM32L412 GPIOC|GPIOC]] |

## Using it
```c
NVIC_SetPriority(QUADSPI_IRQn, 5);
NVIC_EnableIRQ(QUADSPI_IRQn);

void QUADSPI_IRQHandler(void)
{
    // check and clear the peripheral's flag first
}
```

## Related
- [[Interrupt Service Routine]]
- [[NVIC]]
- [[Vector Table]]
- [[STM32L412 Interrupt List]]

## My notes


## Sources
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
