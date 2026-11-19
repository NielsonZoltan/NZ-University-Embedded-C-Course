---
tags: [reference, interrupt, stm32l412]
status: stub
gen: e05e99e2b97b
---
# DMA2_Channel2_IRQn

**DMA2 Channel 2 global Interrupt**

| | |
|---|---|
| IRQ number | `57` |
| Vector table entry | 73 |
| Handler | `DMA2_Channel2_IRQHandler` |
| Peripherals | [[STM32L412 DMA2|DMA2]] |

## Using it
```c
NVIC_SetPriority(DMA2_Channel2_IRQn, 5);
NVIC_EnableIRQ(DMA2_Channel2_IRQn);

void DMA2_Channel2_IRQHandler(void)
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
