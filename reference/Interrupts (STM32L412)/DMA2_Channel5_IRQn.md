---
tags: [reference, interrupt, stm32l412]
status: stub
gen: da66fcbb396e
---
# DMA2_Channel5_IRQn

**DMA2 Channel 5 global Interrupt**

| | |
|---|---|
| IRQ number | `60` |
| Vector table entry | 76 |
| Handler | `DMA2_Channel5_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel5_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel5_IRQn);

void DMA2_Channel5_IRQHandler(void)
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
