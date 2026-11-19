---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 0c6df1875f71
---
# DMA1_Channel3_IRQn

**DMA1 Channel 3 global Interrupt**

| | |
|---|---|
| IRQ number | `13` |
| Vector table entry | 29 |
| Handler | `DMA1_Channel3_IRQHandler` |
| Peripherals | [[STM32L412 DMA1|DMA1]] |

## Using it
```c
NVIC_SetPriority(DMA1_Channel3_IRQn, 5);
NVIC_EnableIRQ(DMA1_Channel3_IRQn);

void DMA1_Channel3_IRQHandler(void)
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
