---
tags: [reference, interrupt, stm32l412]
status: stub
gen: ef9120c89b9f
---
# EXTI15_10_IRQn

**External Line[15:10] Interrupts**

| | |
|---|---|
| IRQ number | `40` |
| Vector table entry | 56 |
| Handler | `EXTI15_10_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI15_10_IRQn, 5);
NVIC_EnableIRQ(EXTI15_10_IRQn);

void EXTI15_10_IRQHandler(void)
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
