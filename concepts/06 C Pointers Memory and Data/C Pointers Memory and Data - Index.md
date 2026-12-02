---
tags: [index, c-memory]
status: index
gen: 5a1d46023555
---
# C Pointers Memory and Data - Index

Pointers, arrays, strings, structs and where variables live. This is the part of C that makes it a systems language.

## Pointers
- [[Pointer]]: A variable holding a memory address
- [[Null Pointer]]: A pointer to nothing
- [[Void Pointer]]: void *: a generic pointer to any type; must be cast before use
- [[Pointer Arithmetic]]: Adding n to a pointer moves it by n elements, i.e
- [[Pointer to Pointer]]: A pointer holding the address of another pointer, used to let a function change which object a pointer points at
- [[Function Pointer]]: A pointer to a function, used for callbacks and dispatch tables
- [[Dangling Pointer]]: A pointer to memory that no longer exists, e.g
- [[Wild Pointer]]: An uninitialised pointer holding a random address
- [[Pointer Aliasing]]: Two pointers referring to the same memory
- [[Const Pointer Placement]]: const uint8_t *p: can't change the data
- [[Pointer to Register]]: Casting a fixed address to a volatile pointer to read or write a hardware register
- [[Opaque Pointer]]: A pointer to a struct whose contents are hidden from users of a module

## Arrays and strings
- [[Array]]: A fixed number of elements of one type, stored contiguously
- [[Array Indexing]]: arr[i] is defined as *(arr + i)
- [[Array Decay]]: An array used in an expression becomes a pointer to its first element, so sizeof inside a function gives the pointer size
- [[Array Size Macro]]: sizeof(a) / sizeof(a[0]) counts the elements of a real array (not a pointer)
- [[Multidimensional Array]]: An array of arrays, e.g
- [[Variable-Length Array]]: An array whose size is set at run time (C99)
- [[Flexible Array Member]]: A struct's last member declared as an array with no size, for variable-length data
- [[Buffer]]: A block of memory holding data in transit, e.g
- [[Buffer Overflow]]: Writing past the end of a buffer, corrupting neighbouring memory
- [[Bounds Checking]]: Checking an index or length before using it
- [[C String]]: A char array ending in a '\0' byte
- [[String Length vs Size]]: strlen counts characters without the '\0'; sizeof an array includes it
- [[String Comparison Trap]]: == on strings compares addresses; use strcmp

## Structs and unions
- [[Struct]]: A group of named members of different types stored together
- [[Struct Padding]]: Bytes the compiler adds so members are aligned
- [[Alignment]]: Placing data at addresses that are multiples of its size
- [[Packed Struct]]: __attribute__((packed)) removes padding so a struct matches a byte-exact format
- [[Designated Initialiser]]: Setting members by name: { .pin = 3, .mode = 1 }
- [[Compound Literal]]: An unnamed object made inline: (Point){ 1, 2 }
- [[Union]]: Members sharing the same memory
- [[Type Punning]]: Reading memory as a different type than it was written as, via a union or memcpy
- [[Struct Bit-Field]]: A struct member with a bit width, e.g
- [[Anonymous Struct]]: A struct or union member with no name, whose fields are accessed directly (C11)
- [[Opaque Type]]: A struct declared in a header but defined only in its .c file, hiding its internals

## Storage
- [[Scope]]: Where in the code a name can be seen: block, file or function prototype
- [[Lifetime]]: How long an object exists: automatic, static, allocated or thread
- [[Automatic Storage]]: Local variables: created when the block is entered, gone when it ends; usually on the stack
- [[Static Storage]]: Objects that exist for the whole run: globals and static variables, in .data or .bss
- [[Global Variable]]: A variable defined outside every function, visible to the whole program
- [[static]]: On a local: keeps its value between calls
- [[extern]]: Declares a variable defined in another file without allocating storage
- [[const]]: Read-only through this name
- [[volatile]]: The value may change outside the program's control, so every access must really happen
- [[restrict]]: Promises a pointer is the only way to reach its data, so the compiler can optimise more
- [[register (keyword)]]: An obsolete hint to keep a variable in a CPU register
- [[Linkage]]: Whether a name refers to the same thing across files: external, internal or none
- [[Internal Linkage]]: A name visible only inside its own .c file (static at file scope)
- [[Declaration vs Definition]]: A declaration says something exists; a definition creates it
- [[Initialisation]]: Giving a variable its first value
- [[Uninitialised Variable]]: A local read before being set: it holds whatever was on the stack

## Memory regions
- [[Stack]]: Memory for local variables and return addresses, growing and shrinking with function calls
- [[Stack Frame]]: The block of stack one function call uses: return address, saved registers, locals
- [[Stack Overflow]]: Using more stack than reserved, overwriting other memory
- [[Heap]]: Memory handed out at run time by malloc and freed by free
- [[Dynamic Memory Allocation]]: Getting memory at run time from the heap
- [[Heap Fragmentation]]: Free heap memory split into pieces too small to use
- [[Memory Leak]]: Allocated memory that is never freed
- [[Memory Pool]]: Pre-allocated fixed-size blocks handed out instead of malloc: fast and fragmentation-free
- [[Static Allocation]]: Sizing all memory at compile time

## Related
- [[Firmware - Map]]
