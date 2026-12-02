---
tags: [reference, index, gdb-command]
status: stub
gen: e3b8d27ea751
---
# GDB Commands - Data

gdb commands in the **Data** class.

| Command | What it does |
|---|---|
| [[gdb agent-printf|agent-printf]] | Target agent only formatted printing, like the C "printf" function. |
| [[gdb append binary memory|append binary memory]] | Append contents of memory to a raw binary file. |
| [[gdb append binary value|append binary value]] | Append the value of an expression to a raw binary file. |
| [[gdb append binary|append binary]] | Append target code/data to a raw binary file. |
| [[gdb append memory|append memory]] | Append contents of memory to a raw binary file. |
| [[gdb append value|append value]] | Append the value of an expression to a raw binary file. |
| [[gdb append|append]] | Append target code/data to a local file. |
| [[gdb call|call]] | Call a function in the program. |
| [[gdb disassemble|disassemble]] | Disassemble a specified section of memory. |
| [[gdb display|display]] | Print value of expression EXP each time the program stops. |
| [[gdb dump binary memory|dump binary memory]] | Write contents of memory to a raw binary file. |
| [[gdb dump binary value|dump binary value]] | Write the value of an expression to a raw binary file. |
| [[gdb dump binary|dump binary]] | Write target code/data to a raw binary file. |
| [[gdb dump ihex memory|dump ihex memory]] | Write contents of memory to an ihex file. |
| [[gdb dump ihex value|dump ihex value]] | Write the value of an expression to an ihex file. |
| [[gdb dump ihex|dump ihex]] | Write target code/data to an intel hex file. |
| [[gdb dump memory|dump memory]] | Write contents of memory to a raw binary file. |
| [[gdb dump srec memory|dump srec memory]] | Write contents of memory to an srec file. |
| [[gdb dump srec value|dump srec value]] | Write the value of an expression to an srec file. |
| [[gdb dump srec|dump srec]] | Write target code/data to an srec file. |
| [[gdb dump tekhex memory|dump tekhex memory]] | Write contents of memory to a tekhex file. |
| [[gdb dump tekhex value|dump tekhex value]] | Write the value of an expression to a tekhex file. |
| [[gdb dump tekhex|dump tekhex]] | Write target code/data to a tekhex file. |
| [[gdb dump value|dump value]] | Write the value of an expression to a raw binary file. |
| [[gdb dump verilog memory|dump verilog memory]] | Write contents of memory to a verilog hex file. |
| [[gdb dump verilog value|dump verilog value]] | Write the value of an expression to a verilog hex file. |
| [[gdb dump verilog|dump verilog]] | Write target code/data to a verilog hex file. |
| [[gdb dump|dump]] | Dump target code/data to a local file. |
| [[gdb find|find]] | Search memory for a sequence of bytes. |
| [[gdb init-if-undefined|init-if-undefined]] | Initialize a convenience variable if necessary. |
| [[gdb memory-tag check|memory-tag check]] | Validate a pointer's logical tag against the allocation tag. |
| [[gdb memory-tag print-allocation-tag|memory-tag print-allocation-tag]] | Print the allocation tag for ADDRESS. |
| [[gdb memory-tag print-logical-tag|memory-tag print-logical-tag]] | Print the logical tag from POINTER. |
| [[gdb memory-tag set-allocation-tag|memory-tag set-allocation-tag]] | Set the allocation tag(s) for a memory range. |
| [[gdb memory-tag with-logical-tag|memory-tag with-logical-tag]] | Print a POINTER with a specific logical TAG. |
| [[gdb memory-tag|memory-tag]] | Generic command for printing and manipulating memory tag properties. |
| [[gdb mem|mem]] | Define attributes for memory region or reset memory region handling to target-based. |
| [[gdb output|output]] | Like "print" but don't put in value history and don't print newline. |
| [[gdb printf|printf]] | Formatted printing, like the C "printf" function. |
| [[gdb print|print]] | Print value of expression EXP. |
| [[gdb ptype|ptype]] | Print definition of type TYPE. |
| [[gdb restore|restore]] | Restore the contents of FILE to target memory. |
| [[gdb set agent|set agent]] | Set debugger's willingness to use agent as a helper. |
| [[gdb set always-read-ctf|set always-read-ctf]] | Set whether CTF is always read. |
| [[gdb set annotate|set annotate]] | Set annotation_level. |
| [[gdb set architecture|set architecture]] | Set architecture of target. |
| [[gdb set args|set args]] | Set argument list to give program being debugged when it is started. |
| [[gdb set arm abi|set arm abi]] | Set the ABI. |
| [[gdb set arm apcs32|set arm apcs32]] | Set usage of ARM 32-bit mode. |
| [[gdb set arm disassembler|set arm disassembler]] | Set the disassembly style. |
| [[gdb set arm fallback-mode|set arm fallback-mode]] | Set the mode assumed when symbols are unavailable. |
| [[gdb set arm force-mode|set arm force-mode]] | Set the mode assumed even when symbols are available. |
| [[gdb set arm fpu|set arm fpu]] | Set the floating point type. |
| [[gdb set arm unwind-secure-frames|set arm unwind-secure-frames]] | Set usage of non-secure to secure exception stack unwinding. |
| [[gdb set arm|set arm]] | Various ARM-specific commands. |
| [[gdb set auto-connect-native-target|set auto-connect-native-target]] | Set whether GDB may automatically connect to the native target. |
| [[gdb set auto-load gdb-scripts|set auto-load gdb-scripts]] | Enable or disable auto-loading of canned sequences of commands scripts. |
| [[gdb set auto-load local-gdbinit|set auto-load local-gdbinit]] | Enable or disable auto-loading of .gdbinit script in current directory. |
| [[gdb set auto-load safe-path|set auto-load safe-path]] | Set the list of files and directories that are safe for auto-loading. |
| [[gdb set auto-load scripts-directory|set auto-load scripts-directory]] | Set the list of directories from which to load auto-loaded scripts. |
| [[gdb set auto-load|set auto-load]] | Auto-loading specific settings. |
| [[gdb set auto-solib-add|set auto-solib-add]] | Set autoloading of shared library symbols. |
| [[gdb set backtrace limit|set backtrace limit]] | Set an upper bound on the number of backtrace levels. |
| [[gdb set backtrace past-entry|set backtrace past-entry]] | Set whether backtraces should continue past the entry point of a program. |
| [[gdb set backtrace past-main|set backtrace past-main]] | Set whether backtraces should continue past "main". |
| [[gdb set backtrace|set backtrace]] | Set backtrace specific variables. |
| [[gdb set basenames-may-differ|set basenames-may-differ]] | Set whether a source file may have multiple base names. |
| [[gdb set breakpoint always-inserted|set breakpoint always-inserted]] | Set mode for inserting breakpoints. |
| [[gdb set breakpoint auto-hw|set breakpoint auto-hw]] | Set automatic usage of hardware breakpoints. |
| [[gdb set breakpoint condition-evaluation|set breakpoint condition-evaluation]] | Set mode of breakpoint condition evaluation. |
| [[gdb set breakpoint pending|set breakpoint pending]] | Set debugger's behavior regarding pending breakpoints. |
| [[gdb set breakpoint|set breakpoint]] | Breakpoint specific settings. |
| [[gdb set can-use-hw-watchpoints|set can-use-hw-watchpoints]] | Set debugger's willingness to use watchpoint hardware. |
| [[gdb set case-sensitive|set case-sensitive]] | Set case sensitivity in name search (on/off/auto). |
| [[gdb set charset|set charset]] | Set the host and target character sets. |
| [[gdb set check range|set check range]] | Set range checking (on/warn/off/auto). |
| [[gdb set check type|set check type]] | Set strict type checking. |
| [[gdb set check|set check]] | Set the status of the type/range checker. |
| [[gdb set circular-trace-buffer|set circular-trace-buffer]] | Set target's use of circular trace buffer. |
| [[gdb set code-cache|set code-cache]] | Set cache use for code segment access. |
| [[gdb set coerce-float-to-double|set coerce-float-to-double]] | Set coercion of floats to doubles when calling functions. |
| [[gdb set compile-args|set compile-args]] | Set compile command GCC command-line arguments. |
| [[gdb set compile-gcc|set compile-gcc]] | Set compile command GCC driver filename. |
| [[gdb set complaints|set complaints]] | Set max number of complaints about incorrect symbols. |
| [[gdb set confirm|set confirm]] | Set whether to confirm potentially dangerous operations. |
| [[gdb set cp-abi|set cp-abi]] | Set the ABI used for inspecting C++ objects. |
| [[gdb set cwd|set cwd]] | Set the current working directory to be used when the inferior is started. |
| [[gdb set data-directory|set data-directory]] | Set GDB's data directory. |
| [[gdb set dcache line-size|set dcache line-size]] | Set dcache line size in bytes (must be power of 2). |
| [[gdb set dcache size|set dcache size]] | Set number of dcache lines. |
| [[gdb set dcache|set dcache]] | Use this command to set number of lines in dcache and line-size. |
| [[gdb set default-collect|set default-collect]] | Set the list of expressions to collect by default. |
| [[gdb set demangle-style|set demangle-style]] | Set the current C++ demangling style. |
| [[gdb set detach-on-fork|set detach-on-fork]] | Set whether gdb will detach the child of a fork. |
| [[gdb set directories|set directories]] | Set the search path for finding source files. |
| [[gdb set disable-randomization|set disable-randomization]] | Set disabling of debuggee's virtual address space randomization. |
| [[gdb set disassemble-next-line|set disassemble-next-line]] | Set whether to disassemble next source line or insn when execution stops. |
| [[gdb set disassembler-options|set disassembler-options]] | Set the disassembler options. |
| [[gdb set disconnected-dprintf|set disconnected-dprintf]] | Set whether dprintf continues after GDB disconnects. |
| [[gdb set disconnected-tracing|set disconnected-tracing]] | Set whether tracing continues after GDB disconnects. |
| [[gdb set displaced-stepping|set displaced-stepping]] | Set debugger's willingness to use displaced stepping. |
| [[gdb set dprintf-channel|set dprintf-channel]] | Set the channel to use for dynamic printf. |
| [[gdb set dprintf-function|set dprintf-function]] | Set the function to use for dynamic printf. |
| [[gdb set dprintf-style|set dprintf-style]] | Set the style of usage for dynamic printf. |
| [[gdb set editing|set editing]] | Set editing of command lines as they are typed. |
| [[gdb set endian|set endian]] | Set endianness of target. |
| [[gdb set environment|set environment]] | Set environment variable value to give the program. |
| [[gdb set exec-direction|set exec-direction]] | Set direction of execution. |
| [[gdb set exec-done-display|set exec-done-display]] | Set notification of completion for asynchronous execution commands. |
| [[gdb set exec-file-mismatch|set exec-file-mismatch]] | Set exec-file-mismatch handling (ask\|warn\|off). |
| [[gdb set extension-language|set extension-language]] | Set mapping between filename extension and source language. |
| [[gdb set filename-display|set filename-display]] | Set how to display filenames. |
| [[gdb set follow-exec-mode|set follow-exec-mode]] | Set debugger response to a program call of exec. |
| [[gdb set follow-fork-mode|set follow-fork-mode]] | Set debugger response to a program call of fork or vfork. |
| [[gdb set gnutarget|set gnutarget]] | Set the current BFD target. |
| [[gdb set height|set height]] | Set number of lines in a page for GDB output pagination. |
| [[gdb set history expansion|set history expansion]] | Set history expansion on command input. |
| [[gdb set history filename|set history filename]] | Set the filename in which to record the command history. |
| [[gdb set history remove-duplicates|set history remove-duplicates]] | Set how far back in history to look for and remove duplicate entries. |
| [[gdb set history save|set history save]] | Set saving of the history record on exit. |
| [[gdb set history size|set history size]] | Set the size of the command history. |
| [[gdb set history|set history]] | Generic command for setting command history parameters. |
| [[gdb set host-charset|set host-charset]] | Set the host character set. |
| [[gdb set index-cache directory|set index-cache directory]] | Set the directory of the index cache. |
| [[gdb set index-cache enabled|set index-cache enabled]] | Enable the index cache. |
| [[gdb set index-cache|set index-cache]] | Set index-cache options. |
| [[gdb set inferior-tty|set inferior-tty]] | Set terminal for future runs of program being debugged. |
| [[gdb set input-radix|set input-radix]] | Set default input radix for entering numbers. |
| [[gdb set interactive-mode|set interactive-mode]] | Set whether GDB's standard input is a terminal. |
| [[gdb set language|set language]] | Set the current source language. |
| [[gdb set listsize|set listsize]] | Set number of source lines gdb will list by default. |
| [[gdb set logging debugredirect|set logging debugredirect]] | Set the logging debug output mode. |
| [[gdb set logging enabled|set logging enabled]] | Enable logging. |
| [[gdb set logging file|set logging file]] | Set the current logfile. |
| [[gdb set logging overwrite|set logging overwrite]] | Set whether logging overwrites or appends to the log file. |
| [[gdb set logging redirect|set logging redirect]] | Set the logging output mode. |
| [[gdb set logging|set logging]] | Set logging options. |
| [[gdb set max-completions|set max-completions]] | Set maximum number of completion candidates. |
| [[gdb set max-user-call-depth|set max-user-call-depth]] | Set the max call depth for non-python/scheme user-defined commands. |
| [[gdb set max-value-size|set max-value-size]] | Set maximum sized value gdb will load from the inferior. |
| [[gdb set may-call-functions|set may-call-functions]] | Set permission to call functions in the program. |
| [[gdb set may-insert-breakpoints|set may-insert-breakpoints]] | Set permission to insert breakpoints in the target. |
| [[gdb set may-insert-fast-tracepoints|set may-insert-fast-tracepoints]] | Set permission to insert fast tracepoints in the target. |
| [[gdb set may-insert-tracepoints|set may-insert-tracepoints]] | Set permission to insert tracepoints in the target. |
| [[gdb set may-interrupt|set may-interrupt]] | Set permission to interrupt or signal the target. |
| [[gdb set may-write-memory|set may-write-memory]] | Set permission to write into target memory. |
| [[gdb set may-write-registers|set may-write-registers]] | Set permission to write into registers. |
| [[gdb set mem inaccessible-by-default|set mem inaccessible-by-default]] | Set handling of unknown memory regions. |
| [[gdb set mem|set mem]] | Memory regions settings. |
| [[gdb set mi-async|set mi-async]] | Set whether MI asynchronous mode is enabled. |
| [[gdb set multiple-symbols|set multiple-symbols]] | Set how the debugger handles ambiguities in expressions. |
| [[gdb set non-stop|set non-stop]] | Set whether gdb controls the inferior in non-stop mode. |
| [[gdb set observer|set observer]] | Set whether gdb controls the inferior in observer mode. |
| [[gdb set opaque-type-resolution|set opaque-type-resolution]] | Set resolution of opaque struct/class/union types (if set before loading symbols). |
| [[gdb set osabi|set osabi]] | Set OS ABI of target. |
| [[gdb set output-radix|set output-radix]] | Set default output radix for printing of values. |
| [[gdb set overload-resolution|set overload-resolution]] | Set overload resolution in evaluating C++ functions. |
| [[gdb set pagination|set pagination]] | Set state of GDB output pagination. |
| [[gdb set print address|set print address]] | Set printing of addresses. |
| [[gdb set print array-indexes|set print array-indexes]] | Set printing of array indexes. |
| [[gdb set print array|set print array]] | Set pretty formatting of arrays. |
| [[gdb set print asm-demangle|set print asm-demangle]] | Set demangling of C++/ObjC names in disassembly listings. |
| [[gdb set print characters|set print characters]] | Set limit on string chars to print. |
| [[gdb set print demangle|set print demangle]] | Set demangling of encoded C++/ObjC names when displaying symbols. |
| [[gdb set print elements|set print elements]] | Set limit on array elements to print. |
| [[gdb set print entry-values|set print entry-values]] | Set printing of function arguments at function entry. |
| [[gdb set print finish|set print finish]] | Set whether `finish' prints the return value. |
| [[gdb set print frame-arguments|set print frame-arguments]] | Set printing of non-scalar frame arguments. |
| [[gdb set print frame-info|set print frame-info]] | Set printing of frame information. |
| [[gdb set print inferior-events|set print inferior-events]] | Set printing of inferior events (such as inferior start and exit). |
| [[gdb set print max-depth|set print max-depth]] | Set maximum print depth for nested structures, unions and arrays. |
| [[gdb set print max-symbolic-offset|set print max-symbolic-offset]] | Set the largest offset that will be printed in <SYMBOL+1234> form. |
| [[gdb set print memory-tag-violations|set print memory-tag-violations]] | Set printing of memory tag violations for pointers. |
| [[gdb set print nibbles|set print nibbles]] | Set whether to print binary values in groups of four bits. |
| [[gdb set print null-stop|set print null-stop]] | Set printing of char arrays to stop at first null char. |
| [[gdb set print object|set print object]] | Set printing of C++ virtual function tables. |
| [[gdb set print pretty|set print pretty]] | Set pretty formatting of structures. |
| [[gdb set print raw-frame-arguments|set print raw-frame-arguments]] | Set whether to print frame arguments in raw form. |
| [[gdb set print raw-values|set print raw-values]] | Set whether to print values in raw form. |
| [[gdb set print repeats|set print repeats]] | Set threshold for repeated print elements. |
| [[gdb set print sevenbit-strings|set print sevenbit-strings]] | Set printing of 8-bit characters in strings as \nnn. |
| [[gdb set print static-members|set print static-members]] | Set printing of C++ static members. |
| [[gdb set print symbol-filename|set print symbol-filename]] | Set printing of source filename and line number with <SYMBOL>. |
| [[gdb set print symbol-loading|set print symbol-loading]] | Set printing of symbol loading messages. |
| [[gdb set print symbol|set print symbol]] | Set printing of symbol names when printing pointers. |
| [[gdb set print thread-events|set print thread-events]] | Set printing of thread events (such as thread start and exit). |
| [[gdb set print type hex|set print type hex]] | Set printing of struct members sizes and offsets using hex notation. |
| [[gdb set print type methods|set print type methods]] | Set printing of methods defined in classes. |
| [[gdb set print type nested-type-limit|set print type nested-type-limit]] | Set the number of recursive nested type definitions to print ("unlimited" or -1 to show all). |
| [[gdb set print type typedefs|set print type typedefs]] | Set printing of typedefs defined in classes. |
| [[gdb set print type|set print type]] | Generic command for showing type-printing settings. |
| [[gdb set print union|set print union]] | Set printing of unions interior to structures. |
| [[gdb set print vtbl|set print vtbl]] | Set printing of C++ virtual function tables. |
| [[gdb set print|set print]] | Generic command for setting how things print. |
| [[gdb set prompt|set prompt]] | Set gdb's prompt. |
| [[gdb set python dont-write-bytecode|set python dont-write-bytecode]] | Set whether the Python interpreter should avoid byte-compiling python modules. |
| [[gdb set python ignore-environment|set python ignore-environment]] | Set whether the Python interpreter should ignore environment variables. |
| [[gdb set python print-stack|set python print-stack]] | Set mode for Python stack dump on error. |
| [[gdb set python|set python]] | Prefix command for python preference settings. |
| [[gdb set radix|set radix]] | Set default input and output number radices. |
| [[gdb set range-stepping|set range-stepping]] | Enable or disable range stepping. |
| [[gdb set record btrace bts buffer-size|set record btrace bts buffer-size]] | Set the record/replay bts buffer size. |
| [[gdb set record btrace bts|set record btrace bts]] | Set record btrace bts options. |
| [[gdb set record btrace cpu auto|set record btrace cpu auto]] | Automatically determine the cpu to be used for trace decode. |
| [[gdb set record btrace cpu none|set record btrace cpu none]] | Do not enable errata workarounds for trace decode. |
| [[gdb set record btrace cpu|set record btrace cpu]] | Set the cpu to be used for trace decode. |
| [[gdb set record btrace pt buffer-size|set record btrace pt buffer-size]] | Set the record/replay pt buffer size. |
| [[gdb set record btrace pt|set record btrace pt]] | Set record btrace pt options. |
| [[gdb set record btrace replay-memory-access|set record btrace replay-memory-access]] | Set what memory accesses are allowed during replay. |
| [[gdb set record btrace|set record btrace]] | Set record options. |
| [[gdb set record full insn-number-max|set record full insn-number-max]] | Set record/replay buffer limit. |
| [[gdb set record full memory-query|set record full memory-query]] | Set whether query if PREC cannot record memory change of next instruction. |
| [[gdb set record full stop-at-limit|set record full stop-at-limit]] | Set whether record/replay stops when record/replay buffer becomes full. |
| [[gdb set record full|set record full]] | Set record options. |
| [[gdb set record function-call-history-size|set record function-call-history-size]] | Set number of function to print in "record function-call-history". |
| [[gdb set record instruction-history-size|set record instruction-history-size]] | Set number of instructions to print in "record instruction-history". |
| [[gdb set record|set record]] | Set record options. |
| [[gdb set remote TracepointSource-packet|set remote TracepointSource-packet]] | Set use of remote protocol `TracepointSource' (TracepointSource) packet. |
| [[gdb set remote Z-packet|set remote Z-packet]] | Set use of remote protocol `Z' packets. |
| [[gdb set remote access-watchpoint-packet|set remote access-watchpoint-packet]] | Set use of remote protocol `Z4' (access-watchpoint) packet. |
| [[gdb set remote agent-packet|set remote agent-packet]] | Set use of remote protocol `QAgent' (agent) packet. |
| [[gdb set remote allow-packet|set remote allow-packet]] | Set use of remote protocol `QAllow' (allow) packet. |
| [[gdb set remote attach-packet|set remote attach-packet]] | Set use of remote protocol `vAttach' (attach) packet. |
| [[gdb set remote binary-download-packet|set remote binary-download-packet]] | Set use of remote protocol `X' (binary-download) packet. |
| [[gdb set remote breakpoint-commands-packet|set remote breakpoint-commands-packet]] | Set use of remote protocol `BreakpointCommands' (breakpoint-commands) packet. |
| [[gdb set remote btrace-conf-bts-size-packet|set remote btrace-conf-bts-size-packet]] | Set use of remote protocol `Qbtrace-conf:bts:size' (btrace-conf-bts-size) packet. |
| [[gdb set remote btrace-conf-pt-size-packet|set remote btrace-conf-pt-size-packet]] | Set use of remote protocol `Qbtrace-conf:pt:size' (btrace-conf-pt-size) packet. |
| [[gdb set remote catch-syscalls-packet|set remote catch-syscalls-packet]] | Set use of remote protocol `QCatchSyscalls' (catch-syscalls) packet. |
| [[gdb set remote conditional-breakpoints-packet|set remote conditional-breakpoints-packet]] | Set use of remote protocol `ConditionalBreakpoints' (conditional-breakpoints) packet. |
| [[gdb set remote conditional-tracepoints-packet|set remote conditional-tracepoints-packet]] | Set use of remote protocol `ConditionalTracepoints' (conditional-tracepoints) packet. |
| [[gdb set remote ctrl-c-packet|set remote ctrl-c-packet]] | Set use of remote protocol `vCtrlC' (ctrl-c) packet. |
| [[gdb set remote disable-btrace-packet|set remote disable-btrace-packet]] | Set use of remote protocol `Qbtrace:off' (disable-btrace) packet. |
| [[gdb set remote disable-randomization-packet|set remote disable-randomization-packet]] | Set use of remote protocol `QDisableRandomization' (disable-randomization) packet. |
| [[gdb set remote enable-btrace-bts-packet|set remote enable-btrace-bts-packet]] | Set use of remote protocol `Qbtrace:bts' (enable-btrace-bts) packet. |
| [[gdb set remote enable-btrace-pt-packet|set remote enable-btrace-pt-packet]] | Set use of remote protocol `Qbtrace:pt' (enable-btrace-pt) packet. |
| [[gdb set remote environment-hex-encoded-packet|set remote environment-hex-encoded-packet]] | Set use of remote protocol `QEnvironmentHexEncoded' (environment-hex-encoded) packet. |
| [[gdb set remote environment-reset-packet|set remote environment-reset-packet]] | Set use of remote protocol `QEnvironmentReset' (environment-reset) packet. |
| [[gdb set remote environment-unset-packet|set remote environment-unset-packet]] | Set use of remote protocol `QEnvironmentUnset' (environment-unset) packet. |
| [[gdb set remote exec-event-feature-packet|set remote exec-event-feature-packet]] | Set use of remote protocol `exec-event-feature' (exec-event-feature) packet. |
| [[gdb set remote exec-file|set remote exec-file]] | Set the remote pathname for "run". |
| [[gdb set remote fast-tracepoints-packet|set remote fast-tracepoints-packet]] | Set use of remote protocol `FastTracepoints' (fast-tracepoints) packet. |
| [[gdb set remote fetch-register-packet|set remote fetch-register-packet]] | Set use of remote protocol `p' (fetch-register) packet. |
| [[gdb set remote fork-event-feature-packet|set remote fork-event-feature-packet]] | Set use of remote protocol `fork-event-feature' (fork-event-feature) packet. |
| [[gdb set remote get-thread-information-block-address-packet|set remote get-thread-information-block-address-packet]] | Set use of remote protocol `qGetTIBAddr' (get-thread-information-block-address) packet. |
| [[gdb set remote get-thread-local-storage-address-packet|set remote get-thread-local-storage-address-packet]] | Set use of remote protocol `qGetTLSAddr' (get-thread-local-storage-address) packet. |
| [[gdb set remote hardware-breakpoint-limit|set remote hardware-breakpoint-limit]] | Set the maximum number of target hardware breakpoints. |
| [[gdb set remote hardware-breakpoint-packet|set remote hardware-breakpoint-packet]] | Set use of remote protocol `Z1' (hardware-breakpoint) packet. |
| [[gdb set remote hardware-watchpoint-length-limit|set remote hardware-watchpoint-length-limit]] | Set the maximum length (in bytes) of a target hardware watchpoint. |
| [[gdb set remote hardware-watchpoint-limit|set remote hardware-watchpoint-limit]] | Set the maximum number of target hardware watchpoints. |
| [[gdb set remote hostio-close-packet|set remote hostio-close-packet]] | Set use of remote protocol `vFile:close' (hostio-close) packet. |
| [[gdb set remote hostio-fstat-packet|set remote hostio-fstat-packet]] | Set use of remote protocol `vFile:fstat' (hostio-fstat) packet. |
| [[gdb set remote hostio-open-packet|set remote hostio-open-packet]] | Set use of remote protocol `vFile:open' (hostio-open) packet. |
| [[gdb set remote hostio-pread-packet|set remote hostio-pread-packet]] | Set use of remote protocol `vFile:pread' (hostio-pread) packet. |
| [[gdb set remote hostio-pwrite-packet|set remote hostio-pwrite-packet]] | Set use of remote protocol `vFile:pwrite' (hostio-pwrite) packet. |
| [[gdb set remote hostio-readlink-packet|set remote hostio-readlink-packet]] | Set use of remote protocol `vFile:readlink' (hostio-readlink) packet. |
| [[gdb set remote hostio-setfs-packet|set remote hostio-setfs-packet]] | Set use of remote protocol `vFile:setfs' (hostio-setfs) packet. |
| [[gdb set remote hostio-unlink-packet|set remote hostio-unlink-packet]] | Set use of remote protocol `vFile:unlink' (hostio-unlink) packet. |
| [[gdb set remote hwbreak-feature-packet|set remote hwbreak-feature-packet]] | Set use of remote protocol `hwbreak-feature' (hwbreak-feature) packet. |
| [[gdb set remote install-in-trace-packet|set remote install-in-trace-packet]] | Set use of remote protocol `InstallInTrace' (install-in-trace) packet. |
| [[gdb set remote interrupt-on-connect|set remote interrupt-on-connect]] | Set whether interrupt-sequence is sent to remote target when gdb connects to. |
| [[gdb set remote interrupt-sequence|set remote interrupt-sequence]] | Set interrupt sequence to remote target. |
| [[gdb set remote kill-packet|set remote kill-packet]] | Set use of remote protocol `vKill' (kill) packet. |
| [[gdb set remote library-info-packet|set remote library-info-packet]] | Set use of remote protocol `qXfer:libraries:read' (library-info) packet. |
| [[gdb set remote library-info-svr4-packet|set remote library-info-svr4-packet]] | Set use of remote protocol `qXfer:libraries-svr4:read' (library-info-svr4) packet. |
| [[gdb set remote memory-map-packet|set remote memory-map-packet]] | Set use of remote protocol `qXfer:memory-map:read' (memory-map) packet. |
| [[gdb set remote memory-read-packet-size|set remote memory-read-packet-size]] | Set the maximum number of bytes per memory-read packet. |
| [[gdb set remote memory-tagging-feature-packet|set remote memory-tagging-feature-packet]] | Set use of remote protocol `memory-tagging-feature' (memory-tagging-feature) packet. |
| [[gdb set remote memory-write-packet-size|set remote memory-write-packet-size]] | Set the maximum number of bytes per memory-write packet. |
| [[gdb set remote multiprocess-feature-packet|set remote multiprocess-feature-packet]] | Set use of remote protocol `multiprocess-feature' (multiprocess-feature) packet. |
| [[gdb set remote no-resumed-stop-reply-packet|set remote no-resumed-stop-reply-packet]] | Set use of remote protocol `N stop reply' (no-resumed-stop-reply) packet. |
| [[gdb set remote noack-packet|set remote noack-packet]] | Set use of remote protocol `QStartNoAckMode' (noack) packet. |
| [[gdb set remote osdata-packet|set remote osdata-packet]] | Set use of remote protocol `qXfer:osdata:read' (osdata) packet. |
| [[gdb set remote pass-signals-packet|set remote pass-signals-packet]] | Set use of remote protocol `QPassSignals' (pass-signals) packet. |
| [[gdb set remote pid-to-exec-file-packet|set remote pid-to-exec-file-packet]] | Set use of remote protocol `qXfer:exec-file:read' (pid-to-exec-file) packet. |
| [[gdb set remote program-signals-packet|set remote program-signals-packet]] | Set use of remote protocol `QProgramSignals' (program-signals) packet. |
| [[gdb set remote query-attached-packet|set remote query-attached-packet]] | Set use of remote protocol `qAttached' (query-attached) packet. |
| [[gdb set remote read-aux-vector-packet|set remote read-aux-vector-packet]] | Set use of remote protocol `qXfer:auxv:read' (read-aux-vector) packet. |
| [[gdb set remote read-btrace-conf-packet|set remote read-btrace-conf-packet]] | Set use of remote protocol `qXfer:btrace-conf' (read-btrace-conf) packet. |
| [[gdb set remote read-btrace-packet|set remote read-btrace-packet]] | Set use of remote protocol `qXfer:btrace' (read-btrace) packet. |
| [[gdb set remote read-fdpic-loadmap-packet|set remote read-fdpic-loadmap-packet]] | Set use of remote protocol `qXfer:fdpic:read' (read-fdpic-loadmap) packet. |
| [[gdb set remote read-sdata-object-packet|set remote read-sdata-object-packet]] | Set use of remote protocol `qXfer:statictrace:read' (read-sdata-object) packet. |
| [[gdb set remote read-siginfo-object-packet|set remote read-siginfo-object-packet]] | Set use of remote protocol `qXfer:siginfo:read' (read-siginfo-object) packet. |
| [[gdb set remote read-watchpoint-packet|set remote read-watchpoint-packet]] | Set use of remote protocol `Z3' (read-watchpoint) packet. |
| [[gdb set remote reverse-continue-packet|set remote reverse-continue-packet]] | Set use of remote protocol `bc' (reverse-continue) packet. |
| [[gdb set remote reverse-step-packet|set remote reverse-step-packet]] | Set use of remote protocol `bs' (reverse-step) packet. |
| [[gdb set remote run-packet|set remote run-packet]] | Set use of remote protocol `vRun' (run) packet. |
| [[gdb set remote search-memory-packet|set remote search-memory-packet]] | Set use of remote protocol `qSearch:memory' (search-memory) packet. |
| [[gdb set remote set-register-packet|set remote set-register-packet]] | Set use of remote protocol `P' (set-register) packet. |
| [[gdb set remote set-working-dir-packet|set remote set-working-dir-packet]] | Set use of remote protocol `QSetWorkingDir' (set-working-dir) packet. |
| [[gdb set remote software-breakpoint-packet|set remote software-breakpoint-packet]] | Set use of remote protocol `Z0' (software-breakpoint) packet. |
| [[gdb set remote startup-with-shell-packet|set remote startup-with-shell-packet]] | Set use of remote protocol `QStartupWithShell' (startup-with-shell) packet. |
| [[gdb set remote static-tracepoints-packet|set remote static-tracepoints-packet]] | Set use of remote protocol `StaticTracepoints' (static-tracepoints) packet. |
| [[gdb set remote supported-packets-packet|set remote supported-packets-packet]] | Set use of remote protocol `qSupported' (supported-packets) packet. |
| [[gdb set remote swbreak-feature-packet|set remote swbreak-feature-packet]] | Set use of remote protocol `swbreak-feature' (swbreak-feature) packet. |
| [[gdb set remote symbol-lookup-packet|set remote symbol-lookup-packet]] | Set use of remote protocol `qSymbol' (symbol-lookup) packet. |
| [[gdb set remote system-call-allowed|set remote system-call-allowed]] | Set if the host system(3) call is allowed for the target. |
| [[gdb set remote target-features-packet|set remote target-features-packet]] | Set use of remote protocol `qXfer:features:read' (target-features) packet. |
| [[gdb set remote thread-events-packet|set remote thread-events-packet]] | Set use of remote protocol `QThreadEvents' (thread-events) packet. |
| [[gdb set remote threads-packet|set remote threads-packet]] | Set use of remote protocol `qXfer:threads:read' (threads) packet. |
| [[gdb set remote trace-buffer-size-packet|set remote trace-buffer-size-packet]] | Set use of remote protocol `QTBuffer:size' (trace-buffer-size) packet. |
| [[gdb set remote trace-status-packet|set remote trace-status-packet]] | Set use of remote protocol `qTStatus' (trace-status) packet. |
| [[gdb set remote traceframe-info-packet|set remote traceframe-info-packet]] | Set use of remote protocol `qXfer:traceframe-info:read' (traceframe-info) packet. |
| [[gdb set remote unwind-info-block-packet|set remote unwind-info-block-packet]] | Set use of remote protocol `qXfer:uib:read' (unwind-info-block) packet. |
| [[gdb set remote verbose-resume-packet|set remote verbose-resume-packet]] | Set use of remote protocol `vCont' (verbose-resume) packet. |
| [[gdb set remote verbose-resume-supported-packet|set remote verbose-resume-supported-packet]] | Set use of remote protocol `vContSupported' (verbose-resume-supported) packet. |
| [[gdb set remote vfork-event-feature-packet|set remote vfork-event-feature-packet]] | Set use of remote protocol `vfork-event-feature' (vfork-event-feature) packet. |
| [[gdb set remote write-siginfo-object-packet|set remote write-siginfo-object-packet]] | Set use of remote protocol `qXfer:siginfo:write' (write-siginfo-object) packet. |
| [[gdb set remote write-watchpoint-packet|set remote write-watchpoint-packet]] | Set use of remote protocol `Z2' (write-watchpoint) packet. |
| [[gdb set remoteaddresssize|set remoteaddresssize]] | Set the maximum size of the address (in bits) in a memory packet. |
| [[gdb set remotecache|set remotecache]] | Set cache use for remote targets. |
| [[gdb set remotelogbase|set remotelogbase]] | Set numerical base for remote session logging. |
| [[gdb set remotelogfile|set remotelogfile]] | Set filename for remote session recording. |
| [[gdb set remotetimeout|set remotetimeout]] | Set timeout limit to wait for target to respond. |
| [[gdb set remotewritesize|set remotewritesize]] | Set the maximum number of bytes per memory write packet (deprecated). |
| [[gdb set remote|set remote]] | Remote protocol specific variables. |
| [[gdb set schedule-multiple|set schedule-multiple]] | Set mode for resuming threads of all processes. |
| [[gdb set scheduler-locking|set scheduler-locking]] | Set mode for locking scheduler during execution. |
| [[gdb set script-extension|set script-extension]] | Set mode for script filename extension recognition. |
| [[gdb set serial baud|set serial baud]] | Set baud rate for remote serial I/O. |
| [[gdb set serial parity|set serial parity]] | Set parity for remote serial I/O. |
| [[gdb set serial|set serial]] | Set default serial/parallel port configuration. |
| [[gdb set solib-search-path|set solib-search-path]] | Set the search path for loading non-absolute shared library symbol files. |
| [[gdb set source open|set source open]] | Set whether GDB should open source files. |
| [[gdb set source|set source]] | Generic command for setting how sources are handled. |
| [[gdb set stack-cache|set stack-cache]] | Set cache use for stack access. |
| [[gdb set startup-quietly|set startup-quietly]] | Set whether GDB should start up quietly. |
| [[gdb set step-mode|set step-mode]] | Set mode of the step operation. |
| [[gdb set stop-on-solib-events|set stop-on-solib-events]] | Set stopping for shared library events. |
| [[gdb set style address background|set style address background]] | Set the background color for this property. |
| [[gdb set style address foreground|set style address foreground]] | Set the foreground color for this property. |
| [[gdb set style address intensity|set style address intensity]] | Set the display intensity for this property. |
| [[gdb set style address|set style address]] | Address display styling. |
| [[gdb set style disassembler comment background|set style disassembler comment background]] | Set the background color for this property. |
| [[gdb set style disassembler comment foreground|set style disassembler comment foreground]] | Set the foreground color for this property. |
| [[gdb set style disassembler comment intensity|set style disassembler comment intensity]] | Set the display intensity for this property. |
| [[gdb set style disassembler comment|set style disassembler comment]] | Disassembler comment display styling. |
| [[gdb set style disassembler enabled|set style disassembler enabled]] | Set whether disassembler output styling is enabled. |
| [[gdb set style disassembler immediate background|set style disassembler immediate background]] | Set the background color for this property. |
| [[gdb set style disassembler immediate foreground|set style disassembler immediate foreground]] | Set the foreground color for this property. |
| [[gdb set style disassembler immediate intensity|set style disassembler immediate intensity]] | Set the display intensity for this property. |
| [[gdb set style disassembler immediate|set style disassembler immediate]] | Disassembler immediate display styling. |
| [[gdb set style disassembler mnemonic background|set style disassembler mnemonic background]] | Set the background color for this property. |
| [[gdb set style disassembler mnemonic foreground|set style disassembler mnemonic foreground]] | Set the foreground color for this property. |
| [[gdb set style disassembler mnemonic intensity|set style disassembler mnemonic intensity]] | Set the display intensity for this property. |
| [[gdb set style disassembler mnemonic|set style disassembler mnemonic]] | Disassembler mnemonic display styling. |
| [[gdb set style disassembler register background|set style disassembler register background]] | Set the background color for this property. |
| [[gdb set style disassembler register foreground|set style disassembler register foreground]] | Set the foreground color for this property. |
| [[gdb set style disassembler register intensity|set style disassembler register intensity]] | Set the display intensity for this property. |
| [[gdb set style disassembler register|set style disassembler register]] | Disassembler register display styling. |
| [[gdb set style disassembler|set style disassembler]] | Style-specific settings for the disassembler. |
| [[gdb set style enabled|set style enabled]] | Set whether CLI styling is enabled. |
| [[gdb set style filename background|set style filename background]] | Set the background color for this property. |
| [[gdb set style filename foreground|set style filename foreground]] | Set the foreground color for this property. |
| [[gdb set style filename intensity|set style filename intensity]] | Set the display intensity for this property. |
| [[gdb set style filename|set style filename]] | Filename display styling. |
| [[gdb set style function background|set style function background]] | Set the background color for this property. |
| [[gdb set style function foreground|set style function foreground]] | Set the foreground color for this property. |
| [[gdb set style function intensity|set style function intensity]] | Set the display intensity for this property. |
| [[gdb set style function|set style function]] | Function name display styling. |
| [[gdb set style highlight background|set style highlight background]] | Set the background color for this property. |
| [[gdb set style highlight foreground|set style highlight foreground]] | Set the foreground color for this property. |
| [[gdb set style highlight intensity|set style highlight intensity]] | Set the display intensity for this property. |
| [[gdb set style highlight|set style highlight]] | Highlight display styling. |
| [[gdb set style metadata background|set style metadata background]] | Set the background color for this property. |
| [[gdb set style metadata foreground|set style metadata foreground]] | Set the foreground color for this property. |
| [[gdb set style metadata intensity|set style metadata intensity]] | Set the display intensity for this property. |
| [[gdb set style metadata|set style metadata]] | Metadata display styling. |
| [[gdb set style sources|set style sources]] | Set whether source code styling is enabled. |
| [[gdb set style title background|set style title background]] | Set the background color for this property. |
| [[gdb set style title foreground|set style title foreground]] | Set the foreground color for this property. |
| [[gdb set style title intensity|set style title intensity]] | Set the display intensity for this property. |
| [[gdb set style title|set style title]] | Title display styling. |
| [[gdb set style tui-active-border background|set style tui-active-border background]] | Set the background color for this property. |
| [[gdb set style tui-active-border foreground|set style tui-active-border foreground]] | Set the foreground color for this property. |
| [[gdb set style tui-active-border|set style tui-active-border]] | TUI active border display styling. |
| [[gdb set style tui-border background|set style tui-border background]] | Set the background color for this property. |
| [[gdb set style tui-border foreground|set style tui-border foreground]] | Set the foreground color for this property. |
| [[gdb set style tui-border|set style tui-border]] | TUI border display styling. |
| [[gdb set style variable background|set style variable background]] | Set the background color for this property. |
| [[gdb set style variable foreground|set style variable foreground]] | Set the foreground color for this property. |
| [[gdb set style variable intensity|set style variable intensity]] | Set the display intensity for this property. |
| [[gdb set style variable|set style variable]] | Variable name display styling. |
| [[gdb set style version background|set style version background]] | Set the background color for this property. |
| [[gdb set style version foreground|set style version foreground]] | Set the foreground color for this property. |
| [[gdb set style version intensity|set style version intensity]] | Set the display intensity for this property. |
| [[gdb set style version|set style version]] | Version string display styling. |
| [[gdb set style|set style]] | Style-specific settings. |
| [[gdb set substitute-path|set substitute-path]] | Add a substitution rule to rewrite the source directories. |
| [[gdb set suppress-cli-notifications|set suppress-cli-notifications]] | Set whether printing notifications on CLI is suppressed. |
| [[gdb set sysroot|set sysroot]] | Set an alternate system root. |
| [[gdb set target-charset|set target-charset]] | Set the target character set. |
| [[gdb set target-file-system-kind|set target-file-system-kind]] | Set assumed file system kind for target reported file names. |
| [[gdb set target-wide-charset|set target-wide-charset]] | Set the target wide character set. |
| [[gdb set tcp auto-retry|set tcp auto-retry]] | Set auto-retry on socket connect. |
| [[gdb set tcp connect-timeout|set tcp connect-timeout]] | Set timeout limit in seconds for socket connection. |
| [[gdb set tcp|set tcp]] | TCP protocol specific variables. |
| [[gdb set tdesc filename|set tdesc filename]] | Set the file to read for an XML target description. |
| [[gdb set tdesc|set tdesc]] | Set target description specific variables. |
| [[gdb set trace-buffer-size|set trace-buffer-size]] | Set requested size of trace buffer. |
| [[gdb set trace-commands|set trace-commands]] | Set tracing of GDB CLI commands. |
| [[gdb set trace-notes|set trace-notes]] | Set notes string to use for current and future trace runs. |
| [[gdb set trace-stop-notes|set trace-stop-notes]] | Set notes string to use for future tstop commands. |
| [[gdb set trace-user|set trace-user]] | Set the user name to use for current and future trace runs. |
| [[gdb set trust-readonly-sections|set trust-readonly-sections]] | Set mode for reading from readonly sections. |
| [[gdb set unwind-on-terminating-exception|set unwind-on-terminating-exception]] | Set unwinding of stack if std::terminate is called while in call dummy. |
| [[gdb set unwindonsignal|set unwindonsignal]] | Set unwinding of stack if a signal is received while in a call dummy. |
| [[gdb set use-deprecated-index-sections|set use-deprecated-index-sections]] | Set whether to use deprecated gdb_index sections. |
| [[gdb set variable|set variable]] | Evaluate expression EXP and assign result to variable VAR. |
| [[gdb set verbose|set verbose]] | Set verbosity. |
| [[gdb set watchdog|set watchdog]] | Set watchdog timer. |
| [[gdb set width|set width]] | Set number of characters where GDB should wrap lines of its output. |
| [[gdb set write|set write]] | Set writing into executable and core files. |
| [[gdb set|set]] | Evaluate expression EXP and assign result to variable VAR. |
| [[gdb undisplay|undisplay]] | Cancel some expressions to be displayed when program stops. |
| [[gdb whatis|whatis]] | Print data type of expression EXP. |
| [[gdb with|with]] | Temporarily set SETTING to VALUE, run COMMAND, and restore SETTING. |
| [[gdb x|x]] | Examine memory: x/FMT ADDRESS. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
