---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 2e1a87ba8e80
---
# EXTI1_IRQn

**EXTI Line1 Interrupt**

| | |
|---|---|
| IRQ number | `7` |
| Vector table entry | 23 |
| Handler | `EXTI1_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI1_IRQn, 5);
NVIC_EnableIRQ(EXTI1_IRQn);

void EXTI1_IRQHandler(void)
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
