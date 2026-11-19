---
tags: [reference, interrupt, stm32l412]
status: stub
gen: ee4aa606bc2a
---
# EXTI0_IRQn

**EXTI Line0 Interrupt**

| | |
|---|---|
| IRQ number | `6` |
| Vector table entry | 22 |
| Handler | `EXTI0_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI0_IRQn, 5);
NVIC_EnableIRQ(EXTI0_IRQn);

void EXTI0_IRQHandler(void)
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
