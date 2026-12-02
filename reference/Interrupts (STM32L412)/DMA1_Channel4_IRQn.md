---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 7bbe59200290
---
# DMA1_Channel4_IRQn

**DMA1 Channel 4 global Interrupt**

| | |
|---|---|
| IRQ number | `14` |
| Vector table entry | 30 |
| Handler | `DMA1_Channel4_IRQHandler` |
| Peripherals | [[STM32L412 DMA1|DMA1]] |

## Using it
```c
NVIC_SetPriority(DMA1_Channel4_IRQn, 5);
NVIC_EnableIRQ(DMA1_Channel4_IRQn);

void DMA1_Channel4_IRQHandler(void)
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
