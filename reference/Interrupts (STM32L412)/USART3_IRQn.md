---
tags: [reference, interrupt, stm32l412]
status: stub
gen: b73b1856a04f
---
# USART3_IRQn

**USART3 global Interrupt**

| | |
|---|---|
| IRQ number | `39` |
| Vector table entry | 55 |
| Handler | `USART3_IRQHandler` |
| Peripherals | [[STM32L412 GPIOA|GPIOA]] |

## Using it
```c
NVIC_SetPriority(USART3_IRQn, 5);
NVIC_EnableIRQ(USART3_IRQn);

void USART3_IRQHandler(void)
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
