---
tags: [reference, function, ll, module-system]
status: stub
gen: 281ef9b76c76
---
# LL_FLASH_EnableInstCacheReset

**Enable Instruction cache reset**

```c
void LL_FLASH_EnableInstCacheReset(void);
```

## Returns
None

## Notes from ST
- bit can be written only when the instruction cache is disabled

## Registers it touches
- `FLASH_ACR` `ICRST`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
