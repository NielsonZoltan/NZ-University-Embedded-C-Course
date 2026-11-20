# Module 2: C in Depth

Module 1 got you writing C. This module is about **reading** it: predicting exactly what code does,
including the parts that compile cleanly and still break on the board. Everything here runs on
your PC with the same gcc setup as Module 1, so there's no hardware needed yet.

The rule for this module: **every time you see `// PREDICT`, write your answer down before you run
the code.** Guessing wrong, then finding out why, is the whole point. The answers are at the bottom.

---

## ✅ Topics Covered

- How a C program is built: preprocessor, then compiler, then linker
- Header files, include guards, `extern`, and `static` for private module data
- Pass-by-value, pointers to pointers, `const` placement, function pointers and callbacks
- Strings, `'\0'`, buffer overflows, `snprintf`, and arrays decaying to pointers
- Integer promotion, signed vs unsigned, overflow, truncation, and fixed-point maths
- Struct padding, `packed`, unions, and endianness
- Writing a ring buffer, the standard way to pass data from an interrupt to the main loop

---

## 🛠️ Tasks

Build each file with warnings on: `gcc -Wall -Wextra <file>.c -o <name>`. Read every warning.
The compiler is the cheapest code reviewer you'll ever have.

### 1. Multi-file Programs (`examples/1_multifile/`)
- Build it: `gcc -Wall main.c led.c -o blink`
- Follow the "break it on purpose" steps at the top of `main.c` and read each error
- Be able to say which errors come from the **compiler** and which from the **linker**, and why
- Add a `led_set(uint8_t on)` function to the module: declare it in `led.h`, define it in `led.c`, call it from `main.c`

### 2. Pointers and Callbacks (`examples/2_pointers_callbacks.c`)
- Predict every output, then run it
- Write a `void swap(int *a, int *b)` and test it
- Add a second callback type, `timer_cb_t`, that takes no arguments, and register two different
  functions with it at different times

### 3. Strings and Buffers (`examples/3_strings_buffers.c`)
- Predict every output, then run it
- Why does the second line come out cut short? Change `LINE_MAX` and check your reasoning
- Make `line_push` reject (drop) a whole line that was too long, instead of keeping the start of it

### 4. Integer Gotchas (`examples/4_integer_gotchas.c`)
- Predict all 7 results **on paper first**. Score yourself
- For each one you got wrong, write one sentence in a comment explaining why
- Write `uint16_t adc_to_mv(uint16_t raw)` for a 12-bit ADC and a 3.3 V reference, with no floats

### 5. Memory Layout (`examples/5_memory_layout.c`)
- Predict the three `sizeof`s, then run it
- Draw the `Padded` struct as boxes, one per byte, and mark which ones are padding
- Write `uint32_t be32_to_u32(const uint8_t *b)` that builds a 32-bit value from 4 big-endian bytes

### 6. Ring Buffer (`examples/6_ring_buffer.c`)
- Fill in the three TODO functions until every test passes
- **No AI and no looking it up.** This is the check that the module stuck
- Then explain: why does only the ISR write `head`, and only the main loop write `tail`?

---

## 🔍 Concepts

- **Declaration vs definition:** a declaration says something exists (`extern int x;`, a function prototype). A definition creates it. Headers hold declarations; `.c` files hold definitions
- **Compiler errors vs linker errors:** "undeclared" means the compiler couldn't see a declaration. "undefined reference" means the linker couldn't find the definition
- **Arrays decay:** pass an array to a function and it receives a pointer. `sizeof` inside the function gives the pointer size, so always pass the length too
- **Undefined behaviour:** signed overflow, reading past an array, using a dangling pointer. The program can do *anything*, including appearing to work. "It works on my board" proves nothing
- **Widen before you multiply:** `(uint32_t)raw * 3300`, not `raw * 3300`

---

## 🏁 Done when

You're finished with this module when you pass these, however long that takes:

- [ ] Predict every output in exercises 2 and 3 with at most one mistake (Level 1 test in [SKILLS_CHECKLIST.md](../SKILLS_CHECKLIST.md))
- [ ] Predict exercise 4 with at most one mistake
- [ ] Your own ring buffer passes every test in exercise 6 (with the above, the Level 2 test)
- [ ] Say whether an error came from the compiler or the linker, and why

---

## 💾 Git Instructions

```bash
git add .
git commit -m "Module 2: C in depth"
git push
```

---

## 🧪 Directory Structure

```plaintext
02_c_in_depth/
├── README.md
└── examples/
    ├── 1_multifile/
    │   ├── main.c
    │   ├── led.c
    │   └── led.h
    ├── 2_pointers_callbacks.c
    ├── 3_strings_buffers.c
    ├── 4_integer_gotchas.c
    ├── 5_memory_layout.c
    └── 6_ring_buffer.c
```

---

## ✔️ Answers (predict first!)

<details>
<summary>Exercise 2</summary>

```
after try_to_change: 1        <- the function changed its own copy
after really_change: 99       <- it changed v through the pointer
p now points at value 20      <- point_at_b moved p itself, via &p
const: *p1=2 a=7              <- p1 was moved to b; a was changed through p2
callback: button on pin 4 pressed   <- only once: the first ISR call had no callback
```
</details>

<details>
<summary>Exercise 3</summary>

```
sizeof(name)=6 strlen(name)=5         <- sizeof counts the '\0', strlen doesn't
inside function: sizeof(buf) = 8      <- pointer size on a 64-bit PC (it's 4 on the STM32)
out="temp=12" (wanted 10 chars, buffer fits 7)   <- snprintf cut it off safely
line: "LED ON"
line: "this line is fa"               <- LINE_MAX 16 = 15 chars + '\0'
strcmp says equal: 1
```
</details>

<details>
<summary>Exercise 4</summary>

```
1. sum8=44 sum=300            <- 300 doesn't fit in 8 bits: 300 - 256 = 44
2. (-1 < 1u) is 0             <- -1 converted to unsigned is 4294967295
3. 0 - 1 as uint8_t = 255     <- unsigned wraps round
4. 3/4*100=0  3*100/4=75      <- 3/4 is 0 in integer maths
5. (uint8_t)0x1234 = 0x34     <- only the low byte survives
6. counted 255
7. mv=1650  wrong=2           <- the 16-bit product overflowed before the divide
```
</details>

<details>
<summary>Exercise 5</summary>

```
sizeof Padded=12 Reordered=8 Packed=6
offsetof(Padded, value)=4                 <- 3 padding bytes after flag
bytes in memory: 44 33 22 11 -> little-endian   <- lowest byte stored first
sensor reading = 500                      <- 0x01F4
```
</details>
