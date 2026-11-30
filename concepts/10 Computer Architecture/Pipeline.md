---
tags: [concept, architecture, group-cpu]
status: seed
---
# Pipeline

## The idea
Overlapping the fetch, decode and execute of successive instructions. Cortex-M4 has a 3-stage pipeline.

Like a production line: while instruction 1 executes, instruction 2 is being decoded and
instruction 3 fetched. Each instruction still takes three steps, but one finishes every cycle,
so most simple instructions effectively cost one clock.

```
cycle:     1      2      3      4      5
instr 1:  Fetch  Decode Exec
instr 2:         Fetch  Decode Exec
instr 3:                Fetch  Decode Exec
```

A **branch** spoils this: the instructions already fetched behind it are the wrong ones and are
thrown away, so a taken branch costs extra cycles (the branch penalty). Loads that wait for slow
memory also stall the pipeline.

## Why it matters
- Cycle counts in the programming manual assume the pipeline is full and memory is fast.
- Flash is slower than the CPU at high clock speeds, so the core may wait on fetches. The STM32L4
  adds wait states (FLASH_ACR LATENCY) plus a prefetch buffer and instruction cache to hide them.
  You must raise the wait states *before* raising the clock, or the CPU fetches garbage.
- Reading the PC in Thumb code gives "current instruction + 4", a visible side effect of the
  pipeline.
- Tight timing loops written in C aren't reliable delays; use a [[Timer]] or the DWT cycle counter.

## In our designs
- CubeMX's generated `SystemClock_Config()` sets `FLASH_LATENCY_x` for you based on the clock you
  pick; look at it to see this rule in action.
- The Cortex-M55 in the STM32N6 has a deeper pipeline and caches, so cycle-exact reasoning is
  harder there and measuring (DWT cycle counter) beats counting.

## Related
- [[Instruction Cycle]]
- [[Branch Penalty]]
- [[Computer Architecture - Index]]

## Check yourself
- Why does a taken branch cost more cycles than a not-taken one?
- What happens if you switch the STM32L412 to 80 MHz without increasing the flash wait states?
- Why is a `for` loop a poor microsecond delay?

## My notes


## Sources
- 3-stage pipeline: Arm Cortex-M4 Technical Reference Manual (ARM DDI 0439), programmer's model / instruction timing.
- Flash wait states, prefetch and caches: RM0394, Embedded Flash memory section (FLASH_ACR).
