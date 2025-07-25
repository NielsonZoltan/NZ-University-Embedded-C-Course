# Week 1: C Language Essentials for Embedded Systems

Welcome to Week 1 of the NZ Embedded C Course. This week focuses on building a strong foundation in C with an emphasis on embedded system use cases.

---

## 🛠️ Environment Setup (Windows 11)

### MSYS2 + GCC
1. Download and install MSYS2: https://www.msys2.org
2. Open MSYS2 terminal and run:
   ```sh
   pacman -Syu
   ```
   It will update and restart
3. Open MSYS2 again and run:
   ```sh
   pacman -Syu
   pacman -S mingw-w64-x86_64-gcc
   ```
   It will update a second time
<!-- 
### Option 2: VS Code + C Extension
- Install [VS Code](https://code.visualstudio.com/)
- Add the **C/C++ Extension** from Microsoft
- Create a folder and use `main.c` as entry point

--- -->

<!-- ## ✅ Topics Covered

- Basic C syntax (`main`, `printf`)
- Data types, variables, scope
- Pointers and arrays
- Bitwise operations
- Structs, enums, and typedef
- Simulated I/O and delays -->

### Shell Commands

These are commands you will use to navigate and edit files using the MSYS2 shell. 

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

1. Open MSYS2 MINGW64 terminal
2. Use the commands above to create a .c file, add the code below, compile, and run the code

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

## 💡 Daily Progress

### Day 1: Simple Counter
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

### Day 2: Variables and Memory
```c
#include <stdio.h>

// Declare a global volatile variable to simulate a hardware state
volatile int button_state = 0;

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

### Day 3: Pointers and Arrays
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

### Day 4: Bitwise Operations
Take a look at the code below and the code in the `bitwise_helpers.c` file.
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

### Day 5: Structs and Enums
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

### Day 6: Software Blinky Simulation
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
<!-- 
---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week1
git init
git add .
git commit -m "Initial commit for week 1"
git remote add origin git@github.com:YOUR_USERNAME/NZ-University-Embedded-C-Course.git
git push -u origin main
``` -->

---
<!-- 
## 🧪 Directory Structure

```plaintext
week1_basics/
├── README.md         <-- This file
└── examples/
    ├── hello_world.c
    ├── pointers_array.c
    ├── gpio_simulation.c
    └── bitwise_helpers.c
``` -->
