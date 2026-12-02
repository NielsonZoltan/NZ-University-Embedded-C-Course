---
tags: [reference, function, ll, module-system]
status: stub
gen: 0201fb9cb422
---
# LL_FLASH_IsPrefetchEnabled

**Check if Prefetch buffer is enabled**

```c
uint32_t LL_FLASH_IsPrefetchEnabled(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `FLASH_ACR` `PRFTEN`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
