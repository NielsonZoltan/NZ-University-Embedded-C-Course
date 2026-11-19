---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 8fa6521c8dd8
---
# TSC_IOGCSR.G2S

**Analog I/O group x status**

| | |
|---|---|
| Register | [[TSC_IOGCSR]] |
| Bits | `[17]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOGCSR_G2S`, `TSC_IOGCSR_G2S_Msk`, `TSC_IOGCSR_G2S_Pos` |

## In C
```c
TSC->IOGCSR |= TSC_IOGCSR_G2S;    // set
TSC->IOGCSR &= ~TSC_IOGCSR_G2S;   // clear
if (TSC->IOGCSR & TSC_IOGCSR_G2S) { }  // test
```

## Related
- [[TSC_IOGCSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
