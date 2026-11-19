---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 0dcbe7cc7a4e
---
# I2C3_ER_IRQn

**I2C3 error interrupt**

| | |
|---|---|
| IRQ number | `73` |
| Vector table entry | 89 |
| Handler | `I2C3_ER_IRQHandler` |
| Peripherals | [[STM32L412 I2C3|I2C3]] |

## Using it
```c
NVIC_SetPriority(I2C3_ER_IRQn, 5);
NVIC_EnableIRQ(I2C3_ER_IRQn);

void I2C3_ER_IRQHandler(void)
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
