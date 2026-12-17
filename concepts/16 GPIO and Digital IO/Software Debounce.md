---
tags: [concept, gpio, group-inputs]
status: seed
---
# Software Debounce

## The idea
Accepting a new button state only after it has been stable for some milliseconds.

Sample the raw input regularly (from a timer tick, SysTick, or the main loop), remember when it
last changed, and only accept the new level as the button's state once it has stayed the same for
a debounce time (10-20 ms is a common starting point):

```c
#define DEBOUNCE_MS 20u

static uint8_t  stable   = 1;   // released (pull-up reads 1)
static uint8_t  last_raw = 1;
static uint32_t changed_at;

void button_poll(void)          // call often: every 1-5 ms, or every main-loop pass
{
    uint8_t  raw = (uint8_t)HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_12);
    uint32_t now = HAL_GetTick();

    if (raw != last_raw) {                       // still bouncing: restart the timer
        last_raw   = raw;
        changed_at = now;
    } else if (raw != stable && (now - changed_at) >= DEBOUNCE_MS) {
        stable = raw;                            // stable long enough: accept it
        if (stable == 0) { on_press(); }         // active low: 0 = pressed
    }
}
```

`now - changed_at` with unsigned arithmetic stays correct when the tick counter wraps around.

Other common variants: a counter that must reach N identical samples, a shift register of the last
8 samples that must be all ones or all zeros, or a **lockout**: react to the first edge
immediately, then ignore the pin for the debounce time.

## Why it matters
It costs no hardware and is tunable in firmware. Polling a few times per millisecond is cheap,
and it avoids a burst of interrupts per press.

## In our designs
- Module 3's EXTI callback reacts to every edge. Two ways to debounce it: keep the interrupt but
  ignore edges that come less than ~20 ms after the last accepted one (compare `HAL_GetTick()`
  values, which come from [[SysTick]]); or drop the interrupt and call a polling function like the
  one above from the main loop.
- `HAL_GetTick()` counts milliseconds by default, so it's a ready-made clock for debouncing.

## Related
- [[Debouncing]]
- [[HAL_GetTick]]
- [[Polling]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- In the code above, why is the timer restarted every time the raw value changes?
- What's the trade-off of a lockout debounce compared with waiting for a stable level?
- Why is `(now - changed_at) >= DEBOUNCE_MS` safe when the tick counter overflows?

## My notes


## Sources
- Software debounce algorithms: Jack Ganssle, "A Guide to Debouncing" (ganssle.com, 2004; revised
  2008).
- `HAL_GetTick` and `HAL_GPIO_ReadPin`: ST STM32L4 HAL, UM1884; see [[HAL_GetTick]].
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
