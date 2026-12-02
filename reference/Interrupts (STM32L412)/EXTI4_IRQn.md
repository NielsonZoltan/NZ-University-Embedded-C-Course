---
tags: [reference, interrupt, stm32l412]
status: stub
gen: d879c33679ad
---
# EXTI4_IRQn

**EXTI Line4 Interrupt**

| | |
|---|---|
| IRQ number | `10` |
| Vector table entry | 26 |
| Handler | `EXTI4_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI4_IRQn, 5);
NVIC_EnableIRQ(EXTI4_IRQn);

void EXTI4_IRQHandler(void)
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
