---
tags: [reference, interrupt, stm32l412]
status: stub
gen: ec3dc0124d54
---
# LPUART1_IRQn

**LP UART1 interrupt**

| | |
|---|---|
| IRQ number | `70` |
| Vector table entry | 86 |
| Handler | `LPUART1_IRQHandler` |

## Using it
```c
NVIC_SetPriority(LPUART1_IRQn, 5);
NVIC_EnableIRQ(LPUART1_IRQn);

void LPUART1_IRQHandler(void)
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
