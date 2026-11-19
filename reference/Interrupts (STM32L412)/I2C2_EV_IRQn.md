---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 2af24106d5c3
---
# I2C2_EV_IRQn

**I2C2 Event Interrupt**

| | |
|---|---|
| IRQ number | `33` |
| Vector table entry | 49 |
| Handler | `I2C2_EV_IRQHandler` |
| Peripherals | [[STM32L412 I2C2|I2C2]] |

## Using it
```c
NVIC_SetPriority(I2C2_EV_IRQn, 5);
NVIC_EnableIRQ(I2C2_EV_IRQn);

void I2C2_EV_IRQHandler(void)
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
