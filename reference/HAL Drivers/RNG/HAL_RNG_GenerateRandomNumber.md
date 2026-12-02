---
tags: [reference, function, hal, module-rng]
status: stub
gen: 62f7b574e5bb
---
# HAL_RNG_GenerateRandomNumber

**Generates a 32-bit random number.**

```c
HAL_StatusTypeDef HAL_RNG_GenerateRandomNumber(RNG_HandleTypeDef *hrng, uint32_t *random32bit);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.
- `random32bit`: pointer to generated random number variable if successful.

## Returns
HAL status

## Notes from ST
- When several random data are output at the same time in an output buffer, this function checks value of RNG_FLAG_DRDY flag to know if valid random number is available in the DR register (RNG_FLAG_DRDY flag set whenever a random number is available through the RNG_DR register). After transitioning from 0 to 1 (random number available), RNG_FLAG_DRDY flag remains high until output buffer becomes empty after reading four words from the RNG_DR register, i.e. further function calls will immediately return a new u32 random number (additional words are available and can be read by the application, till RNG_FLAG_DRDY flag remains high). When no more random number data is available in DR register, RNG_FLAG_DRDY flag is automatically cleared. When random number are out on a single sample basis, each time the random number data is read the RNG_FLAG_DRDY flag is automatically cleared.

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
