---
tags: [reference, interrupt, stm32l412]
status: stub
gen: ce0a7ccc6915
---
# FPU_IRQn

**FPU global interrupt**

| | |
|---|---|
| IRQ number | `81` |
| Vector table entry | 97 |
| Handler | `FPU_IRQHandler` |

## Using it
```c
NVIC_SetPriority(FPU_IRQn, 5);
NVIC_EnableIRQ(FPU_IRQn);

void FPU_IRQHandler(void)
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
