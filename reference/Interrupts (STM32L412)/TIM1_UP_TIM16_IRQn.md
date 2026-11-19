---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 8c189bc2c4f1
---
# TIM1_UP_TIM16_IRQn

**TIM1 Update Interrupt and TIM16 global interrupt**

| | |
|---|---|
| IRQ number | `25` |
| Vector table entry | 41 |
| Handler | `TIM1_UP_TIM16_IRQHandler` |

## Using it
```c
NVIC_SetPriority(TIM1_UP_TIM16_IRQn, 5);
NVIC_EnableIRQ(TIM1_UP_TIM16_IRQn);

void TIM1_UP_TIM16_IRQHandler(void)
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
