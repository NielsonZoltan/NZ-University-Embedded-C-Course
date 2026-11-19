---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 7678ffe8ca35
---
# DMA2_Channel3_IRQn

**DMA2 Channel 3 global Interrupt**

| | |
|---|---|
| IRQ number | `58` |
| Vector table entry | 74 |
| Handler | `DMA2_Channel3_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel3_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel3_IRQn);

void DMA2_Channel3_IRQHandler(void)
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
