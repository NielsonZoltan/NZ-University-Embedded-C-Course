---
tags: [reference, interrupt, stm32l412]
status: stub
gen: a5f53d93ae7f
---
# TIM1_BRK_TIM15_IRQn

**TIM1 Break interrupt and TIM15 global interrupt**

| | |
|---|---|
| IRQ number | `24` |
| Vector table entry | 40 |
| Handler | `TIM1_BRK_TIM15_IRQHandler` |
| Peripherals | [[STM32L412 TIM15|TIM15]] |

## Using it
```c
NVIC_SetPriority(TIM1_BRK_TIM15_IRQn, 5);
NVIC_EnableIRQ(TIM1_BRK_TIM15_IRQn);

void TIM1_BRK_TIM15_IRQHandler(void)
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
