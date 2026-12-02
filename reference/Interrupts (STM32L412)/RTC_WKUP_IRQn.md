---
tags: [reference, interrupt, stm32l412]
status: stub
gen: a862947f07e4
---
# RTC_WKUP_IRQn

**RTC Wakeup interrupt through the EXTI line**

| | |
|---|---|
| IRQ number | `3` |
| Vector table entry | 19 |
| Handler | `RTC_WKUP_IRQHandler` |

## Using it
```c
NVIC_SetPriority(RTC_WKUP_IRQn, 5);
NVIC_EnableIRQ(RTC_WKUP_IRQn);

void RTC_WKUP_IRQHandler(void)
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
