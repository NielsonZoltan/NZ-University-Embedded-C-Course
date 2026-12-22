---
tags: [concept, debugging, group-debug-hardware]
status: seed
---
# First Bring-Up with a Debugger

## The idea
Getting a new board from no power to your own code running, one proven step at a time.

A new board can fail in the power, the soldering, the debug link, the clock, the build or your code. Load a full
application first and a failure could be any of them. So climb a ladder where **each step adds one unknown**. When a step
fails, start with what you just added and revisit the earlier checks as needed.

| Step | Do this | What it checks | If it fails, suspect |
|---|---|---|---|
| 1 | Check for shorts, then power up from a current-limited supply | no short, rails correct | soldering, wrong part, a part rotated |
| 2 | Measure the reset pin | the chip is allowed to run | reset held low, missing pull-up, supply too low |
| 3 | Connect the probe and read the chip's ID | the debug port responds | [[Debug Connections]] |
| 4 | Read some memory, then write and read back RAM | the link is reliable, not just alive | clock too fast, long wires |
| 5 | Load a tiny program and halt at `main` | flash, linker script, start-up code | wrong chip selected, boot mode |
| 6 | Toggle one pin and measure its **period** | your code runs, and the clock is what you think | clock setup, crystal |
| 7 | Print one line | a peripheral, its pins and its baud rate | pin mapping, clock |
| 8 | Unplug the probe and power-cycle | the board works on its own | boot mode, semihosting |

Once the ID reads correctly, move on to memory access and execution. Each reaches parts of the chip that an ID read
doesn't exercise. Keep the final power-cycle check with the probe disconnected.

### What's in the file you load
The build makes an **ELF file** (`.elf`; TI's tools call it `.out`). It holds two different things:

- **The program:** bytes that go into the chip.
- **The symbols:** a map from addresses back to function names, variables and source lines. These stay on the **PC**. The
  chip never sees them.

That explains the debugger's menu:

| Choice | Writes to the chip? | Gives the debugger names? | Use it when |
|---|---|---|---|
| **Load program** | yes | yes | you changed the code |
| **Load symbols only** | no | yes | the right code is already there and you want to inspect it without downloading again |
| **Flash only** (a programmer tool) | yes | no | production, or no debugging needed |

Load symbols and **attach without reset** to examine a board that's stuck right now: loading the program would wipe out the
evidence. The symbols must come from the **same build** as the code in the chip. If they don't, the debugger still shows
source lines, but the wrong ones: breakpoints land in odd places and stepping jumps around.

### What "emulation" means
Long ago, an **in-circuit emulator** was a box that replaced the processor and imitated it, so you could see inside.
Modern chips have debug hardware built in, so the **real chip runs your real code** and the probe only controls it. The old
word stayed, especially at TI, where the debug probe is often called an emulator. It doesn't mean simulation. A
**simulator** runs the code on the PC, with no chip.

Two places where the word still matters:

- **Emulation boot (TI C2000).** The boot ROM checks whether a probe is connected. If it is, it takes the boot choice from
  RAM, not from the boot pins or the chip's one-time settings. So a board can start perfectly with the probe and do
  nothing without it. That's what step 8 catches.
- **Peripherals during a halt.** Stopping the core doesn't automatically stop the timers. A watchdog can reset the chip while you
  read a variable, and a PWM output can keep running or freeze **on**. Set what each does during a halt before you use
  breakpoints with a motor or a heater connected. On STM32 this is [[Debug MCU Configuration]].

### A project from scratch
An IDE wizard hides these, but every bare-metal project has the same five parts:

1. **The exact chip**, so the compiler targets the right core and the headers name the right registers.
2. **A linker script**: where flash and RAM are, and what goes in each. See [[Linker Script]].
3. **Start-up code and a vector table**: what runs before `main`. See [[Startup Code]].
4. **Clock setup**: until it runs, the chip uses a default internal clock.
5. **A debug configuration**: which probe, which chip, which ELF file.

Start with the wizard's empty project or the vendor's blink example. Prove the ladder with it, then add your code. If
your version breaks, you have a working one to compare with.

### When it never reaches `main`
Halt it and ask **where is the program counter?**

- **In the default or fault handler:** something ran and crashed. See [[HardFault Analysis]].
- **In the ROM area:** the boot mode chose the built-in bootloader, not your flash.
- **Somewhere meaningless:** look at the first two words of flash. On a Cortex-M the first is the initial stack pointer,
  so it should be a RAM address. The second is the start address, so it should be in flash, and odd. All `F`s means the flash is
  empty.

## Why it matters
- A new board and new code at the same time is the hardest debugging there is. The ladder splits it into small questions.
- "It works in the debugger" and "it works" are different claims. Only a power cycle without the probe proves the second.
- Choosing "load program" by habit destroys the state of a board you were trying to diagnose.

## In our designs
Practise on a **NUCLEO-L412KB**, where steps 1 to 4 should already pass:

1. Make an empty CubeIDE project, toggle PB3 every 500 ms, and halt at `main`.
2. Measure the period. If it's off by a neat ratio, the clock isn't what the code believes.
3. Let it run, then attach with symbols only and no reset. Halt and see where it is, without restarting it.
4. Change one line, rebuild, **don't** load it, and attach again. See how a mismatched ELF file misleads you.
5. Power it from a charger, with no PC. Does it still blink?

## Related
- [[Debugger]]
- [[Debug Connections]]
- [[ELF File]]
- [[Startup Code]]
- [[Boot Mode]]
- [[Semihosting]]
- [[Scientific Debugging]]
- [[Debugging and Testing - Index]]

## Check yourself
- The probe reads the chip's ID, but the program never reaches `main`. What have you ruled out, and what's left?
- A board in the field is frozen. You have the ELF file it was built from. Which load option, and do you reset?
- Breakpoints stop on blank lines and stepping jumps around. Name a likely cause.
- It runs with the probe and is dead without it. Give two possible causes.
- Why measure the period of the first blink and not just look at it?

## My notes


## Sources
- Load program vs load symbols: [TI E2E: load program and load symbol](https://e2e.ti.com/support/tools/code-composer-studio-group/ccs/f/code-composer-studio-forum/1252537/codecomposer-question-on-load-program-and-load-symbol)
  (search extract read, not the full thread).
- Emulation boot: TI SPRACA2A, *TMS320F28x Boot Features and Configurations*, and SPRUJH3, *Getting Started with
  Bootloading on C2000 Microcontrollers* (search extracts read, not the full documents). Details differ by device.
- The ladder, the history of "emulation", halt behaviour and the program-counter checks: general practice (Claude), not
  checked against a specific source.
