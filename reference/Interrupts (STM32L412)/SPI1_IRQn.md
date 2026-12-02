---
tags: [reference, interrupt, stm32l412]
status: stub
gen: e6fa57cc464b
---
# SPI1_IRQn

**SPI1 global Interrupt**

| | |
|---|---|
| IRQ number | `35` |
| Vector table entry | 51 |
| Handler | `SPI1_IRQHandler` |
| Peripherals | [[STM32L412 SPI2|SPI2]] |

## Using it
```c
NVIC_SetPriority(SPI1_IRQn, 5);
NVIC_EnableIRQ(SPI1_IRQn);

void SPI1_IRQHandler(void)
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
