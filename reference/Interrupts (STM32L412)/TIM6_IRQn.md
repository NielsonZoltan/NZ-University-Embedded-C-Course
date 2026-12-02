---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 3a410ada9dca
---
# TIM6_IRQn

**TIM6 global interrupt**

| | |
|---|---|
| IRQ number | `54` |
| Vector table entry | 70 |
| Handler | `TIM6_IRQHandler` |

## Using it
```c
NVIC_SetPriority(TIM6_IRQn, 5);
NVIC_EnableIRQ(TIM6_IRQn);

void TIM6_IRQHandler(void)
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
