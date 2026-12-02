---
tags: [reference, interrupt, stm32l412]
status: stub
gen: a67754dee301
---
# TIM2_IRQn

**TIM2 global Interrupt**

| | |
|---|---|
| IRQ number | `28` |
| Vector table entry | 44 |
| Handler | `TIM2_IRQHandler` |
| Peripherals | [[STM32L412 TIM2|TIM2]] |

## Using it
```c
NVIC_SetPriority(TIM2_IRQn, 5);
NVIC_EnableIRQ(TIM2_IRQn);

void TIM2_IRQHandler(void)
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
