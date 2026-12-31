---
tags: [concept, stm32, group-software]
status: seed
---
# HAL Status

## The idea
HAL_OK, HAL_ERROR, HAL_BUSY, HAL_TIMEOUT: what most HAL functions return. Check it.

## Why it matters
Most HAL calls return `HAL_StatusTypeDef`: `HAL_OK`, `HAL_ERROR`, `HAL_BUSY` or `HAL_TIMEOUT`. Ignoring it hides timeouts and busy peripherals, which then show up much later as missing data.

## In our designs
- Check every call: `if (HAL_I2C_Master_Transmit(&hi2c1, addr << 1, buf, n, 10) != HAL_OK) { ... }`.
- `HAL_BUSY` usually means a previous `_IT`/`_DMA` transfer hasn't finished; the handle's `ErrorCode` gives detail after `HAL_ERROR`.

## Related
- [[Error Codes]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What does `HAL_BUSY` usually mean?
- Where do you look for detail after a call returns `HAL_ERROR`?

## My notes


## Sources
- ST UM1884, *Description of STM32L4/L4+ HAL and low-layer drivers*.

