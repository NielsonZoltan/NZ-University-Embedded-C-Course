---
tags: [reference, interrupt, stm32l412]
status: stub
gen: fe041378a06e
---
# ADC1_2_IRQn

**ADC1, ADC2 SAR global Interrupts**

| | |
|---|---|
| IRQ number | `18` |
| Vector table entry | 34 |
| Handler | `ADC1_2_IRQHandler` |

## Using it
```c
NVIC_SetPriority(ADC1_2_IRQn, 5);
NVIC_EnableIRQ(ADC1_2_IRQn);

void ADC1_2_IRQHandler(void)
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
