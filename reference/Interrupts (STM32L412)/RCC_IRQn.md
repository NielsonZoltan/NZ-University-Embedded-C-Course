---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 22ba93c27356
---
# RCC_IRQn

**RCC global Interrupt**

| | |
|---|---|
| IRQ number | `5` |
| Vector table entry | 21 |
| Handler | `RCC_IRQHandler` |

## Using it
```c
NVIC_SetPriority(RCC_IRQn, 5);
NVIC_EnableIRQ(RCC_IRQn);

void RCC_IRQHandler(void)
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
