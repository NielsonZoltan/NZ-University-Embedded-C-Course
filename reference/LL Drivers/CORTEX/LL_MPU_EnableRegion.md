---
tags: [reference, function, ll, module-cortex]
status: stub
gen: bf7e4914c757
---
# LL_MPU_EnableRegion

**Enable a MPU region**

```c
void LL_MPU_EnableRegion(uint32_t Region);
```

## Parameters
- `Region`: This parameter can be one of the following values: LL_MPU_REGION_NUMBER0 LL_MPU_REGION_NUMBER1 LL_MPU_REGION_NUMBER2 LL_MPU_REGION_NUMBER3 LL_MPU_REGION_NUMBER4 LL_MPU_REGION_NUMBER5 LL_MPU_REGION_NUMBER6 LL_MPU_REGION_NUMBER7

## Returns
None

## Registers it touches
- `MPU_RASR` `ENABLE`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
