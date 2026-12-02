---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 48afcb7b6000
---
# DMA1_Channel2_IRQn

**DMA1 Channel 2 global Interrupt**

| | |
|---|---|
| IRQ number | `12` |
| Vector table entry | 28 |
| Handler | `DMA1_Channel2_IRQHandler` |
| Peripherals | [[STM32L412 DMA1|DMA1]] |

## Using it
```c
NVIC_SetPriority(DMA1_Channel2_IRQn, 5);
NVIC_EnableIRQ(DMA1_Channel2_IRQn);

void DMA1_Channel2_IRQHandler(void)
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
