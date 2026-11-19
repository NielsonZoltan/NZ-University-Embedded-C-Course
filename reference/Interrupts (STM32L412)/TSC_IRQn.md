---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 462261aaf994
---
# TSC_IRQn

**Touch Sense Controller global interrupt**

| | |
|---|---|
| IRQ number | `77` |
| Vector table entry | 93 |
| Handler | `TSC_IRQHandler` |
| Peripherals | [[STM32L412 TSC|TSC]] |

## Using it
```c
NVIC_SetPriority(TSC_IRQn, 5);
NVIC_EnableIRQ(TSC_IRQn);

void TSC_IRQHandler(void)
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
