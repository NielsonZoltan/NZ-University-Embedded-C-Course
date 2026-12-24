---
tags: [concept, c-library, group-library]
status: seed
---
# Semihosting

## The idea
A way for target code to use the debugger host's I/O (printf to the IDE console). Hangs with no debugger attached.

## Why it matters
Semihosting lets `printf` and file I/O on the target go through the debugger to the host, with no UART wiring. Each call stops the core on a breakpoint instruction while the host does the work, so it is slow and changes timing.

## In our designs
- On Cortex-M it uses `BKPT 0xAB`. With no debugger attached that breakpoint raises a HardFault, so a semihosting build hangs when it runs standalone: remove it, or retarget to the UART, for anything that leaves the bench.
- Enable with `--specs=rdimon.specs -lrdimon` and call `initialise_monitor_handles()` at startup; the debug probe's GDB server must have semihosting turned on.

## Related
- [[Debugger]]
- [[C Standard Library - Index]]

## Check yourself
- Your board works under the debugger but hangs at power-up on its own. How could semihosting cause that?
- Why is semihosting a bad choice inside a timing-critical loop?

## My notes


## Sources
- Arm *Semihosting for AArch32 and AArch64* specification: M-profile uses `BKPT 0xAB`.
- Breakpoint with no debugger escalates to HardFault: Armv7-M Architecture Reference Manual DDI0403E, debug event behaviour (not checked to the section).
