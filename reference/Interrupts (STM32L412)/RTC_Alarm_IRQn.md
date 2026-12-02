---
tags: [reference, interrupt, stm32l412]
status: stub
gen: d938c535040a
---
# RTC_Alarm_IRQn

**RTC Alarm (A and B) through EXTI Line Interrupt**

| | |
|---|---|
| IRQ number | `41` |
| Vector table entry | 57 |
| Handler | `RTC_Alarm_IRQHandler` |

## Using it
```c
NVIC_SetPriority(RTC_Alarm_IRQn, 5);
NVIC_EnableIRQ(RTC_Alarm_IRQn);

void RTC_Alarm_IRQHandler(void)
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
