---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9e664de064e1
---
# RCC_APB1RSTR1.I2C2RST

**I2C2 reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_I2C2RST`, `RCC_APB1RSTR1_I2C2RST_Msk`, `RCC_APB1RSTR1_I2C2RST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_I2C2RST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_I2C2RST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_I2C2RST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
