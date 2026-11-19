---
tags: [reference, function, ll, module-system]
status: stub
gen: 2c6936d9db4d
---
# LL_FLASH_EnableDataCacheReset

**Enable Data cache reset**

```c
void LL_FLASH_EnableDataCacheReset(void);
```

## Returns
None

## Notes from ST
- bit can be written only when the data cache is disabled

## Registers it touches
- `FLASH_ACR` `DCRST`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
