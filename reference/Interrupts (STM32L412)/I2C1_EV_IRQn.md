---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 0c0e92bb4506
---
# I2C1_EV_IRQn

**I2C1 Event Interrupt**

| | |
|---|---|
| IRQ number | `31` |
| Vector table entry | 47 |
| Handler | `I2C1_EV_IRQHandler` |
| Peripherals | [[STM32L412 I2C1|I2C1]] |

## Using it
```c
NVIC_SetPriority(I2C1_EV_IRQn, 5);
NVIC_EnableIRQ(I2C1_EV_IRQn);

void I2C1_EV_IRQHandler(void)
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
