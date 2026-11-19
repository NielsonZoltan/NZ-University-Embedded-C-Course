---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 5c677a69d350
---
# DMA1_Channel6_IRQn

**DMA1 Channel 6 global Interrupt**

| | |
|---|---|
| IRQ number | `16` |
| Vector table entry | 32 |
| Handler | `DMA1_Channel6_IRQHandler` |
| Peripherals | [[STM32L412 DMA1|DMA1]] |

## Using it
```c
NVIC_SetPriority(DMA1_Channel6_IRQn, 5);
NVIC_EnableIRQ(DMA1_Channel6_IRQn);

void DMA1_Channel6_IRQHandler(void)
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
