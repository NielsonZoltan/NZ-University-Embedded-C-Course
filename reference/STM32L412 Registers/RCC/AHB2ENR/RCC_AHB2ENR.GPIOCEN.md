---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: a962761c8343
---
# RCC_AHB2ENR.GPIOCEN

**IO port C clock enable**

| | |
|---|---|
| Register | [[RCC_AHB2ENR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB2ENR_GPIOCEN`, `RCC_AHB2ENR_GPIOCEN_Msk`, `RCC_AHB2ENR_GPIOCEN_Pos` |

## In C
```c
RCC->AHB2ENR |= RCC_AHB2ENR_GPIOCEN;    // set
RCC->AHB2ENR &= ~RCC_AHB2ENR_GPIOCEN;   // clear
if (RCC->AHB2ENR & RCC_AHB2ENR_GPIOCEN) { }  // test
```

## Related
- [[RCC_AHB2ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
