# Module 1: C Language Essentials for Embedded Systems

Welcome to Module 1 of the NZ Embedded C Course. This module focuses on building a strong foundation in C with an emphasis on embedded system use cases.

---

# Setting Up VS Code and C (Windows Only)

## Download and Install Prerequisites

1. **Download and install [Visual Studio Code](https://code.visualstudio.com/).**
   - During installation, check the box that says **"Add to PATH"**.
   - If you missed this, open VS Code, press `Ctrl+Shift+P`, type `shell command`, and select **"Shell Command: Install 'code' command in PATH"**.  
   - This lets you launch VS Code from any terminal with `code .`.

2. **Download and install [MSYS2](https://www.msys2.org/).**
   - After installation, open **MSYS2 UCRT64** from the Start menu (`C:\msys64\ucrt64.exe`).
   - The terminal prompt should say `UCRT64` in magenta, not `MSYS`.

---

## Install Extensions and Tools

1. Open VS Code.
2. Open the Extensions panel (`Ctrl+Shift+X`).
3. Install the following extensions:
   - **C/C++** (by Microsoft, for IntelliSense and debugging)
   - **CMake Tools**
   - (Optional) **Bookmarks** (by Alessandro Fragnani)

---

## Configure MSYS2 and Toolchain

1. In the **MSYS2 UCRT64** terminal, update MSYS2:
   ```sh
   pacman -Syuu
   ```
   - If the terminal closes during the update, restart and repeat the command until finished.
   - Regularly update your installation.

2. Install the toolchain (compiler and tools):
   ```sh
   pacman -S mingw-w64-ucrt-x86_64-toolchain
   ```

3. Install libraries/tools as needed. To search:
   ```sh
   pacman -Ss <package_name>
   ```
   Example:
   ```sh
   pacman -Ss gsl
   ```
   To install:
   ```sh
   pacman -S mingw-w64-ucrt-x86_64-gsl
   ```
   - Always use packages with the prefix `mingw-w64-ucrt-x86_64-` for compilers and libraries.

4. Verify the compiler:
   ```sh
   gcc --version
   ```

5. Add `C:\msys64\ucrt64\bin` to your Windows PATH.
   - Go to System Properties → Environment Variables → Edit the `Path` variable under your user or system variables, and add the path.

6. Restart VS Code.

---

## Project Setup

1. In the **MSYS2 UCRT64** terminal, create a workspace directory:
   ```sh
   mkdir c_course
   cd c_course
   ```
2. Then create a project directory:
   ```sh
   mkdir simple_counter
   cd simple_counter
   ```
3. Start VS Code in this directory:
   ```sh
   code .
   ```
4. Create a new `.c` file in VS Code.
- In VS Code, click the "New File" icon or use `Ctrl+N`, then save as `main.c`.
    - You will use the examples below in the [Exercises](#-exercises) section to copy/paste into your editor for compilation and learning.

---

## Debugging and Build Tasks
- Open the Command Palette with `Ctrl+Shift+P` or press `F5`.
- Type and select **C/C++: Select a C/C++ Compiler**.
- Choose the GCC compiler from the list (e.g., `gcc.exe` from MSYS2).
- This will create a `.vscode` folder with `tasks.json`.
- Add your source files and configure your build tasks as needed.
- To configure `tasks.json` for building C files, see the [VS Code C/C++ documentation](https://code.visualstudio.com/docs/cpp/config-mingw).

---

## Debugging

- Press `F5` and select **C++ (GDB/LLDB)**.
- Click to the left of the line number to set a breakpoint, then press `F5` to start debugging.

---

## 🛠️ Environment Setup (Windows 11)

### Shell Commands

These are commands you will use to navigate and edit files using the **MSYS2 UCRT64** shell.

**Navigation and File Management:**
- `ls` — List files and directories in the current directory
- `cd <directory>` — Change to another directory
- `pwd` — Print the current working directory
- `cp <source> <destination>` — Copy files or directories
- `mv <source> <destination>` — Move or rename files or directories

**Viewing and Editing Files:**
- `cat <file>` — Display the contents of a file
- `touch <file>` — Create an empty file or update its timestamp
- `mkdir <directory>` — Create a new directory
- `rm <file>` — Remove (delete) a file
- `rm -r <directory>` — Remove a directory and its contents
- `nano <file>` — Edit a file using the nano text editor

**Compiling:**
- `gcc <file>.c -o <file>.exe` — Compiles your .c file into a .exe file
- `./<file>.exe` — Runs the .exe file

### Compiling and Running Code

1. Open the **MSYS2 UCRT64** terminal.
2. Use the commands above to create a .c file, add the code below, compile, and run the code.

### Test Code

```c
#include <stdio.h>

int main()
{
        printf("Hello from MSYS2!\n");
        return 0;
}
```

---

## 💡 Exercises

Each exercise is also in `examples/`, numbered in order. Take them at your own pace: move on when you can explain every line, not when a day is up.

### 1. Simple Counter (`examples/1_simple_counter.c`)
```c
#include <stdio.h>

int main() {
    // Loop from 0 to 9
    for (int i = 0; i < 10; i++) {
        // Print the current value of the counter
        printf("Counter: %d\n", i);
    }
    return 0; // Indicate successful program termination
}
```

### 2. Variables and Memory (`examples/2_variables_and_memory.c`)
```c
#include <stdio.h>

// Function to update and print a static counter variable
void update_state() {
    static int counter = 0; // Static variable retains its value between calls
    counter++; // Increment the counter
    printf("Counter: %d\n", counter); // Print the current value
}

int main()
{
    update_state(); // Call the function (counter becomes 1)
    update_state(); // Call the function again (counter becomes 2)
    return 0; // Indicate successful program termination
}
```

### 3. Pointers and Arrays (`examples/3_pointers_and_arrays.c`)
```c
#include <stdio.h>

int main() {
    int nums[5] = {1, 2, 3, 4, 5}; // Declare and initialize an array of 5 integers
    int *ptr = nums; // Pointer to the first element of the array

    // Loop through the array using pointer arithmetic
    for (int i = 0; i < 5; i++) {
        // Access array elements using pointer notation
        printf("Value at index %d is %d\n", i, *(ptr + i));
    }

    return 0; // Indicate successful program termination
}

```

### 4. Bitwise Operations (`examples/4_bitwise_operations.c`)
```c
#include <stdio.h>
#include <stdint.h>
#define LED_PIN 3

// Sets the specified bit in the byte pointed to by ptr
void set_bit(uint8_t *reg, uint8_t bit) {
    *reg |= (1 << bit); // Use bitwise OR to set the bit
}

int main() {
    uint8_t reg = 0; // Initialize an 8-bit register to 0

    // Set the bit at position LED_PIN (which is 3) in 'reg'
    set_bit(&reg, LED_PIN);
    printf("After set_bit: 0x%02X\n", reg);

    return 0;
}
```

### 5. Structs and Enums (`examples/5_structs_and_enums.c`)
```c
#include <stdio.h>

// Define a struct to hold pin configuration data
typedef struct {
    int pin;   // Pin number
    int mode;  // Pin mode: 0 = input, 1 = output
} PinConfig;

// Function to configure a pin based on the PinConfig struct
void configure_pin(PinConfig cfg) {
    if (cfg.mode == 0)
        printf("Pin %d set to INPUT mode\n", cfg.pin);
    else if (cfg.mode == 1)
        printf("Pin %d set to OUTPUT mode\n", cfg.pin);
    else
        printf("Pin %d set to UNKNOWN mode (%d)\n", cfg.pin, cfg.mode);
}

int main() {
    // Create a PinConfig for an LED on pin 13 set as output
    PinConfig led = { .pin = 13, .mode = 1 };   // output
    // Create a PinConfig for a button on pin 2 set as input
    PinConfig button = { .pin = 2, .mode = 0 }; // input

    // Configure the LED pin
    configure_pin(led);
    // Configure the button pin
    configure_pin(button);

    return 0; // Indicate successful program termination
}
```

### 6. Software Blinky Simulation (`examples/6_blinky_sim.c`)
```c
#include <stdio.h>
#include <stdint.h>

#define LED_PIN 2 // Define which pin the LED is connected to

// Simple delay function to simulate time passing (not accurate timing)
void delay() {
    for (volatile int i = 0; i < 100000000; i++); // Busy-wait loop
}

int main() {
    uint8_t GPIO_ODR = 0; // Simulate an 8-bit Output Data Register for GPIO
    // Loop 10 times to toggle the LED so it's not an infinite loop
    for (volatile int i = 0; i < 10; i++) {
        GPIO_ODR ^= (1 << LED_PIN); // Toggle the LED pin using XOR
        // Print the current state of the LED (0 = off, 1 = on)
        printf("LED: %d\n", (GPIO_ODR >> LED_PIN) & 1);
        delay(); // Wait before toggling again
    }
}
```

## 🏁 Done when

You're finished with this module when you can do these without AI (looking up exact names and values is fine), not when you've spent a set amount of time on it.

- [ ] Write, compile and run a C program from an empty folder
- [ ] Explain what `static` does to the counter in exercise 2
- [ ] Explain how `ptr[i]` and `*(ptr + i)` relate
- [ ] Set, clear, toggle and test a bit from memory (`|=`, `&= ~`, `^=`, `&`)
- [ ] Use `struct`, `enum` and `typedef` in your own code
- [ ] Convert any hex digit to binary and back instantly (flashcards: Number Systems)

---

## 💾 Git Instructions
```bash
git add .
git commit -m "<commit_message>"
git remote add origin git@github.com:YOUR_USERNAME/NZ-University-Embedded-C-Course.git
git push -u origin main
```

## Directory Structure

```plaintext
01_c_fundamentals/
├── README.md         <-- This file
└── examples/
    ├── 1_simple_counter.c
    ├── 2_variables_and_memory.c
    ├── 3_pointers_and_arrays.c
    ├── 4_bitwise_operations.c
    ├── 5_structs_and_enums.c
    └── 6_blinky_sim.c

students/
└── <your_name>/      <-- Your work goes in here
