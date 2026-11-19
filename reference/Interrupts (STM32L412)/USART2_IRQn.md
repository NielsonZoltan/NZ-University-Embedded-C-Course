---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 9779d4edc91d
---
# USART2_IRQn

**USART2 global Interrupt**

| | |
|---|---|
| IRQ number | `38` |
| Vector table entry | 54 |
| Handler | `USART2_IRQHandler` |
| Peripherals | [[STM32L412 QUADSPI|QUADSPI]] |

## Using it
```c
NVIC_SetPriority(USART2_IRQn, 5);
NVIC_EnableIRQ(USART2_IRQn);

void USART2_IRQHandler(void)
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
