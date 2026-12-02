---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 35edf559bcff
---
# RNG_IRQn

**RNG global interrupt**

| | |
|---|---|
| IRQ number | `80` |
| Vector table entry | 96 |
| Handler | `RNG_IRQHandler` |
| Peripherals | [[STM32L412 RTC|RTC]] |

## Using it
```c
NVIC_SetPriority(RNG_IRQn, 5);
NVIC_EnableIRQ(RNG_IRQn);

void RNG_IRQHandler(void)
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
