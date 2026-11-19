---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 411924cea57f
---
# LL_RCC_LSE_SetDriveCapability

**Set LSE oscillator drive capability**

```c
void LL_RCC_LSE_SetDriveCapability(uint32_t LSEDrive);
```

## Parameters
- `LSEDrive`: This parameter can be one of the following values: LL_RCC_LSEDRIVE_LOW LL_RCC_LSEDRIVE_MEDIUMLOW LL_RCC_LSEDRIVE_MEDIUMHIGH LL_RCC_LSEDRIVE_HIGH

## Returns
None

## Notes from ST
- The oscillator is in Xtal mode when it is not in bypass mode.

## Registers it touches
- [[RCC_BDCR.LSEDRV]] (`BDCR` `LSEDRV`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
