---
tags: [reference, function, ll, module-utils]
status: stub
gen: bf0cdf6e6b6d
---
# LL_GetFlashSize

**Get Flash memory size**

```c
uint32_t LL_GetFlashSize(void);
```

## Returns
FLASH_SIZE[15:0]: Flash memory size

## Notes from ST
- This bitfield indicates the size of the device Flash memory expressed in Kbytes. As an example, 0x040 corresponds to 64 Kbytes.

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.h`
