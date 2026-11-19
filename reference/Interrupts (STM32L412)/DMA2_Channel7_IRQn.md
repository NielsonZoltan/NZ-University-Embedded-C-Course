---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 16de1d844546
---
# DMA2_Channel7_IRQn

**DMA2 Channel 7 global interrupt**

| | |
|---|---|
| IRQ number | `69` |
| Vector table entry | 85 |
| Handler | `DMA2_Channel7_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel7_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel7_IRQn);

void DMA2_Channel7_IRQHandler(void)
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
