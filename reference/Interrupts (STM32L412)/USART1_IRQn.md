---
tags: [reference, interrupt, stm32l412]
status: stub
gen: db0118bf784c
---
# USART1_IRQn

**USART1 global Interrupt**

| | |
|---|---|
| IRQ number | `37` |
| Vector table entry | 53 |
| Handler | `USART1_IRQHandler` |
| Peripherals | [[STM32L412 USART1|USART1]] |

## Using it
```c
NVIC_SetPriority(USART1_IRQn, 5);
NVIC_EnableIRQ(USART1_IRQn);

void USART1_IRQHandler(void)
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
