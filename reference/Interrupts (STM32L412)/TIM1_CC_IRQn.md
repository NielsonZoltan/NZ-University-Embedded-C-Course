---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 71fb53f6e2c1
---
# TIM1_CC_IRQn

**TIM1 Capture Compare Interrupt**

| | |
|---|---|
| IRQ number | `27` |
| Vector table entry | 43 |
| Handler | `TIM1_CC_IRQHandler` |
| Peripherals | [[STM32L412 TIM1|TIM1]] |

## Using it
```c
NVIC_SetPriority(TIM1_CC_IRQn, 5);
NVIC_EnableIRQ(TIM1_CC_IRQn);

void TIM1_CC_IRQHandler(void)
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
