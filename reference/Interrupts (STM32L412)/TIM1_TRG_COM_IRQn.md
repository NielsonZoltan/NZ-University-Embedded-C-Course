---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 9242c1f17c5e
---
# TIM1_TRG_COM_IRQn

**TIM1 Trigger and Commutation Interrupt**

| | |
|---|---|
| IRQ number | `26` |
| Vector table entry | 42 |
| Handler | `TIM1_TRG_COM_IRQHandler` |
| Peripherals | [[STM32L412 TIM1|TIM1]] |

## Using it
```c
NVIC_SetPriority(TIM1_TRG_COM_IRQn, 5);
NVIC_EnableIRQ(TIM1_TRG_COM_IRQn);

void TIM1_TRG_COM_IRQHandler(void)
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
