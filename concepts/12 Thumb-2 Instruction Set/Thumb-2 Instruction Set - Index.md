---
tags: [index, thumb2]
status: index
gen: db1bee0ea022
---
# Thumb-2 Instruction Set - Index

The instructions a Cortex-M4 executes. You rarely write assembly, but reading disassembly is how you find out what the compiler really did.

## Data movement
- [[MOV (Thumb)]]: Copy a register or an immediate into a register
- [[MVN (Thumb)]]: Move the bitwise NOT of a value
- [[MOVW and MOVT (Thumb)]]: Load the low 16 bits (MOVW) and high 16 bits (MOVT) of a 32-bit constant
- [[MRS (Thumb)]]: Read a special register (PRIMASK, CONTROL, PSP) into a general register
- [[MSR (Thumb)]]: Write a general register into a special register

## Load and store
- [[LDR (Thumb)]]: Load a 32-bit word from memory into a register
- [[STR (Thumb)]]: Store a 32-bit word from a register to memory
- [[LDRB and STRB (Thumb)]]: Load or store a byte
- [[LDRH and STRH (Thumb)]]: Load or store a halfword (16 bits)
- [[LDRSB and LDRSH (Thumb)]]: Load a byte or halfword and sign-extend it
- [[LDRD and STRD (Thumb)]]: Load or store two words at once
- [[LDM and STM (Thumb)]]: Load or store several registers in one instruction
- [[PUSH and POP (Thumb)]]: Save registers onto the stack and restore them, e.g
- [[LDR Literal Pool (Thumb)]]: LDR Rn, =value loads a constant the assembler places in a nearby literal pool
- [[LDREX and STREX (Thumb)]]: Exclusive load and store, used to build lock-free atomic read-modify-write
- [[CLREX (Thumb)]]: Clear the exclusive monitor, cancelling a pending LDREX

## Arithmetic
- [[ADD (Thumb)]]: Add two values
- [[ADC (Thumb)]]: Add with carry, for multi-word additions
- [[SUB (Thumb)]]: Subtract
- [[SBC (Thumb)]]: Subtract with carry (borrow)
- [[RSB (Thumb)]]: Reverse subtract: operand minus register, often used to negate
- [[MUL (Thumb)]]: Multiply, keeping the low 32 bits
- [[MLA and MLS (Thumb)]]: Multiply-accumulate and multiply-subtract
- [[UMULL and SMULL (Thumb)]]: 32 × 32 multiply giving a 64-bit result (unsigned / signed)
- [[UMLAL and SMLAL (Thumb)]]: 64-bit multiply-accumulate
- [[SDIV and UDIV (Thumb)]]: Hardware signed and unsigned divide (2-12 cycles on Cortex-M4)
- [[CMP (Thumb)]]: Compare: subtract and set the flags, discarding the result
- [[CMN (Thumb)]]: Compare negative: add and set the flags
- [[TST (Thumb)]]: Test bits: AND and set the flags, discarding the result
- [[TEQ (Thumb)]]: Test equivalence: XOR and set the flags
- [[SSAT and USAT (Thumb)]]: Saturate a value to a signed or unsigned bit range
- [[QADD and QSUB (Thumb)]]: Saturating add and subtract

## Logic and shifts
- [[AND (Thumb)]]: Bitwise AND
- [[ORR (Thumb)]]: Bitwise OR
- [[EOR (Thumb)]]: Bitwise exclusive OR
- [[BIC (Thumb)]]: Bit clear: AND with the complement of a mask
- [[ORN (Thumb)]]: OR with the complement of a value
- [[LSL (Thumb)]]: Logical shift left
- [[LSR (Thumb)]]: Logical shift right
- [[ASR (Thumb)]]: Arithmetic shift right
- [[ROR (Thumb)]]: Rotate right
- [[RRX (Thumb)]]: Rotate right by one through the carry flag

## Bit fields and bytes
- [[BFI (Thumb)]]: Bit field insert: copy bits from one register into a field of another
- [[BFC (Thumb)]]: Bit field clear: zero a field
- [[UBFX and SBFX (Thumb)]]: Extract a bit field, zero- or sign-extended
- [[CLZ (Thumb)]]: Count leading zeros
- [[RBIT (Thumb)]]: Reverse the bit order of a word
- [[REV (Thumb)]]: Reverse the byte order of a word (endianness swap)
- [[REV16 and REVSH (Thumb)]]: Reverse bytes within each halfword / within a signed halfword
- [[UXTB and UXTH (Thumb)]]: Zero-extend a byte or halfword
- [[SXTB and SXTH (Thumb)]]: Sign-extend a byte or halfword

## Branches
- [[B (Thumb)]]: Branch (jump), optionally on a condition like BEQ or BNE
- [[Conditional Branch]]: A branch taken only if the flags match a condition: EQ, NE, GT, LT, HS, LO and so on
- [[BL (Thumb)]]: Branch with link: call a function, saving the return address in LR
- [[BX (Thumb)]]: Branch to an address in a register; BX LR returns from a function
- [[BLX (Thumb)]]: Call a function whose address is in a register (function pointer call)
- [[CBZ and CBNZ (Thumb)]]: Compare with zero and branch, in one instruction
- [[IT Block (Thumb)]]: If-then: makes up to four following instructions conditional
- [[TBB and TBH (Thumb)]]: Table branch: the compiler's jump table for switch statements

## System
- [[NOP (Thumb)]]: No operation: does nothing for a cycle
- [[WFI (Thumb)]]: Wait for interrupt: sleep until an interrupt arrives
- [[WFE (Thumb)]]: Wait for event: sleep until an event or interrupt
- [[SEV (Thumb)]]: Send event, waking cores waiting in WFE
- [[SVC (Thumb)]]: Supervisor call: triggers the SVCall exception
- [[BKPT (Thumb)]]: Breakpoint: halts the core if a debugger is attached, otherwise faults
- [[CPSID and CPSIE (Thumb)]]: Disable and enable interrupts by setting or clearing PRIMASK
- [[DMB (Thumb)]]: Data memory barrier: memory accesses before it complete before those after
- [[DSB (Thumb)]]: Data synchronisation barrier: wait until all memory accesses finish
- [[ISB (Thumb)]]: Instruction synchronisation barrier: flush the pipeline so changed settings take effect
- [[Memory Barrier]]: An instruction that enforces ordering of memory accesses or pipeline effects

## FPU instructions
- [[VADD and VSUB (Thumb)]]: Floating-point add and subtract
- [[VMUL and VDIV (Thumb)]]: Floating-point multiply and divide (VDIV takes 14 cycles)
- [[VFMA (Thumb)]]: Fused multiply-accumulate in floating point
- [[VSQRT (Thumb)]]: Floating-point square root
- [[VLDR and VSTR (Thumb)]]: Load and store a floating-point register
- [[VMOV (Thumb)]]: Move between floating-point and general registers
- [[VCVT (Thumb)]]: Convert between integer, fixed-point and float
- [[VPUSH and VPOP (Thumb)]]: Save and restore floating-point registers on the stack

## Related
- [[Firmware - Map]]
