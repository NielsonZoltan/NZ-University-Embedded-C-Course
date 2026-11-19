---
tags: [reference, function, hal, module-core]
status: stub
gen: 24627ba1ed50
---
# HAL_SYSCFG_DisableMemorySwappingBank

**Disable the Internal FLASH Bank Swapping.**

```c
void HAL_SYSCFG_DisableMemorySwappingBank(void);
```

## Returns
None

## Notes from ST
- This function can be used only for STM32L4xx devices.
- The default state : Flash Bank1 mapped at 0x08000000 (and aliased @0x0000 0000) and Flash Bank2 mapped at 0x08100000 (and aliased at 0x00100000)

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
