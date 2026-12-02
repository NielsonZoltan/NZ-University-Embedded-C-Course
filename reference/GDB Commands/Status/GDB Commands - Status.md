---
tags: [reference, index, gdb-command]
status: stub
gen: dbde1fae2be9
---
# GDB Commands - Status

gdb commands in the **Status** class.

| Command | What it does |
|---|---|
| [[gdb info address|info address]] | Describe where symbol SYM is stored. |
| [[gdb info all-registers|info all-registers]] | List of all registers and their contents, for selected stack frame. |
| [[gdb info args|info args]] | All argument variables of current stack frame or those matching REGEXPs. |
| [[gdb info auto-load gdb-scripts|info auto-load gdb-scripts]] | Print the list of automatically loaded sequences of commands. |
| [[gdb info auto-load local-gdbinit|info auto-load local-gdbinit]] | Print whether current directory .gdbinit file has been loaded. |
| [[gdb info auto-load|info auto-load]] | Print current status of auto-loaded files. |
| [[gdb info auxv|info auxv]] | Display the inferior's auxiliary vector. |
| [[gdb info bookmarks|info bookmarks]] | Status of user-settable bookmarks. |
| [[gdb info breakpoints|info breakpoints]] | Status of specified breakpoints (all user-settable breakpoints if no argument). |
| [[gdb info connections|info connections]] | Target connections in use. |
| [[gdb info copying|info copying]] | Conditions for redistributing copies of GDB. |
| [[gdb info dcache|info dcache]] | Print information on the dcache performance. |
| [[gdb info display|info display]] | Expressions to display when program stops, with code numbers. |
| [[gdb info extensions|info extensions]] | All filename extensions associated with a source language. |
| [[gdb info files|info files]] | Names of targets and files being debugged. |
| [[gdb info float|info float]] | Print the status of the floating point unit. |
| [[gdb info frame address|info frame address]] | Print information about a stack frame selected by stack address. |
| [[gdb info frame function|info frame function]] | Print information about a stack frame selected by function name. |
| [[gdb info frame level|info frame level]] | Print information about a stack frame selected by level. |
| [[gdb info frame view|info frame view]] | Print information about a stack frame outside the current backtrace. |
| [[gdb info frame|info frame]] | All about the selected stack frame. |
| [[gdb info functions|info functions]] | All function names or those matching REGEXPs. |
| [[gdb info inferiors|info inferiors]] | Print a list of inferiors being managed. |
| [[gdb info line|info line]] | Core addresses of the code for a source line. |
| [[gdb info locals|info locals]] | All local variables of current stack frame or those matching REGEXPs. |
| [[gdb info macros|info macros]] | Show the definitions of all macros at LINESPEC, or the current source location. |
| [[gdb info macro|info macro]] | Show the definition of MACRO, and it's source location. |
| [[gdb info main|info main]] | Get main symbol to identify entry point into program. |
| [[gdb info mem|info mem]] | Memory region attributes. |
| [[gdb info module functions|info module functions]] | Display functions arranged by modules. |
| [[gdb info module variables|info module variables]] | Display variables arranged by modules. |
| [[gdb info modules|info modules]] | All module names, or those matching REGEXP. |
| [[gdb info module|info module]] | Print information about modules. |
| [[gdb info os|info os]] | Show OS data ARG. |
| [[gdb info probes all|info probes all]] | Show information about all type of probes. |
| [[gdb info probes dtrace|info probes dtrace]] | Show information about DTrace static probes. |
| [[gdb info probes stap|info probes stap]] | Show information about SystemTap static probes. |
| [[gdb info probes|info probes]] | Show available static probes. |
| [[gdb info proc all|info proc all]] | List all available info about the specified process. |
| [[gdb info proc cmdline|info proc cmdline]] | List command line arguments of the specified process. |
| [[gdb info proc cwd|info proc cwd]] | List current working directory of the specified process. |
| [[gdb info proc exe|info proc exe]] | List absolute filename for executable of the specified process. |
| [[gdb info proc files|info proc files]] | List files opened by the specified process. |
| [[gdb info proc mappings|info proc mappings]] | List memory regions mapped by the specified process. |
| [[gdb info proc status|info proc status]] | List process info from /proc/PID/status. |
| [[gdb info proc stat|info proc stat]] | List process info from /proc/PID/stat. |
| [[gdb info proc|info proc]] | Show additional information about a process. |
| [[gdb info program|info program]] | Execution status of the program. |
| [[gdb info record|info record]] | Info record options. |
| [[gdb info registers|info registers]] | List of integer registers and their contents, for selected stack frame. |
| [[gdb info scope|info scope]] | List the variables local to a scope. |
| [[gdb info sharedlibrary|info sharedlibrary]] | Status of loaded shared object libraries. |
| [[gdb info signals|info signals]] | What debugger does when program gets various signals. |
| [[gdb info skip|info skip]] | Display the status of skips. |
| [[gdb info sources|info sources]] | All source files in the program or those matching REGEXP. |
| [[gdb info source|info source]] | Information about the current source file. |
| [[gdb info stack|info stack]] | Backtrace of the stack, or innermost COUNT frames. |
| [[gdb info static-tracepoint-markers|info static-tracepoint-markers]] | List target static tracepoints markers. |
| [[gdb info symbol|info symbol]] | Describe what symbol is at location ADDR. |
| [[gdb info target|info target]] | Names of targets and files being debugged. |
| [[gdb info terminal|info terminal]] | Print inferior's saved terminal status. |
| [[gdb info threads|info threads]] | Display currently known threads. |
| [[gdb info tracepoints|info tracepoints]] | Status of specified tracepoints (all tracepoints if no argument). |
| [[gdb info tvariables|info tvariables]] | Status of trace state variables and their values. |
| [[gdb info types|info types]] | All type names, or those matching REGEXP. |
| [[gdb info variables|info variables]] | All global and static variable names or those matching REGEXPs. |
| [[gdb info vector|info vector]] | Print the status of the vector unit. |
| [[gdb info vtbl|info vtbl]] | Show the virtual function table for a C++ object. |
| [[gdb info warranty|info warranty]] | Various kinds of warranty you do not have. |
| [[gdb info watchpoints|info watchpoints]] | Status of specified watchpoints (all watchpoints if no argument). |
| [[gdb info|info]] | Generic command for showing things about the program being debugged. |
| [[gdb macro define|macro define]] | Define a new C/C++ preprocessor macro. |
| [[gdb macro expand-once|macro expand-once]] | Expand C/C++ preprocessor macro invocations appearing directly in EXPRESSION. |
| [[gdb macro expand|macro expand]] | Fully expand any C/C++ preprocessor macro invocations in EXPRESSION. |
| [[gdb macro list|macro list]] | List all the macros defined using the `macro define' command. |
| [[gdb macro undef|macro undef]] | Remove the definition of the C/C++ preprocessor macro with the given name. |
| [[gdb macro|macro]] | Prefix for commands dealing with C preprocessor macros. |
| [[gdb show agent|show agent]] | Show debugger's willingness to use agent as a helper. |
| [[gdb show always-read-ctf|show always-read-ctf]] | Show whether CTF is always read. |
| [[gdb show annotate|show annotate]] | Show annotation_level. |
| [[gdb show architecture|show architecture]] | Show architecture of target. |
| [[gdb show args|show args]] | Show argument list to give program being debugged when it is started. |
| [[gdb show arm abi|show arm abi]] | Show the ABI. |
| [[gdb show arm apcs32|show arm apcs32]] | Show usage of ARM 32-bit mode. |
| [[gdb show arm disassembler|show arm disassembler]] | Show the disassembly style. |
| [[gdb show arm fallback-mode|show arm fallback-mode]] | Show the mode assumed when symbols are unavailable. |
| [[gdb show arm force-mode|show arm force-mode]] | Show the mode assumed even when symbols are available. |
| [[gdb show arm fpu|show arm fpu]] | Show the floating point type. |
| [[gdb show arm unwind-secure-frames|show arm unwind-secure-frames]] | Show usage of non-secure to secure exception stack unwinding. |
| [[gdb show arm|show arm]] | Various ARM-specific commands. |
| [[gdb show auto-connect-native-target|show auto-connect-native-target]] | Show whether GDB may automatically connect to the native target. |
| [[gdb show auto-load gdb-scripts|show auto-load gdb-scripts]] | Show whether auto-loading of canned sequences of commands scripts is enabled. |
| [[gdb show auto-load local-gdbinit|show auto-load local-gdbinit]] | Show whether auto-loading .gdbinit script in current directory is enabled. |
| [[gdb show auto-load safe-path|show auto-load safe-path]] | Show the list of files and directories that are safe for auto-loading. |
| [[gdb show auto-load scripts-directory|show auto-load scripts-directory]] | Show the list of directories from which to load auto-loaded scripts. |
| [[gdb show auto-load|show auto-load]] | Show auto-loading specific settings. |
| [[gdb show auto-solib-add|show auto-solib-add]] | Show autoloading of shared library symbols. |
| [[gdb show backtrace limit|show backtrace limit]] | Show the upper bound on the number of backtrace levels. |
| [[gdb show backtrace past-entry|show backtrace past-entry]] | Show whether backtraces should continue past the entry point of a program. |
| [[gdb show backtrace past-main|show backtrace past-main]] | Show whether backtraces should continue past "main". |
| [[gdb show backtrace|show backtrace]] | Show backtrace specific variables. |
| [[gdb show basenames-may-differ|show basenames-may-differ]] | Show whether a source file may have multiple base names. |
| [[gdb show breakpoint always-inserted|show breakpoint always-inserted]] | Show mode for inserting breakpoints. |
| [[gdb show breakpoint auto-hw|show breakpoint auto-hw]] | Show automatic usage of hardware breakpoints. |
| [[gdb show breakpoint condition-evaluation|show breakpoint condition-evaluation]] | Show mode of breakpoint condition evaluation. |
| [[gdb show breakpoint pending|show breakpoint pending]] | Show debugger's behavior regarding pending breakpoints. |
| [[gdb show breakpoint|show breakpoint]] | Breakpoint specific settings. |
| [[gdb show can-use-hw-watchpoints|show can-use-hw-watchpoints]] | Show debugger's willingness to use watchpoint hardware. |
| [[gdb show case-sensitive|show case-sensitive]] | Show case sensitivity in name search (on/off/auto). |
| [[gdb show charset|show charset]] | Show the host and target character sets. |
| [[gdb show check range|show check range]] | Show range checking (on/warn/off/auto). |
| [[gdb show check type|show check type]] | Show strict type checking. |
| [[gdb show check|show check]] | Show the status of the type/range checker. |
| [[gdb show circular-trace-buffer|show circular-trace-buffer]] | Show target's use of circular trace buffer. |
| [[gdb show code-cache|show code-cache]] | Show cache use for code segment access. |
| [[gdb show coerce-float-to-double|show coerce-float-to-double]] | Show coercion of floats to doubles when calling functions. |
| [[gdb show commands|show commands]] | Show the history of commands you typed. |
| [[gdb show compile-args|show compile-args]] | Show compile command GCC command-line arguments. |
| [[gdb show compile-gcc|show compile-gcc]] | Show compile command GCC driver filename. |
| [[gdb show complaints|show complaints]] | Show max number of complaints about incorrect symbols. |
| [[gdb show configuration|show configuration]] | Show how GDB was configured at build time. |
| [[gdb show confirm|show confirm]] | Show whether to confirm potentially dangerous operations. |
| [[gdb show convenience|show convenience]] | Debugger convenience ("$foo") variables and functions. |
| [[gdb show copying|show copying]] | Conditions for redistributing copies of GDB. |
| [[gdb show cp-abi|show cp-abi]] | Show the ABI used for inspecting C++ objects. |
| [[gdb show cwd|show cwd]] | Show the current working directory that is used when the inferior is started. |
| [[gdb show data-directory|show data-directory]] | Show GDB's data directory. |
| [[gdb show dcache line-size|show dcache line-size]] | Show dcache line size. |
| [[gdb show dcache size|show dcache size]] | Show number of dcache lines. |
| [[gdb show dcache|show dcache]] | Show dcache settings. |
| [[gdb show default-collect|show default-collect]] | Show the list of expressions to collect by default. |
| [[gdb show demangle-style|show demangle-style]] | Show the current C++ demangling style. |
| [[gdb show detach-on-fork|show detach-on-fork]] | Show whether gdb will detach the child of a fork. |
| [[gdb show directories|show directories]] | Show the search path for finding source files. |
| [[gdb show disable-randomization|show disable-randomization]] | Show disabling of debuggee's virtual address space randomization. |
| [[gdb show disassemble-next-line|show disassemble-next-line]] | Show whether to disassemble next source line or insn when execution stops. |
| [[gdb show disassembler-options|show disassembler-options]] | Show the disassembler options. |
| [[gdb show disconnected-dprintf|show disconnected-dprintf]] | Show whether dprintf continues after GDB disconnects. |
| [[gdb show disconnected-tracing|show disconnected-tracing]] | Show whether tracing continues after GDB disconnects. |
| [[gdb show displaced-stepping|show displaced-stepping]] | Show debugger's willingness to use displaced stepping. |
| [[gdb show dprintf-channel|show dprintf-channel]] | Show the channel to use for dynamic printf. |
| [[gdb show dprintf-function|show dprintf-function]] | Show the function to use for dynamic printf. |
| [[gdb show dprintf-style|show dprintf-style]] | Show the style of usage for dynamic printf. |
| [[gdb show editing|show editing]] | Show editing of command lines as they are typed. |
| [[gdb show endian|show endian]] | Show endianness of target. |
| [[gdb show environment|show environment]] | The environment to give the program, or one variable's value. |
| [[gdb show exec-direction|show exec-direction]] | Show direction of execution (forward/reverse). |
| [[gdb show exec-done-display|show exec-done-display]] | Show notification of completion for asynchronous execution commands. |
| [[gdb show exec-file-mismatch|show exec-file-mismatch]] | Show exec-file-mismatch handling (ask\|warn\|off). |
| [[gdb show extension-language|show extension-language]] | Show mapping between filename extension and source language. |
| [[gdb show filename-display|show filename-display]] | Show how to display filenames. |
| [[gdb show follow-exec-mode|show follow-exec-mode]] | Show debugger response to a program call of exec. |
| [[gdb show follow-fork-mode|show follow-fork-mode]] | Show debugger response to a program call of fork or vfork. |
| [[gdb show gnutarget|show gnutarget]] | Show the current BFD target. |
| [[gdb show height|show height]] | Show number of lines in a page for GDB output pagination. |
| [[gdb show history expansion|show history expansion]] | Show history expansion on command input. |
| [[gdb show history filename|show history filename]] | Show the filename in which to record the command history. |
| [[gdb show history remove-duplicates|show history remove-duplicates]] | Show how far back in history to look for and remove duplicate entries. |
| [[gdb show history save|show history save]] | Show saving of the history record on exit. |
| [[gdb show history size|show history size]] | Show the size of the command history. |
| [[gdb show history|show history]] | Generic command for showing command history parameters. |
| [[gdb show host-charset|show host-charset]] | Show the host character set. |
| [[gdb show index-cache directory|show index-cache directory]] | Show the directory of the index cache. |
| [[gdb show index-cache enabled|show index-cache enabled]] | Show whether the index cache is enabled. |
| [[gdb show index-cache stats|show index-cache stats]] | Show some stats about the index cache. |
| [[gdb show index-cache|show index-cache]] | Show index-cache options. |
| [[gdb show inferior-tty|show inferior-tty]] | Show terminal for future runs of program being debugged. |
| [[gdb show input-radix|show input-radix]] | Show default input radix for entering numbers. |
| [[gdb show interactive-mode|show interactive-mode]] | Show whether GDB's standard input is a terminal. |
| [[gdb show language|show language]] | Show the current source language. |
| [[gdb show listsize|show listsize]] | Show number of source lines gdb will list by default. |
| [[gdb show logging debugredirect|show logging debugredirect]] | Show the logging debug output mode. |
| [[gdb show logging enabled|show logging enabled]] | Show whether logging is enabled. |
| [[gdb show logging file|show logging file]] | Show the current logfile. |
| [[gdb show logging overwrite|show logging overwrite]] | Show whether logging overwrites or appends to the log file. |
| [[gdb show logging redirect|show logging redirect]] | Show the logging output mode. |
| [[gdb show logging|show logging]] | Show logging options. |
| [[gdb show max-completions|show max-completions]] | Show maximum number of completion candidates. |
| [[gdb show max-user-call-depth|show max-user-call-depth]] | Show the max call depth for non-python/scheme user-defined commands. |
| [[gdb show max-value-size|show max-value-size]] | Show maximum sized value gdb will load from the inferior. |
| [[gdb show may-call-functions|show may-call-functions]] | Show permission to call functions in the program. |
| [[gdb show may-insert-breakpoints|show may-insert-breakpoints]] | Show permission to insert breakpoints in the target. |
| [[gdb show may-insert-fast-tracepoints|show may-insert-fast-tracepoints]] | Show permission to insert fast tracepoints in the target. |
| [[gdb show may-insert-tracepoints|show may-insert-tracepoints]] | Show permission to insert tracepoints in the target. |
| [[gdb show may-interrupt|show may-interrupt]] | Show permission to interrupt or signal the target. |
| [[gdb show may-write-memory|show may-write-memory]] | Show permission to write into target memory. |
| [[gdb show may-write-registers|show may-write-registers]] | Show permission to write into registers. |
| [[gdb show mem inaccessible-by-default|show mem inaccessible-by-default]] | Show handling of unknown memory regions. |
| [[gdb show mem|show mem]] | Memory regions settings. |
| [[gdb show mi-async|show mi-async]] | Show whether MI asynchronous mode is enabled. |
| [[gdb show multiple-symbols|show multiple-symbols]] | Show how the debugger handles ambiguities in expressions. |
| [[gdb show non-stop|show non-stop]] | Show whether gdb controls the inferior in non-stop mode. |
| [[gdb show observer|show observer]] | Show whether gdb controls the inferior in observer mode. |
| [[gdb show opaque-type-resolution|show opaque-type-resolution]] | Show resolution of opaque struct/class/union types (if set before loading symbols). |
| [[gdb show osabi|show osabi]] | Show OS ABI of target. |
| [[gdb show output-radix|show output-radix]] | Show default output radix for printing of values. |
| [[gdb show overload-resolution|show overload-resolution]] | Show overload resolution in evaluating C++ functions. |
| [[gdb show pagination|show pagination]] | Show state of GDB output pagination. |
| [[gdb show paths|show paths]] | Current search path for finding object files. |
| [[gdb show print address|show print address]] | Show printing of addresses. |
| [[gdb show print array-indexes|show print array-indexes]] | Show printing of array indexes. |
| [[gdb show print array|show print array]] | Show pretty formatting of arrays. |
| [[gdb show print asm-demangle|show print asm-demangle]] | Show demangling of C++/ObjC names in disassembly listings. |
| [[gdb show print characters|show print characters]] | Show limit on string chars to print. |
| [[gdb show print demangle|show print demangle]] | Show demangling of encoded C++/ObjC names when displaying symbols. |
| [[gdb show print elements|show print elements]] | Show limit on array elements to print. |
| [[gdb show print entry-values|show print entry-values]] | Show printing of function arguments at function entry. |
| [[gdb show print finish|show print finish]] | Show whether `finish' prints the return value. |
| [[gdb show print frame-arguments|show print frame-arguments]] | Show printing of non-scalar frame arguments. |
| [[gdb show print frame-info|show print frame-info]] | Show printing of frame information. |
| [[gdb show print inferior-events|show print inferior-events]] | Show printing of inferior events (such as inferior start and exit). |
| [[gdb show print max-depth|show print max-depth]] | Show maximum print depth for nested structures, unions, and arrays. |
| [[gdb show print max-symbolic-offset|show print max-symbolic-offset]] | Show the largest offset that will be printed in <SYMBOL+1234> form. |
| [[gdb show print memory-tag-violations|show print memory-tag-violations]] | Show printing of memory tag violations for pointers. |
| [[gdb show print nibbles|show print nibbles]] | Show whether to print binary values in groups of four bits. |
| [[gdb show print null-stop|show print null-stop]] | Show printing of char arrays to stop at first null char. |
| [[gdb show print object|show print object]] | Show printing of C++ virtual function tables. |
| [[gdb show print pretty|show print pretty]] | Show pretty formatting of structures. |
| [[gdb show print raw-frame-arguments|show print raw-frame-arguments]] | Show whether to print frame arguments in raw form. |
| [[gdb show print raw-values|show print raw-values]] | Show whether to print values in raw form. |
| [[gdb show print repeats|show print repeats]] | Show threshold for repeated print elements. |
| [[gdb show print sevenbit-strings|show print sevenbit-strings]] | Show printing of 8-bit characters in strings as \nnn. |
| [[gdb show print static-members|show print static-members]] | Show printing of C++ static members. |
| [[gdb show print symbol-filename|show print symbol-filename]] | Show printing of source filename and line number with <SYMBOL>. |
| [[gdb show print symbol-loading|show print symbol-loading]] | Show printing of symbol loading messages. |
| [[gdb show print symbol|show print symbol]] | Show printing of symbol names when printing pointers. |
| [[gdb show print thread-events|show print thread-events]] | Show printing of thread events (such as thread start and exit). |
| [[gdb show print type hex|show print type hex]] | Show whether sizes and offsets of struct members are printed using hex notation. |
| [[gdb show print type methods|show print type methods]] | Show printing of methods defined in classes. |
| [[gdb show print type nested-type-limit|show print type nested-type-limit]] | Show the number of recursive nested type definitions to print. |
| [[gdb show print type typedefs|show print type typedefs]] | Show printing of typedefs defined in classes. |
| [[gdb show print type|show print type]] | Generic command for setting how types print. |
| [[gdb show print union|show print union]] | Show printing of unions interior to structures. |
| [[gdb show print vtbl|show print vtbl]] | Show printing of C++ virtual function tables. |
| [[gdb show print|show print]] | Generic command for showing print settings. |
| [[gdb show prompt|show prompt]] | Show gdb's prompt. |
| [[gdb show python dont-write-bytecode|show python dont-write-bytecode]] | Show whether the Python interpreter should avoid byte-compiling python modules. |
| [[gdb show python ignore-environment|show python ignore-environment]] | Show whether the Python interpreter showlist ignore environment variables. |
| [[gdb show python print-stack|show python print-stack]] | Show the mode of Python stack printing on error. |
| [[gdb show python|show python]] | Prefix command for python preference settings. |
| [[gdb show radix|show radix]] | Show the default input and output number radices. |
| [[gdb show range-stepping|show range-stepping]] | Show whether target-assisted range stepping is enabled. |
| [[gdb show record btrace bts buffer-size|show record btrace bts buffer-size]] | Show the record/replay bts buffer size. |
| [[gdb show record btrace bts|show record btrace bts]] | Show record btrace bts options. |
| [[gdb show record btrace cpu|show record btrace cpu]] | Show the cpu to be used for trace decode. |
| [[gdb show record btrace pt buffer-size|show record btrace pt buffer-size]] | Show the record/replay pt buffer size. |
| [[gdb show record btrace pt|show record btrace pt]] | Show record btrace pt options. |
| [[gdb show record btrace replay-memory-access|show record btrace replay-memory-access]] | Show what memory accesses are allowed during replay. |
| [[gdb show record btrace|show record btrace]] | Show record options. |
| [[gdb show record full insn-number-max|show record full insn-number-max]] | Show record/replay buffer limit. |
| [[gdb show record full memory-query|show record full memory-query]] | Show whether query if PREC cannot record memory change of next instruction. |
| [[gdb show record full stop-at-limit|show record full stop-at-limit]] | Show whether record/replay stops when record/replay buffer becomes full. |
| [[gdb show record full|show record full]] | Show record options. |
| [[gdb show record function-call-history-size|show record function-call-history-size]] | Show number of functions to print in "record function-call-history". |
| [[gdb show record instruction-history-size|show record instruction-history-size]] | Show number of instructions to print in "record instruction-history". |
| [[gdb show record|show record]] | Show record options. |
| [[gdb show remote TracepointSource-packet|show remote TracepointSource-packet]] | Show current use of remote protocol `TracepointSource' (TracepointSource) packet. |
| [[gdb show remote Z-packet|show remote Z-packet]] | Show use of remote protocol `Z' packets. |
| [[gdb show remote access-watchpoint-packet|show remote access-watchpoint-packet]] | Show current use of remote protocol `Z4' (access-watchpoint) packet. |
| [[gdb show remote agent-packet|show remote agent-packet]] | Show current use of remote protocol `QAgent' (agent) packet. |
| [[gdb show remote allow-packet|show remote allow-packet]] | Show current use of remote protocol `QAllow' (allow) packet. |
| [[gdb show remote attach-packet|show remote attach-packet]] | Show current use of remote protocol `vAttach' (attach) packet. |
| [[gdb show remote binary-download-packet|show remote binary-download-packet]] | Show current use of remote protocol `X' (binary-download) packet. |
| [[gdb show remote breakpoint-commands-packet|show remote breakpoint-commands-packet]] | Show current use of remote protocol `BreakpointCommands' (breakpoint-commands) packet. |
| [[gdb show remote btrace-conf-bts-size-packet|show remote btrace-conf-bts-size-packet]] | Show current use of remote protocol `Qbtrace-conf:bts:size' (btrace-conf-bts-size) packet. |
| [[gdb show remote btrace-conf-pt-size-packet|show remote btrace-conf-pt-size-packet]] | Show current use of remote protocol `Qbtrace-conf:pt:size' (btrace-conf-pt-size) packet. |
| [[gdb show remote catch-syscalls-packet|show remote catch-syscalls-packet]] | Show current use of remote protocol `QCatchSyscalls' (catch-syscalls) packet. |
| [[gdb show remote conditional-breakpoints-packet|show remote conditional-breakpoints-packet]] | Show current use of remote protocol `ConditionalBreakpoints' (conditional-breakpoints) packet. |
| [[gdb show remote conditional-tracepoints-packet|show remote conditional-tracepoints-packet]] | Show current use of remote protocol `ConditionalTracepoints' (conditional-tracepoints) packet. |
| [[gdb show remote ctrl-c-packet|show remote ctrl-c-packet]] | Show current use of remote protocol `vCtrlC' (ctrl-c) packet. |
| [[gdb show remote disable-btrace-packet|show remote disable-btrace-packet]] | Show current use of remote protocol `Qbtrace:off' (disable-btrace) packet. |
| [[gdb show remote disable-randomization-packet|show remote disable-randomization-packet]] | Show current use of remote protocol `QDisableRandomization' (disable-randomization) packet. |
| [[gdb show remote enable-btrace-bts-packet|show remote enable-btrace-bts-packet]] | Show current use of remote protocol `Qbtrace:bts' (enable-btrace-bts) packet. |
| [[gdb show remote enable-btrace-pt-packet|show remote enable-btrace-pt-packet]] | Show current use of remote protocol `Qbtrace:pt' (enable-btrace-pt) packet. |
| [[gdb show remote environment-hex-encoded-packet|show remote environment-hex-encoded-packet]] | Show current use of remote protocol `QEnvironmentHexEncoded' (environment-hex-encoded) packet. |
| [[gdb show remote environment-reset-packet|show remote environment-reset-packet]] | Show current use of remote protocol `QEnvironmentReset' (environment-reset) packet. |
| [[gdb show remote environment-unset-packet|show remote environment-unset-packet]] | Show current use of remote protocol `QEnvironmentUnset' (environment-unset) packet. |
| [[gdb show remote exec-event-feature-packet|show remote exec-event-feature-packet]] | Show current use of remote protocol `exec-event-feature' (exec-event-feature) packet. |
| [[gdb show remote exec-file|show remote exec-file]] | Show the remote pathname for "run". |
| [[gdb show remote fast-tracepoints-packet|show remote fast-tracepoints-packet]] | Show current use of remote protocol `FastTracepoints' (fast-tracepoints) packet. |
| [[gdb show remote fetch-register-packet|show remote fetch-register-packet]] | Show current use of remote protocol `p' (fetch-register) packet. |
| [[gdb show remote fork-event-feature-packet|show remote fork-event-feature-packet]] | Show current use of remote protocol `fork-event-feature' (fork-event-feature) packet. |
| [[gdb show remote get-thread-information-block-address-packet|show remote get-thread-information-block-address-packet]] | Show current use of remote protocol `qGetTIBAddr' (get-thread-information-block-address) packet. |
| [[gdb show remote get-thread-local-storage-address-packet|show remote get-thread-local-storage-address-packet]] | Show current use of remote protocol `qGetTLSAddr' (get-thread-local-storage-address) packet. |
| [[gdb show remote hardware-breakpoint-limit|show remote hardware-breakpoint-limit]] | Show the maximum number of target hardware breakpoints. |
| [[gdb show remote hardware-breakpoint-packet|show remote hardware-breakpoint-packet]] | Show current use of remote protocol `Z1' (hardware-breakpoint) packet. |
| [[gdb show remote hardware-watchpoint-length-limit|show remote hardware-watchpoint-length-limit]] | Show the maximum length (in bytes) of a target hardware watchpoint. |
| [[gdb show remote hardware-watchpoint-limit|show remote hardware-watchpoint-limit]] | Show the maximum number of target hardware watchpoints. |
| [[gdb show remote hostio-close-packet|show remote hostio-close-packet]] | Show current use of remote protocol `vFile:close' (hostio-close) packet. |
| [[gdb show remote hostio-fstat-packet|show remote hostio-fstat-packet]] | Show current use of remote protocol `vFile:fstat' (hostio-fstat) packet. |
| [[gdb show remote hostio-open-packet|show remote hostio-open-packet]] | Show current use of remote protocol `vFile:open' (hostio-open) packet. |
| [[gdb show remote hostio-pread-packet|show remote hostio-pread-packet]] | Show current use of remote protocol `vFile:pread' (hostio-pread) packet. |
| [[gdb show remote hostio-pwrite-packet|show remote hostio-pwrite-packet]] | Show current use of remote protocol `vFile:pwrite' (hostio-pwrite) packet. |
| [[gdb show remote hostio-readlink-packet|show remote hostio-readlink-packet]] | Show current use of remote protocol `vFile:readlink' (hostio-readlink) packet. |
| [[gdb show remote hostio-setfs-packet|show remote hostio-setfs-packet]] | Show current use of remote protocol `vFile:setfs' (hostio-setfs) packet. |
| [[gdb show remote hostio-unlink-packet|show remote hostio-unlink-packet]] | Show current use of remote protocol `vFile:unlink' (hostio-unlink) packet. |
| [[gdb show remote hwbreak-feature-packet|show remote hwbreak-feature-packet]] | Show current use of remote protocol `hwbreak-feature' (hwbreak-feature) packet. |
| [[gdb show remote install-in-trace-packet|show remote install-in-trace-packet]] | Show current use of remote protocol `InstallInTrace' (install-in-trace) packet. |
| [[gdb show remote interrupt-on-connect|show remote interrupt-on-connect]] | Show whether interrupt-sequence is sent to remote target when gdb connects to. |
| [[gdb show remote interrupt-sequence|show remote interrupt-sequence]] | Show interrupt sequence to remote target. |
| [[gdb show remote kill-packet|show remote kill-packet]] | Show current use of remote protocol `vKill' (kill) packet. |
| [[gdb show remote library-info-packet|show remote library-info-packet]] | Show current use of remote protocol `qXfer:libraries:read' (library-info) packet. |
| [[gdb show remote library-info-svr4-packet|show remote library-info-svr4-packet]] | Show current use of remote protocol `qXfer:libraries-svr4:read' (library-info-svr4) packet. |
| [[gdb show remote memory-map-packet|show remote memory-map-packet]] | Show current use of remote protocol `qXfer:memory-map:read' (memory-map) packet. |
| [[gdb show remote memory-read-packet-size|show remote memory-read-packet-size]] | Show the maximum number of bytes per memory-read packet. |
| [[gdb show remote memory-tagging-feature-packet|show remote memory-tagging-feature-packet]] | Show current use of remote protocol `memory-tagging-feature' (memory-tagging-feature) packet. |
| [[gdb show remote memory-write-packet-size|show remote memory-write-packet-size]] | Show the maximum number of bytes per memory-write packet. |
| [[gdb show remote multiprocess-feature-packet|show remote multiprocess-feature-packet]] | Show current use of remote protocol `multiprocess-feature' (multiprocess-feature) packet. |
| [[gdb show remote no-resumed-stop-reply-packet|show remote no-resumed-stop-reply-packet]] | Show current use of remote protocol `N stop reply' (no-resumed-stop-reply) packet. |
| [[gdb show remote noack-packet|show remote noack-packet]] | Show current use of remote protocol `QStartNoAckMode' (noack) packet. |
| [[gdb show remote osdata-packet|show remote osdata-packet]] | Show current use of remote protocol `qXfer:osdata:read' (osdata) packet. |
| [[gdb show remote pass-signals-packet|show remote pass-signals-packet]] | Show current use of remote protocol `QPassSignals' (pass-signals) packet. |
| [[gdb show remote pid-to-exec-file-packet|show remote pid-to-exec-file-packet]] | Show current use of remote protocol `qXfer:exec-file:read' (pid-to-exec-file) packet. |
| [[gdb show remote program-signals-packet|show remote program-signals-packet]] | Show current use of remote protocol `QProgramSignals' (program-signals) packet. |
| [[gdb show remote query-attached-packet|show remote query-attached-packet]] | Show current use of remote protocol `qAttached' (query-attached) packet. |
| [[gdb show remote read-aux-vector-packet|show remote read-aux-vector-packet]] | Show current use of remote protocol `qXfer:auxv:read' (read-aux-vector) packet. |
| [[gdb show remote read-btrace-conf-packet|show remote read-btrace-conf-packet]] | Show current use of remote protocol `qXfer:btrace-conf' (read-btrace-conf) packet. |
| [[gdb show remote read-btrace-packet|show remote read-btrace-packet]] | Show current use of remote protocol `qXfer:btrace' (read-btrace) packet. |
| [[gdb show remote read-fdpic-loadmap-packet|show remote read-fdpic-loadmap-packet]] | Show current use of remote protocol `qXfer:fdpic:read' (read-fdpic-loadmap) packet. |
| [[gdb show remote read-sdata-object-packet|show remote read-sdata-object-packet]] | Show current use of remote protocol `qXfer:statictrace:read' (read-sdata-object) packet. |
| [[gdb show remote read-siginfo-object-packet|show remote read-siginfo-object-packet]] | Show current use of remote protocol `qXfer:siginfo:read' (read-siginfo-object) packet. |
| [[gdb show remote read-watchpoint-packet|show remote read-watchpoint-packet]] | Show current use of remote protocol `Z3' (read-watchpoint) packet. |
| [[gdb show remote reverse-continue-packet|show remote reverse-continue-packet]] | Show current use of remote protocol `bc' (reverse-continue) packet. |
| [[gdb show remote reverse-step-packet|show remote reverse-step-packet]] | Show current use of remote protocol `bs' (reverse-step) packet. |
| [[gdb show remote run-packet|show remote run-packet]] | Show current use of remote protocol `vRun' (run) packet. |
| [[gdb show remote search-memory-packet|show remote search-memory-packet]] | Show current use of remote protocol `qSearch:memory' (search-memory) packet. |
| [[gdb show remote set-register-packet|show remote set-register-packet]] | Show current use of remote protocol `P' (set-register) packet. |
| [[gdb show remote set-working-dir-packet|show remote set-working-dir-packet]] | Show current use of remote protocol `QSetWorkingDir' (set-working-dir) packet. |
| [[gdb show remote software-breakpoint-packet|show remote software-breakpoint-packet]] | Show current use of remote protocol `Z0' (software-breakpoint) packet. |
| [[gdb show remote startup-with-shell-packet|show remote startup-with-shell-packet]] | Show current use of remote protocol `QStartupWithShell' (startup-with-shell) packet. |
| [[gdb show remote static-tracepoints-packet|show remote static-tracepoints-packet]] | Show current use of remote protocol `StaticTracepoints' (static-tracepoints) packet. |
| [[gdb show remote supported-packets-packet|show remote supported-packets-packet]] | Show current use of remote protocol `qSupported' (supported-packets) packet. |
| [[gdb show remote swbreak-feature-packet|show remote swbreak-feature-packet]] | Show current use of remote protocol `swbreak-feature' (swbreak-feature) packet. |
| [[gdb show remote symbol-lookup-packet|show remote symbol-lookup-packet]] | Show current use of remote protocol `qSymbol' (symbol-lookup) packet. |
| [[gdb show remote system-call-allowed|show remote system-call-allowed]] | Show if the host system(3) call is allowed for the target. |
| [[gdb show remote target-features-packet|show remote target-features-packet]] | Show current use of remote protocol `qXfer:features:read' (target-features) packet. |
| [[gdb show remote thread-events-packet|show remote thread-events-packet]] | Show current use of remote protocol `QThreadEvents' (thread-events) packet. |
| [[gdb show remote threads-packet|show remote threads-packet]] | Show current use of remote protocol `qXfer:threads:read' (threads) packet. |
| [[gdb show remote trace-buffer-size-packet|show remote trace-buffer-size-packet]] | Show current use of remote protocol `QTBuffer:size' (trace-buffer-size) packet. |
| [[gdb show remote trace-status-packet|show remote trace-status-packet]] | Show current use of remote protocol `qTStatus' (trace-status) packet. |
| [[gdb show remote traceframe-info-packet|show remote traceframe-info-packet]] | Show current use of remote protocol `qXfer:traceframe-info:read' (traceframe-info) packet. |
| [[gdb show remote unwind-info-block-packet|show remote unwind-info-block-packet]] | Show current use of remote protocol `qXfer:uib:read' (unwind-info-block) packet. |
| [[gdb show remote verbose-resume-packet|show remote verbose-resume-packet]] | Show current use of remote protocol `vCont' (verbose-resume) packet. |
| [[gdb show remote verbose-resume-supported-packet|show remote verbose-resume-supported-packet]] | Show current use of remote protocol `vContSupported' (verbose-resume-supported) packet. |
| [[gdb show remote vfork-event-feature-packet|show remote vfork-event-feature-packet]] | Show current use of remote protocol `vfork-event-feature' (vfork-event-feature) packet. |
| [[gdb show remote write-siginfo-object-packet|show remote write-siginfo-object-packet]] | Show current use of remote protocol `qXfer:siginfo:write' (write-siginfo-object) packet. |
| [[gdb show remote write-watchpoint-packet|show remote write-watchpoint-packet]] | Show current use of remote protocol `Z2' (write-watchpoint) packet. |
| [[gdb show remoteaddresssize|show remoteaddresssize]] | Show the maximum size of the address (in bits) in a memory packet. |
| [[gdb show remotecache|show remotecache]] | Show cache use for remote targets. |
| [[gdb show remotelogbase|show remotelogbase]] | Show numerical base for remote session logging. |
| [[gdb show remotelogfile|show remotelogfile]] | Show filename for remote session recording. |
| [[gdb show remotetimeout|show remotetimeout]] | Show timeout limit to wait for target to respond. |
| [[gdb show remotewritesize|show remotewritesize]] | Show the maximum number of bytes per memory write packet (deprecated). |
| [[gdb show remote|show remote]] | Remote protocol specific variables. |
| [[gdb show schedule-multiple|show schedule-multiple]] | Show mode for resuming threads of all processes. |
| [[gdb show scheduler-locking|show scheduler-locking]] | Show mode for locking scheduler during execution. |
| [[gdb show script-extension|show script-extension]] | Show mode for script filename extension recognition. |
| [[gdb show serial baud|show serial baud]] | Show baud rate for remote serial I/O. |
| [[gdb show serial parity|show serial parity]] | Show parity for remote serial I/O. |
| [[gdb show serial|show serial]] | Show default serial/parallel port configuration. |
| [[gdb show solib-search-path|show solib-search-path]] | Show the search path for loading non-absolute shared library symbol files. |
| [[gdb show source open|show source open]] | Show whether GDB should open source files. |
| [[gdb show source|show source]] | Generic command for showing source settings. |
| [[gdb show stack-cache|show stack-cache]] | Show cache use for stack access. |
| [[gdb show startup-quietly|show startup-quietly]] | Show whether GDB should start up quietly. |
| [[gdb show step-mode|show step-mode]] | Show mode of the step operation. |
| [[gdb show stop-on-solib-events|show stop-on-solib-events]] | Show stopping for shared library events. |
| [[gdb show style address background|show style address background]] | Show the background color for this property. |
| [[gdb show style address foreground|show style address foreground]] | Show the foreground color for this property. |
| [[gdb show style address intensity|show style address intensity]] | Show the display intensity for this property. |
| [[gdb show style address|show style address]] | Address display styling. |
| [[gdb show style disassembler comment background|show style disassembler comment background]] | Show the background color for this property. |
| [[gdb show style disassembler comment foreground|show style disassembler comment foreground]] | Show the foreground color for this property. |
| [[gdb show style disassembler comment intensity|show style disassembler comment intensity]] | Show the display intensity for this property. |
| [[gdb show style disassembler comment|show style disassembler comment]] | Disassembler comment display styling. |
| [[gdb show style disassembler enabled|show style disassembler enabled]] | Show whether disassembler output styling is enabled. |
| [[gdb show style disassembler immediate background|show style disassembler immediate background]] | Show the background color for this property. |
| [[gdb show style disassembler immediate foreground|show style disassembler immediate foreground]] | Show the foreground color for this property. |
| [[gdb show style disassembler immediate intensity|show style disassembler immediate intensity]] | Show the display intensity for this property. |
| [[gdb show style disassembler immediate|show style disassembler immediate]] | Disassembler immediate display styling. |
| [[gdb show style disassembler mnemonic background|show style disassembler mnemonic background]] | Show the background color for this property. |
| [[gdb show style disassembler mnemonic foreground|show style disassembler mnemonic foreground]] | Show the foreground color for this property. |
| [[gdb show style disassembler mnemonic intensity|show style disassembler mnemonic intensity]] | Show the display intensity for this property. |
| [[gdb show style disassembler mnemonic|show style disassembler mnemonic]] | Disassembler mnemonic display styling. |
| [[gdb show style disassembler register background|show style disassembler register background]] | Show the background color for this property. |
| [[gdb show style disassembler register foreground|show style disassembler register foreground]] | Show the foreground color for this property. |
| [[gdb show style disassembler register intensity|show style disassembler register intensity]] | Show the display intensity for this property. |
| [[gdb show style disassembler register|show style disassembler register]] | Disassembler register display styling. |
| [[gdb show style disassembler|show style disassembler]] | Style-specific settings for the disassembler. |
| [[gdb show style enabled|show style enabled]] | Show whether CLI is enabled. |
| [[gdb show style filename background|show style filename background]] | Show the background color for this property. |
| [[gdb show style filename foreground|show style filename foreground]] | Show the foreground color for this property. |
| [[gdb show style filename intensity|show style filename intensity]] | Show the display intensity for this property. |
| [[gdb show style filename|show style filename]] | Filename display styling. |
| [[gdb show style function background|show style function background]] | Show the background color for this property. |
| [[gdb show style function foreground|show style function foreground]] | Show the foreground color for this property. |
| [[gdb show style function intensity|show style function intensity]] | Show the display intensity for this property. |
| [[gdb show style function|show style function]] | Function name display styling. |
| [[gdb show style highlight background|show style highlight background]] | Show the background color for this property. |
| [[gdb show style highlight foreground|show style highlight foreground]] | Show the foreground color for this property. |
| [[gdb show style highlight intensity|show style highlight intensity]] | Show the display intensity for this property. |
| [[gdb show style highlight|show style highlight]] | Highlight display styling. |
| [[gdb show style metadata background|show style metadata background]] | Show the background color for this property. |
| [[gdb show style metadata foreground|show style metadata foreground]] | Show the foreground color for this property. |
| [[gdb show style metadata intensity|show style metadata intensity]] | Show the display intensity for this property. |
| [[gdb show style metadata|show style metadata]] | Metadata display styling. |
| [[gdb show style sources|show style sources]] | Show whether source code styling is enabled. |
| [[gdb show style title background|show style title background]] | Show the background color for this property. |
| [[gdb show style title foreground|show style title foreground]] | Show the foreground color for this property. |
| [[gdb show style title intensity|show style title intensity]] | Show the display intensity for this property. |
| [[gdb show style title|show style title]] | Title display styling. |
| [[gdb show style tui-active-border background|show style tui-active-border background]] | Show the background color for this property. |
| [[gdb show style tui-active-border foreground|show style tui-active-border foreground]] | Show the foreground color for this property. |
| [[gdb show style tui-active-border|show style tui-active-border]] | TUI active border display styling. |
| [[gdb show style tui-border background|show style tui-border background]] | Show the background color for this property. |
| [[gdb show style tui-border foreground|show style tui-border foreground]] | Show the foreground color for this property. |
| [[gdb show style tui-border|show style tui-border]] | TUI border display styling. |
| [[gdb show style variable background|show style variable background]] | Show the background color for this property. |
| [[gdb show style variable foreground|show style variable foreground]] | Show the foreground color for this property. |
| [[gdb show style variable intensity|show style variable intensity]] | Show the display intensity for this property. |
| [[gdb show style variable|show style variable]] | Variable name display styling. |
| [[gdb show style version background|show style version background]] | Show the background color for this property. |
| [[gdb show style version foreground|show style version foreground]] | Show the foreground color for this property. |
| [[gdb show style version intensity|show style version intensity]] | Show the display intensity for this property. |
| [[gdb show style version|show style version]] | Version string display styling. |
| [[gdb show style|show style]] | Style-specific settings. |
| [[gdb show substitute-path|show substitute-path]] | Show one or all substitution rules rewriting the source directories. |
| [[gdb show suppress-cli-notifications|show suppress-cli-notifications]] | Show whether printing notifications on CLI is suppressed. |
| [[gdb show sysroot|show sysroot]] | Show the current system root. |
| [[gdb show target-charset|show target-charset]] | Show the target character set. |
| [[gdb show target-file-system-kind|show target-file-system-kind]] | Show assumed file system kind for target reported file names. |
| [[gdb show target-wide-charset|show target-wide-charset]] | Show the target wide character set. |
| [[gdb show tcp auto-retry|show tcp auto-retry]] | Show auto-retry on socket connect. |
| [[gdb show tcp connect-timeout|show tcp connect-timeout]] | Show timeout limit in seconds for socket connection. |
| [[gdb show tcp|show tcp]] | TCP protocol specific variables. |
| [[gdb show tdesc filename|show tdesc filename]] | Show the file to read for an XML target description. |
| [[gdb show tdesc|show tdesc]] | Show target description specific variables. |
| [[gdb show trace-buffer-size|show trace-buffer-size]] | Show requested size of trace buffer. |
| [[gdb show trace-commands|show trace-commands]] | Show state of GDB CLI command tracing. |
| [[gdb show trace-notes|show trace-notes]] | Show the notes string to use for current and future trace runs. |
| [[gdb show trace-stop-notes|show trace-stop-notes]] | Show the notes string to use for future tstop commands. |
| [[gdb show trace-user|show trace-user]] | Show the user name to use for current and future trace runs. |
| [[gdb show trust-readonly-sections|show trust-readonly-sections]] | Show mode for reading from readonly sections. |
| [[gdb show unwind-on-terminating-exception|show unwind-on-terminating-exception]] | Show unwinding of stack if std::terminate() is called while in a call dummy. |
| [[gdb show unwindonsignal|show unwindonsignal]] | Show unwinding of stack if a signal is received while in a call dummy. |
| [[gdb show use-deprecated-index-sections|show use-deprecated-index-sections]] | Show whether to use deprecated gdb_index sections. |
| [[gdb show user|show user]] | Show definitions of non-python/scheme user defined commands. |
| [[gdb show values|show values]] | Elements of value history around item number IDX (or last ten). |
| [[gdb show varsize-limit|show varsize-limit]] | Show the maximum number of bytes allowed in a variable-size object. |
| [[gdb show verbose|show verbose]] | Show verbosity. |
| [[gdb show version|show version]] | Show what version of GDB this is. |
| [[gdb show warranty|show warranty]] | Various kinds of warranty you do not have. |
| [[gdb show watchdog|show watchdog]] | Show watchdog timer. |
| [[gdb show width|show width]] | Show number of characters where GDB should wrap lines of its output. |
| [[gdb show write|show write]] | Show writing into executable and core files. |
| [[gdb show|show]] | Generic command for showing things about the debugger. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
