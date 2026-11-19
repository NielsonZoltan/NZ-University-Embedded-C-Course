---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: f2368361ad89
---
# TSC_CR.PGPSC

**pulse generator prescaler**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[14:12]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_PGPSC`, `TSC_CR_PGPSC_Msk`, `TSC_CR_PGPSC_Pos` |

## In C
```c
uint32_t v = (TSC->CR & TSC_CR_PGPSC_Msk) >> TSC_CR_PGPSC_Pos;  // read
TSC->CR = (TSC->CR & ~TSC_CR_PGPSC_Msk) | (new_value << TSC_CR_PGPSC_Pos);  // write
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
