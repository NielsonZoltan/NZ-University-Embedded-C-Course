---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: cfb5e79c3619
---
# TSC_ICR.MCEIC

**Max count error interrupt clear**

| | |
|---|---|
| Register | [[TSC_ICR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_ICR_MCEIC`, `TSC_ICR_MCEIC_Msk`, `TSC_ICR_MCEIC_Pos` |

## In C
```c
TSC->ICR |= TSC_ICR_MCEIC;    // set
TSC->ICR &= ~TSC_ICR_MCEIC;   // clear
if (TSC->ICR & TSC_ICR_MCEIC) { }  // test
```

## Related
- [[TSC_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
