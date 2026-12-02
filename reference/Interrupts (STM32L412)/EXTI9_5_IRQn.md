---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 0fba73589b11
---
# EXTI9_5_IRQn

**External Line[9:5] Interrupts**

| | |
|---|---|
| IRQ number | `23` |
| Vector table entry | 39 |
| Handler | `EXTI9_5_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI9_5_IRQn, 5);
NVIC_EnableIRQ(EXTI9_5_IRQn);

void EXTI9_5_IRQHandler(void)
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
