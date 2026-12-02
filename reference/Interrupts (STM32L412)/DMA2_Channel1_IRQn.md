---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 21c8732473a4
---
# DMA2_Channel1_IRQn

**DMA2 Channel 1 global Interrupt**

| | |
|---|---|
| IRQ number | `56` |
| Vector table entry | 72 |
| Handler | `DMA2_Channel1_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel1_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel1_IRQn);

void DMA2_Channel1_IRQHandler(void)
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
