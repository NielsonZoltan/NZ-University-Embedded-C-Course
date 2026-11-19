---
tags: [reference, index, cmsis]
status: stub
gen: a1ad26d5c5a7
---
# CMSIS-Core Functions Index

ARM's standard functions for the Cortex-M core: interrupts (NVIC), SysTick, barriers, and CPU instructions exposed as C functions (intrinsics).

| Function | What it does |
|---|---|
| [[ITM_CheckChar]] | ITM Check Character |
| [[ITM_ReceiveChar]] | ITM Receive Character |
| [[ITM_SendChar]] | ITM Send Character |
| [[NVIC_DecodePriority]] | Decode Priority |
| [[NVIC_EncodePriority]] | Encode Priority |
| [[SCB_CleanDCache]] | Clean D-Cache |
| [[SCB_CleanDCache_by_Addr]] | D-Cache Clean by address |
| [[SCB_CleanInvalidateDCache]] | Clean & Invalidate D-Cache |
| [[SCB_CleanInvalidateDCache_by_Addr]] | D-Cache Clean and Invalidate by address |
| [[SCB_DisableDCache]] | Disable D-Cache |
| [[SCB_DisableICache]] | Disable I-Cache |
| [[SCB_EnableDCache]] | Enable D-Cache |
| [[SCB_EnableICache]] | Enable I-Cache |
| [[SCB_GetFPUType]] | get FPU type |
| [[SCB_InvalidateDCache]] | Invalidate D-Cache |
| [[SCB_InvalidateDCache_by_Addr]] | D-Cache Invalidate by address |
| [[SCB_InvalidateICache]] | Invalidate I-Cache |
| [[SCB_InvalidateICache_by_Addr]] | I-Cache Invalidate by address |
| [[SysTick_Config]] | System Tick Configuration |
| [[__CLREX]] | Remove the exclusive lock |
| [[__CLZ]] | Count leading zeros |
| [[__DMB]] | Data Memory Barrier |
| [[__DSB]] | Data Synchronization Barrier |
| [[__ISB]] | Instruction Synchronization Barrier |
| [[__LDA]] | Load-Acquire (32 bit) |
| [[__LDAB]] | Load-Acquire (8 bit) |
| [[__LDAEX]] | Load-Acquire Exclusive (32 bit) |
| [[__LDAEXB]] | Load-Acquire Exclusive (8 bit) |
| [[__LDAEXH]] | Load-Acquire Exclusive (16 bit) |
| [[__LDAH]] | Load-Acquire (16 bit) |
| [[__LDRBT]] | LDRT Unprivileged (8 bit) |
| [[__LDREXB]] | LDR Exclusive (8 bit) |
| [[__LDREXH]] | LDR Exclusive (16 bit) |
| [[__LDREXW]] | LDR Exclusive (32 bit) |
| [[__LDRHT]] | LDRT Unprivileged (16 bit) |
| [[__LDRT]] | LDRT Unprivileged (32 bit) |
| [[__NVIC_ClearPendingIRQ]] | Clear Pending Interrupt |
| [[__NVIC_DisableIRQ]] | Disable Interrupt |
| [[__NVIC_EnableIRQ]] | Enable Interrupt |
| [[__NVIC_GetActive]] | Get Active Interrupt |
| [[__NVIC_GetEnableIRQ]] | Get Interrupt Enable status |
| [[__NVIC_GetPendingIRQ]] | Get Pending Interrupt |
| [[__NVIC_GetPriority]] | Get Interrupt Priority |
| [[__NVIC_GetPriorityGrouping]] | Get Priority Grouping |
| [[__NVIC_GetVector]] | Get Interrupt Vector |
| [[__NVIC_SetPendingIRQ]] | Set Pending Interrupt |
| [[__NVIC_SetPriority]] | Set Interrupt Priority |
| [[__NVIC_SetPriorityGrouping]] | Set Priority Grouping |
| [[__NVIC_SetVector]] | Set Interrupt Vector |
| [[__NVIC_SystemReset]] | System Reset |
| [[__RBIT]] | Reverse bit order of value |
| [[__REV]] | Reverse byte order (32 bit) |
| [[__REV16]] | Reverse byte order (16 bit) |
| [[__REVSH]] | Reverse byte order (16 bit) |
| [[__ROR]] | Rotate Right in unsigned value (32 bit) |
| [[__RRX]] | Rotate Right with Extend (32 bit) |
| [[__SSAT]] | Signed Saturate |
| [[__STL]] | Store-Release (32 bit) |
| [[__STLB]] | Store-Release (8 bit) |
| [[__STLEX]] | Store-Release Exclusive (32 bit) |
| [[__STLEXB]] | Store-Release Exclusive (8 bit) |
| [[__STLEXH]] | Store-Release Exclusive (16 bit) |
| [[__STLH]] | Store-Release (16 bit) |
| [[__STRBT]] | STRT Unprivileged (8 bit) |
| [[__STREXB]] | STR Exclusive (8 bit) |
| [[__STREXH]] | STR Exclusive (16 bit) |
| [[__STREXW]] | STR Exclusive (32 bit) |
| [[__STRHT]] | STRT Unprivileged (16 bit) |
| [[__STRT]] | STRT Unprivileged (32 bit) |
| [[__TZ_get_BASEPRI_NS]] | Get Base Priority (non-secure) |
| [[__TZ_get_CONTROL_NS]] | Get Control Register (non-secure) |
| [[__TZ_get_FAULTMASK_NS]] | Get Fault Mask (non-secure) |
| [[__TZ_get_MSPLIM_NS]] | Get Main Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always. |
| [[__TZ_get_MSP_NS]] | Get Main Stack Pointer (non-secure) |
| [[__TZ_get_PRIMASK_NS]] | Get Priority Mask (non-secure) |
| [[__TZ_get_PSPLIM_NS]] | Get Process Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always. |
| [[__TZ_get_PSP_NS]] | Get Process Stack Pointer (non-secure) |
| [[__TZ_get_SP_NS]] | Get Stack Pointer (non-secure) |
| [[__TZ_set_BASEPRI_NS]] | Set Base Priority (non-secure) |
| [[__TZ_set_CONTROL_NS]] | Set Control Register (non-secure) |
| [[__TZ_set_FAULTMASK_NS]] | Set Fault Mask (non-secure) |
| [[__TZ_set_MSPLIM_NS]] | Set Main Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored. |
| [[__TZ_set_MSP_NS]] | Set Main Stack Pointer (non-secure) |
| [[__TZ_set_PRIMASK_NS]] | Set Priority Mask (non-secure) |
| [[__TZ_set_PSPLIM_NS]] | Set Process Stack Pointer (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored. |
| [[__TZ_set_PSP_NS]] | Set Process Stack Pointer (non-secure) |
| [[__TZ_set_SP_NS]] | Set Stack Pointer (non-secure) |
| [[__USAT]] | Unsigned Saturate |
| [[__cmsis_start]] | Initializes data and bss sections |
| [[__disable_fault_irq]] | Disable FIQ |
| [[__disable_irq]] | Disable IRQ Interrupts |
| [[__enable_fault_irq]] | Enable FIQ |
| [[__enable_irq]] | Enable IRQ Interrupts |
| [[__get_APSR]] | Get APSR Register |
| [[__get_BASEPRI]] | Get Base Priority |
| [[__get_CONTROL]] | Get Control Register |
| [[__get_FAULTMASK]] | Get Fault Mask |
| [[__get_FPSCR]] | Get FPSCR |
| [[__get_IPSR]] | Get IPSR Register |
| [[__get_MSP]] | Get Main Stack Pointer |
| [[__get_MSPLIM]] | Get Main Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always. |
| [[__get_PRIMASK]] | Get Priority Mask |
| [[__get_PSP]] | Get Process Stack Pointer |
| [[__get_PSPLIM]] | Get Process Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always in non-secure mode. |
| [[__get_xPSR]] | Get xPSR Register |
| [[__set_BASEPRI]] | Set Base Priority |
| [[__set_BASEPRI_MAX]] | Set Base Priority with condition |
| [[__set_CONTROL]] | Set Control Register |
| [[__set_FAULTMASK]] | Set Fault Mask |
| [[__set_FPSCR]] | Set FPSCR |
| [[__set_MSP]] | Set Main Stack Pointer |
| [[__set_MSPLIM]] | Set Main Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored. |
| [[__set_PRIMASK]] | Set Priority Mask |
| [[__set_PSP]] | Set Process Stack Pointer |
| [[__set_PSPLIM]] | Set Process Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored in non-secure mode. |

## Related
- [[CMSIS]]
- [[NVIC]]
- [[Intrinsic Function]]
- [[Memory Barrier]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments
