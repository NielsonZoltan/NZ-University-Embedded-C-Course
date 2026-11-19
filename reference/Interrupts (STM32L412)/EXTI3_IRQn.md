---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 90ae33234232
---
# EXTI3_IRQn

**EXTI Line3 Interrupt**

| | |
|---|---|
| IRQ number | `9` |
| Vector table entry | 25 |
| Handler | `EXTI3_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(EXTI3_IRQn, 5);
NVIC_EnableIRQ(EXTI3_IRQn);

void EXTI3_IRQHandler(void)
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
