---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 31f35c699623
---
# SPI2_IRQn

**SPI2 global Interrupt**

| | |
|---|---|
| IRQ number | `36` |
| Vector table entry | 52 |
| Handler | `SPI2_IRQHandler` |

## Using it
```c
NVIC_SetPriority(SPI2_IRQn, 5);
NVIC_EnableIRQ(SPI2_IRQn);

void SPI2_IRQHandler(void)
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
