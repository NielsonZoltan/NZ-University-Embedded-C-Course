---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 4ccfe0733c51
---
# TAMP_STAMP_IRQn

**Tamper and TimeStamp interrupts through the EXTI line**

| | |
|---|---|
| IRQ number | `2` |
| Vector table entry | 18 |
| Handler | `TAMP_STAMP_IRQHandler` |

## Using it
```c
NVIC_SetPriority(TAMP_STAMP_IRQn, 5);
NVIC_EnableIRQ(TAMP_STAMP_IRQn);

void TAMP_STAMP_IRQHandler(void)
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
