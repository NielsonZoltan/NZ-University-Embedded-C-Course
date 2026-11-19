---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 811c77a1f685
---
# LPTIM2_IRQn

**LP TIM2 interrupt**

| | |
|---|---|
| IRQ number | `66` |
| Vector table entry | 82 |
| Handler | `LPTIM2_IRQHandler` |
| Peripherals | [[STM32L412 LPUART1|LPUART1]] |

## Using it
```c
NVIC_SetPriority(LPTIM2_IRQn, 5);
NVIC_EnableIRQ(LPTIM2_IRQn);

void LPTIM2_IRQHandler(void)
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
