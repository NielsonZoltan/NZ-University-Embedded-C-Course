# Skills Checklist

Use this to find out where you are, and to see what "done" looks like. **Take a level's test first. If you
pass, skip that level's list.** Do the reasoning without AI, because you can't review work you
couldn't have done yourself. Looking up exact values (register bits, limits, syntax) in a datasheet or manual is fine.

Each level has a **test**. Pass the test and you're at that level.

---

## Level 1: Reads C

You can read ordinary C and say what it will do.

- [ ] Explain the difference between declaring and defining a variable or function
- [ ] Say what `*p`, `&x`, `p->x` and `arr[i]` each mean, and how `arr[i]` relates to `*(arr + i)`
- [ ] Set, clear, toggle and test a bit from memory (`|=`, `&= ~`, `^=`, `&`)
- [ ] Convert any hex digit to binary and back instantly (flashcards: Number Systems)
- [ ] Explain what `static` does on a local variable, and on a global
- [ ] Explain why a string needs one more byte than its length
- [ ] Use `struct`, `enum` and `typedef` in your own code

**Test:** predict every output in [Module 2](02_c_in_depth/) exercises 2 and 3 with at most one mistake.

---

## Level 2: Writes C safely

You know where C bites, and you catch it in your own code and in AI-generated code.

- [ ] Split code into `.c`/`.h` modules with include guards, and fix "undefined reference" errors
- [ ] Use function pointers to register and call a callback
- [ ] Predict integer promotion, signed/unsigned comparison, and truncation results
- [ ] Do ADC-style maths in fixed point, widening before you multiply
- [ ] Predict `sizeof` a struct with padding, and explain endianness
- [ ] Explain what undefined behaviour is and name three ways to cause it
- [ ] Read `const uint8_t *p` vs `uint8_t *const p` correctly

**Test:** Module 2 exercise 4 predictions with at most one mistake, plus the [ring buffer](02_c_in_depth/examples/6_ring_buffer.c) passing all its tests, written by you.

---

## Level 3: Firmware-ready

You can bring up a peripheral and debug it when it doesn't work.

- [ ] Explain why `volatile` is needed on a variable shared with an ISR, and what it does *not* protect against
- [ ] Spot a race condition between the main loop and an interrupt, and fix it
- [ ] Enable a peripheral's clock and configure a GPIO with registers only (CMSIS, no HAL)
- [ ] Calculate a timer's PSC and ARR for a given frequency
- [ ] Explain UART framing, SPI modes (CPOL/CPHA), and I2C addressing with ACK/NACK
- [ ] Explain what happens between reset and `main()` (vector table, .data copy, .bss zeroing)
- [ ] Use breakpoints, watch variables, and step through code in the debugger
- [ ] Bring up an unfamiliar board one step at a time, and say what each step proves
- [ ] Choose between loading a program and loading only its symbols
- [ ] Find the register you need in the reference manual, starting from the peripheral name

**Test:** take any example from modules 3 to 6 and explain every line out loud, including why each
`volatile` is there and what happens if an interrupt fires halfway through the main loop.

---

## Level 4: Independent

You can design firmware and work from a datasheet alone.

- [ ] Bring up a new sensor from its datasheet alone (no example code)
- [ ] Structure a project as drivers, application logic and state machines
- [ ] Use DMA to move data without the CPU
- [ ] Debug with a logic analyzer or oscilloscope: see the bus, compare it with what you expected
- [ ] Review an AI-written driver and find the bug in it
- [ ] Choose between polling, interrupts and DMA for a given job, and justify it

**Test:** the [Module 9 capstone](09_capstone/), built mostly by you, with a short write-up of one bug you hit and how you found it.

---

## Where AI fits

| Let AI do it | You need to own it |
|---|---|
| Boilerplate, HAL calls, syntax you'd look up anyway | Knowing whether the code is *correct* |
| A first draft of a driver | Reading the datasheet to check its register values |
| Explaining an error message | Debugging on real hardware (AI can't see your scope) |
| Writing tests | Spotting races, overflows and undefined behaviour |
