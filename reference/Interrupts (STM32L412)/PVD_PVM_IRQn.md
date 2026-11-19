---
tags: [reference, interrupt, stm32l412]
status: stub
gen: e5e7e464a682
---
# PVD_PVM_IRQn

**PVD/PVM1/PVM3/PVM4 through EXTI Line detection Interrupts**

| | |
|---|---|
| IRQ number | `1` |
| Vector table entry | 17 |
| Handler | `PVD_PVM_IRQHandler` |
| Peripherals | [[STM32L412 EXTI|EXTI]] |

## Using it
```c
NVIC_SetPriority(PVD_PVM_IRQn, 5);
NVIC_EnableIRQ(PVD_PVM_IRQn);

void PVD_PVM_IRQHandler(void)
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
