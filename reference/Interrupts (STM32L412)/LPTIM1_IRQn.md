---
tags: [reference, interrupt, stm32l412]
status: stub
gen: b0310e91f559
---
# LPTIM1_IRQn

**LP TIM1 interrupt**

| | |
|---|---|
| IRQ number | `65` |
| Vector table entry | 81 |
| Handler | `LPTIM1_IRQHandler` |
| Peripherals | [[STM32L412 LPTIM1|LPTIM1]], [[STM32L412 LPTIM2|LPTIM2]] |

## Using it
```c
NVIC_SetPriority(LPTIM1_IRQn, 5);
NVIC_EnableIRQ(LPTIM1_IRQn);

void LPTIM1_IRQHandler(void)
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
