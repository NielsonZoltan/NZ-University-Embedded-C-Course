---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 98f4310f734b
---
# DMA2_Channel4_IRQn

**DMA2 Channel 4 global Interrupt**

| | |
|---|---|
| IRQ number | `59` |
| Vector table entry | 75 |
| Handler | `DMA2_Channel4_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel4_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel4_IRQn);

void DMA2_Channel4_IRQHandler(void)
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
