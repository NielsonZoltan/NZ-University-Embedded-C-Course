---
tags: [reference, interrupt, stm32l412]
status: stub
gen: aa4ddddac1be
---
# CRS_IRQn

**CRS global interrupt**

| | |
|---|---|
| IRQ number | `82` |
| Vector table entry | 98 |
| Handler | `CRS_IRQHandler` |
| Peripherals | [[STM32L412 CRS|CRS]] |

## Using it
```c
NVIC_SetPriority(CRS_IRQn, 5);
NVIC_EnableIRQ(CRS_IRQn);

void CRS_IRQHandler(void)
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
