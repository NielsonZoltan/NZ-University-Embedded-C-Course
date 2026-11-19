---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 2d1f929eee31
---
# COMP_IRQn

**COMP1 Interrupt**

| | |
|---|---|
| IRQ number | `64` |
| Vector table entry | 80 |
| Handler | `COMP_IRQHandler` |
| Peripherals | [[STM32L412 COMP|COMP]] |

## Using it
```c
NVIC_SetPriority(COMP_IRQn, 5);
NVIC_EnableIRQ(COMP_IRQn);

void COMP_IRQHandler(void)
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
