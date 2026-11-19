---
tags: [reference, index, gcc-option]
status: stub
gen: b24649573415
---
# GCC Options - General

gcc options: General. From `arm-none-eabi-gcc --help`.

| Option | What it does |
|---|---|
| [[gcc --completion|--completion=]] | Provide bash completion for options starting with provided string. |
| [[gcc --help|--help]] | Display this information. |
| [[gcc --target-help|--target-help]] | Display target specific command line options (including assembler and linker options). |
| [[gcc -Waggregate-return|-Waggregate-return]] | Warn about returning structures, unions or arrays. |
| [[gcc -Waggressive-loop-optimizations|-Waggressive-loop-optimizations]] | Warn if a loop with constant number of iterations triggers undefined behavior. |
| [[gcc -Wanalyzer-allocation-size|-Wanalyzer-allocation-size]] | Warn about code paths in which a pointer to a buffer is assigned to an incompatible type. |
| [[gcc -Wanalyzer-deref-before-check|-Wanalyzer-deref-before-check]] | Warn about code paths in which a pointer is checked for NULL after it has already been dereferenced. |
| [[gcc -Wanalyzer-double-fclose|-Wanalyzer-double-fclose]] | Warn about code paths in which a stdio FILE can be closed more than once. |
| [[gcc -Wanalyzer-double-free|-Wanalyzer-double-free]] | Warn about code paths in which a pointer can be freed more than once. |
| [[gcc -Wanalyzer-exposure-through-output-file|-Wanalyzer-exposure-through-output-file]] | Warn about code paths in which sensitive data is written to a file. |
| [[gcc -Wanalyzer-exposure-through-uninit-copy|-Wanalyzer-exposure-through-uninit-copy]] | Warn about code paths in which sensitive data is copied across a security boundary. |
| [[gcc -Wanalyzer-fd-access-mode-mismatch|-Wanalyzer-fd-access-mode-mismatch]] | Warn about code paths in which read on a write-only file descriptor is attempted, or vice versa. |
| [[gcc -Wanalyzer-fd-double-close|-Wanalyzer-fd-double-close]] | Warn about code paths in which a file descriptor can be closed more than once. |
| [[gcc -Wanalyzer-fd-leak|-Wanalyzer-fd-leak]] | Warn about code paths in which a file descriptor is not closed. |
| [[gcc -Wanalyzer-fd-phase-mismatch|-Wanalyzer-fd-phase-mismatch]] | Warn about code paths in which an operation is attempted in the wrong phase of a file descriptor's lifetime. |
| [[gcc -Wanalyzer-fd-type-mismatch|-Wanalyzer-fd-type-mismatch]] | Warn about code paths in which an operation is attempted on the wrong type of file descriptor. |
| [[gcc -Wanalyzer-fd-use-after-close|-Wanalyzer-fd-use-after-close]] | Warn about code paths in which a read or write is performed on a closed file descriptor. |
| [[gcc -Wanalyzer-fd-use-without-check|-Wanalyzer-fd-use-without-check]] | Warn about code paths in which a file descriptor is used without being checked for validity. |
| [[gcc -Wanalyzer-file-leak|-Wanalyzer-file-leak]] | Warn about code paths in which a stdio FILE is not closed. |
| [[gcc -Wanalyzer-free-of-non-heap|-Wanalyzer-free-of-non-heap]] | Warn about code paths in which a non-heap pointer is freed. |
| [[gcc -Wanalyzer-imprecise-fp-arithmetic|-Wanalyzer-imprecise-fp-arithmetic]] | Warn about code paths in which floating- point arithmetic is used in locations where precise computation is needed. |
| [[gcc -Wanalyzer-infinite-recursion|-Wanalyzer-infinite-recursion]] | Warn about code paths which appear to lead to infinite recursion. |
| [[gcc -Wanalyzer-jump-through-null|-Wanalyzer-jump-through-null]] | Warn about code paths in which a NULL function pointer is called. |
| [[gcc -Wanalyzer-malloc-leak|-Wanalyzer-malloc-leak]] | Warn about code paths in which a heap-allocated pointer leaks. |
| [[gcc -Wanalyzer-mismatching-deallocation|-Wanalyzer-mismatching-deallocation]] | Warn about code paths in which the wrong deallocation function is called. |
| [[gcc -Wanalyzer-null-argument|-Wanalyzer-null-argument]] | Warn about code paths in which NULL is passed to a must-not-be-NULL function argument. |
| [[gcc -Wanalyzer-null-dereference|-Wanalyzer-null-dereference]] | Warn about code paths in which a NULL pointer is dereferenced. |
| [[gcc -Wanalyzer-out-of-bounds|-Wanalyzer-out-of-bounds]] | Warn about code paths in which a write or read to a buffer is out-of-bounds. |
| [[gcc -Wanalyzer-possible-null-argument|-Wanalyzer-possible-null-argument]] | Warn about code paths in which a possibly- NULL value is passed to a must-not-be-NULL function argument. |
| [[gcc -Wanalyzer-possible-null-dereference|-Wanalyzer-possible-null-dereference]] | Warn about code paths in which a possibly-NULL pointer is dereferenced. |
| [[gcc -Wanalyzer-putenv-of-auto-var|-Wanalyzer-putenv-of-auto-var]] | Warn about code paths in which an on-stack buffer is passed to putenv. |
| [[gcc -Wanalyzer-shift-count-negative|-Wanalyzer-shift-count-negative]] | Warn about code paths in which a shift with negative count is attempted. |
| [[gcc -Wanalyzer-shift-count-overflow|-Wanalyzer-shift-count-overflow]] | Warn about code paths in which a shift with count >= width of type is attempted. |
| [[gcc -Wanalyzer-stale-setjmp-buffer|-Wanalyzer-stale-setjmp-buffer]] | Warn about code paths in which a longjmp rewinds to a jmp_buf saved in a stack frame that has returned. |
| [[gcc -Wanalyzer-tainted-allocation-size|-Wanalyzer-tainted-allocation-size]] | Warn about code paths in which an unsanitized value is used as an allocation size. |
| [[gcc -Wanalyzer-tainted-array-index|-Wanalyzer-tainted-array-index]] | Warn about code paths in which an unsanitized value is used as an array index. |
| [[gcc -Wanalyzer-tainted-assertion|-Wanalyzer-tainted-assertion]] | Warn about code paths in which an 'assert()' is made involving an unsanitized value. |
| [[gcc -Wanalyzer-tainted-divisor|-Wanalyzer-tainted-divisor]] | Warn about code paths in which an unsanitized value is used as a divisor. |
| [[gcc -Wanalyzer-tainted-offset|-Wanalyzer-tainted-offset]] | Warn about code paths in which an unsanitized value is used as a pointer offset. |
| [[gcc -Wanalyzer-tainted-size|-Wanalyzer-tainted-size]] | Warn about code paths in which an unsanitized value is used as a size. |
| [[gcc -Wanalyzer-too-complex|-Wanalyzer-too-complex]] | Warn if the code is too complicated for the analyzer to fully explore. |
| [[gcc -Wanalyzer-unsafe-call-within-signal-handler|-Wanalyzer-unsafe-call-within-signal-handler]] | Warn about code paths in which an async-signal-unsafe function is called from a signal handler. |
| [[gcc -Wanalyzer-use-after-free|-Wanalyzer-use-after-free]] | Warn about code paths in which a freed value is used. |
| [[gcc -Wanalyzer-use-of-pointer-in-stale-stack-frame|-Wanalyzer-use-of-pointer-in-stale-stack-frame]] | Warn about code paths in which a pointer to a stale stack frame is used. |
| [[gcc -Wanalyzer-use-of-uninitialized-value|-Wanalyzer-use-of-uninitialized-value]] | Warn about code paths in which an uninitialized value is used. |
| [[gcc -Wanalyzer-va-arg-type-mismatch|-Wanalyzer-va-arg-type-mismatch]] | Warn about code paths in which va_arg uses the wrong type. |
| [[gcc -Wanalyzer-va-list-exhausted|-Wanalyzer-va-list-exhausted]] | Warn about code paths in which va_arg is used too many times on a va_list. |
| [[gcc -Wanalyzer-va-list-leak|-Wanalyzer-va-list-leak]] | Warn about code paths in which va_start or va_copy is used without a corresponding va_end. |
| [[gcc -Wanalyzer-va-list-use-after-va-end|-Wanalyzer-va-list-use-after-va-end]] | Warn about code paths in which a va_list is used after va_end. |
| [[gcc -Wanalyzer-write-to-const|-Wanalyzer-write-to-const]] | Warn about code paths which attempt to write to a const object. |
| [[gcc -Wanalyzer-write-to-string-literal|-Wanalyzer-write-to-string-literal]] | Warn about code paths which attempt to write to a string literal. |
| [[gcc -Warray-bounds|-Warray-bounds=]] | Warn if an array is accessed out of bounds. |
| [[gcc -Wattribute-alias|-Wattribute-alias]] | Warn about type safety and similar errors and mismatches in declarations with alias attributes. Same as -Wattribute-alias=. |
| [[gcc -Wattribute-warning|-Wattribute-warning]] | Warn about uses of __attribute__((warning)) declarations. |
| [[gcc -Wattributes|-Wattributes]] | Warn about inappropriate attribute usage. |
| [[gcc -Wcannot-profile|-Wcannot-profile]] | Warn when profiling instrumentation was requested, but could not be applied to a certain function. |
| [[gcc -Wcast-align=strict|-Wcast-align=strict]] | Warn about pointer casts which increase alignment. |
| [[gcc -Wcast-align|-Wcast-align]] | Warn about pointer casts which increase alignment. |
| [[gcc -Wcomplain-wrong-lang|-Wcomplain-wrong-lang]] | Complain when a command-line option is valid, but not applicable to the current front end. |
| [[gcc -Wcoverage-invalid-line-number|-Wcoverage-invalid-line-number]] | Warn in case a function ends earlier than it begins due to an invalid linenum macros. |
| [[gcc -Wcoverage-mismatch|-Wcoverage-mismatch]] | Warn in case profiles in -fprofile-use do not match. |
| [[gcc -Wdisabled-optimization|-Wdisabled-optimization]] | Warn when an optimization pass is disabled. |
| [[gcc -Wfatal-errors|-Wfatal-errors]] | Exit on the first error occurred. |
| [[gcc -Wframe-larger-than|-Wframe-larger-than=]] | Warn if a function's stack frame requires in excess of <byte-size>. |
| [[gcc -Wfree-nonheap-object|-Wfree-nonheap-object]] | Warn when attempting to free a non-heap object. |
| [[gcc -Wimplicit-fallthrough|-Wimplicit-fallthrough=]] | Warn when a switch case falls through. |
| [[gcc -Winline|-Winline]] | Warn when an inlined function cannot be inlined. |
| [[gcc -Winvalid-memory-model|-Winvalid-memory-model]] | Warn when an atomic memory model parameter is known to be outside the valid range. |
| [[gcc -Wlarger-than|-Wlarger-than=]] | Warn if an object's size exceeds <byte-size>. |
| [[gcc -Wlto-type-mismatch|-Wlto-type-mismatch]] | During link time optimization warn about mismatched types of global declarations. |
| [[gcc -Wmissing-profile|-Wmissing-profile]] | Warn in case profiles in -fprofile-use do not exist. |
| [[gcc -Wno-frame-larger-than|-Wno-frame-larger-than]] | Disable -Wframe-larger-than= warning. Equivalent to -Wframe-larger-than=<SIZE_MAX> or larger. Same as -Wframe-larger-than=. |
| [[gcc -Wno-larger-than|-Wno-larger-than]] | Disable -Wlarger-than= warning. Equivalent to -Wlarger-than=<SIZE_MAX> or larger. Same as -Wlarger-than=. |
| [[gcc -Wno-stack-usage|-Wno-stack-usage]] | Disable Wstack-usage= warning. Equivalent to Wstack-usage=<SIZE_MAX> or larger. Same as -Wstack-usage=. |
| [[gcc -Wnull-dereference|-Wnull-dereference]] | Warn if dereferencing a NULL pointer may lead to erroneous or undefined behavior. |
| [[gcc -Wodr|-Wodr]] | Warn about some C++ One Definition Rule violations during link time optimization. |
| [[gcc -Woverflow|-Woverflow]] | Warn about overflow in arithmetic expressions. |
| [[gcc -Wpacked|-Wpacked]] | Warn when the packed attribute has no effect on struct layout. |
| [[gcc -Wpadded|-Wpadded]] | Warn when padding is required to align structure members. |
| [[gcc -Wreturn-local-addr|-Wreturn-local-addr]] | Warn about returning a pointer/reference to a local or temporary variable. |
| [[gcc -Wshadow=compatible-local|-Wshadow=compatible-local]] | Warn when one local variable shadows another local variable or parameter of compatible type. |
| [[gcc -Wshadow=global|-Wshadow=global]] | Warn when one variable shadows another (globally). Same as -Wshadow. |
| [[gcc -Wshadow=local|-Wshadow=local]] | Warn when one local variable shadows another local variable or parameter. |
| [[gcc -Wshadow|-Wshadow]] | Warn when one variable shadows another. Same as -Wshadow=global. |
| [[gcc -Wstack-protector|-Wstack-protector]] | Warn when not issuing stack smashing protection for some reason. |
| [[gcc -Wstack-usage|-Wstack-usage=]] | Warn if stack usage might exceed <byte-size>. |
| [[gcc -Wsuggest-attribute=cold|-Wsuggest-attribute=cold]] | Warn about functions which might be candidates for __attribute__((cold)). |
| [[gcc -Wsuggest-attribute=const|-Wsuggest-attribute=const]] | Warn about functions which might be candidates for __attribute__((const)). |
| [[gcc -Wsuggest-attribute=malloc|-Wsuggest-attribute=malloc]] | Warn about functions which might be candidates for __attribute__((malloc)). |
| [[gcc -Wsuggest-attribute=noreturn|-Wsuggest-attribute=noreturn]] | Warn about functions which might be candidates for __attribute__((noreturn)). |
| [[gcc -Wsuggest-attribute=pure|-Wsuggest-attribute=pure]] | Warn about functions which might be candidates for __attribute__((pure)). |
| [[gcc -Wsuggest-final-methods|-Wsuggest-final-methods]] | Warn about C++ virtual methods where adding final keyword would improve code quality. |
| [[gcc -Wsuggest-final-types|-Wsuggest-final-types]] | Warn about C++ polymorphic types where adding final keyword would improve code quality. |
| [[gcc -Wswitch-unreachable|-Wswitch-unreachable]] | Warn about statements between switch's controlling expression and the first case. |
| [[gcc -Wtrampolines|-Wtrampolines]] | Warn whenever a trampoline is generated. |
| [[gcc -Wtrivial-auto-var-init|-Wtrivial-auto-var-init]] | Warn about cases where -ftrivial-auto-var-init cannot initialize an auto variable. |
| [[gcc -Wtsan|-Wtsan]] | Warn about unsupported features in ThreadSanitizer. |
| [[gcc -Wtype-limits|-Wtype-limits]] | Warn if a comparison is always true or always false due to the limited range of the data type. |
| [[gcc -Wunused-but-set-parameter|-Wunused-but-set-parameter]] | Warn when a function parameter is only set, otherwise unused. |
| [[gcc -Wunused-but-set-variable|-Wunused-but-set-variable]] | Warn when a variable is only set, otherwise unused. |
| [[gcc -Wunused-function|-Wunused-function]] | Warn when a function is unused. |
| [[gcc -Wunused-label|-Wunused-label]] | Warn when a label is unused. |
| [[gcc -Wunused-value|-Wunused-value]] | Warn when an expression value is unused. |
| [[gcc -Wuse-after-free|-Wuse-after-free]] | Warn for uses of pointers to deallocated storage. |
| [[gcc -Wvector-operation-performance|-Wvector-operation-performance]] | Warn when a vector operation is compiled outside the SIMD. |
| [[gcc -aux-info|-aux-info]] | Emit declaration information into <file>. |
| [[gcc -dumpbase-ext|-dumpbase-ext]] | -dumpbase-ext .<ext> Drop a trailing .<ext> from the dump basename to name auxiliary output files. |
| [[gcc -dumpbase|-dumpbase]] | Set the file basename to be used for dumps. |
| [[gcc -dumpdir|-dumpdir]] | Set the directory name to be used for dumps. |
| [[gcc -fPIC|-fPIC]] | Generate position-independent code if possible (large mode). |
| [[gcc -fPIE|-fPIE]] | Generate position-independent code for executables if possible (large mode). |
| [[gcc -fabi-version|-fabi-version=]] | The version of the C++ ABI in use. |
| [[gcc -fanalyzer-call-summaries|-fanalyzer-call-summaries]] | Approximate the effect of function calls to simplify analysis. |
| [[gcc -fanalyzer-checker|-fanalyzer-checker=]] | Restrict the analyzer to run just the named checker. |
| [[gcc -fanalyzer-feasibility|-fanalyzer-feasibility]] | Verify that paths are feasible when emitting diagnostics. |
| [[gcc -fanalyzer-fine-grained|-fanalyzer-fine-grained]] | Avoid combining multiple statements into one exploded edge. |
| [[gcc -fanalyzer-show-duplicate-count|-fanalyzer-show-duplicate-count]] | Issue a note when diagnostics are deduplicated. |
| [[gcc -fanalyzer-state-merge|-fanalyzer-state-merge]] | Merge similar-enough states during analysis. |
| [[gcc -fanalyzer-state-purge|-fanalyzer-state-purge]] | Purge unneeded state during analysis. |
| [[gcc -fanalyzer-suppress-followups|-fanalyzer-suppress-followups]] | Stop exploring an execution path after certain diagnostics. |
| [[gcc -fanalyzer-transitivity|-fanalyzer-transitivity]] | Enable transitivity of constraints during analysis. |
| [[gcc -fanalyzer-undo-inlining|-fanalyzer-undo-inlining]] | Try to reconstruct function calls and returns after inlining. |
| [[gcc -fanalyzer-verbose-edges|-fanalyzer-verbose-edges]] | Emit more verbose descriptions of control flow in diagnostics. |
| [[gcc -fanalyzer-verbose-state-changes|-fanalyzer-verbose-state-changes]] | Emit more verbose descriptions of state changes in diagnostics. |
| [[gcc -fanalyzer-verbosity|-fanalyzer-verbosity=]] | Control which events are displayed in diagnostic paths. |
| [[gcc -fanalyzer|-fanalyzer]] | Enable static analysis pass. |
| [[gcc -fasan-shadow-offset|-fasan-shadow-offset=]] | Use custom shadow memory offset. |
| [[gcc -fauto-profile|-fauto-profile]] | Use sample profile information for call graph node weights. The default profile file is fbdata.afdo in 'pwd'. |
| [[gcc -fcall-saved-|-fcall-saved-]] | Mark <register> as being preserved across functions. |
| [[gcc -fcall-used-|-fcall-used-]] | Mark <register> as being corrupted by function calls. |
| [[gcc -fcallgraph-info|-fcallgraph-info]] | Output callgraph information on a per-file basis. |
| [[gcc -fcanon-prefix-map|-fcanon-prefix-map]] | For -f*-prefix-map= options compare canonicalized pathnames rather than just strings. |
| [[gcc -fcf-protection|-fcf-protection=]] | Instrument functions with checks to verify jump/call/return control-flow transfer instructions have valid targets. |
| [[gcc -fcheck-new|-fcheck-new]] | Check the return value of new in C++. |
| [[gcc -fchecking|-fchecking]] | Perform internal consistency checkings. |
| [[gcc -fcommon|-fcommon]] | Put uninitialized globals in the common section. |
| [[gcc -fcompare-debug-second|-fcompare-debug-second]] | Run only the second compilation of -fcompare- debug. |
| [[gcc -fcompare-debug|-fcompare-debug]] | Compile with and without e.g. -gtoggle, and compare the final-insns dump. |
| [[gcc -fcyclomatic-complexity|-fcyclomatic-complexity]] | Output cyclomatic complexity information on a per- function basis. |
| [[gcc -fdata-sections|-fdata-sections]] | Place data items into their own section. |
| [[gcc -fdbg-cnt-list|-fdbg-cnt-list]] | List all available debugging counters with their limits and counts. |
| [[gcc -fdbg-cnt|-fdbg-cnt=]] | Set the debug counter limit. |
| [[gcc -fdebug-prefix-map|-fdebug-prefix-map=]] | Map one directory name to another in debug information. |
| [[gcc -fdebug-types-section|-fdebug-types-section]] | Output .debug_types section when using DWARF v4 debuginfo. |
| [[gcc -fdevirtualize-at-ltrans|-fdevirtualize-at-ltrans]] | Stream extra data to support more aggressive devirtualization in LTO local transformation mode. |
| [[gcc -fdiagnostics-color|-fdiagnostics-color=]] | Colorize diagnostics. |
| [[gcc -fdiagnostics-column-origin|-fdiagnostics-column-origin=]] | The default is 1-based as per GNU style, but some utilities may expect 0-based, for example. |
| [[gcc -fdiagnostics-column-unit|-fdiagnostics-column-unit=]] | Select whether column numbers are output as display columns (default) or raw bytes. |
| [[gcc -fdiagnostics-escape-format|-fdiagnostics-escape-format=]] | Select how to escape non- printable-ASCII bytes in the source for diagnostics that suggest it. |
| [[gcc -fdiagnostics-format|-fdiagnostics-format=]] | Select output format. |
| [[gcc -fdiagnostics-generate-patch|-fdiagnostics-generate-patch]] | Print fix-it hints to stderr in unified diff format. |
| [[gcc -fdiagnostics-minimum-margin-width|-fdiagnostics-minimum-margin-width=]] | Set minimum width of left margin of source code when showing source. |
| [[gcc -fdiagnostics-parseable-fixits|-fdiagnostics-parseable-fixits]] | Print fix-it hints in machine-readable form. |
| [[gcc -fdiagnostics-path-format|-fdiagnostics-path-format=]] | Specify how to print any control-flow path associated with a diagnostic. |
| [[gcc -fdiagnostics-plain-output|-fdiagnostics-plain-output]] | Turn off any diagnostics features that complicate the output, such as line numbers, color, and warning URLs. |
| [[gcc -fdiagnostics-show-caret|-fdiagnostics-show-caret]] | Show the source line with a caret indicating the column. |
| [[gcc -fdiagnostics-show-cwe|-fdiagnostics-show-cwe]] | Print CWE identifiers for diagnostic messages, where available. |
| [[gcc -fdiagnostics-show-labels|-fdiagnostics-show-labels]] | Show labels annotating ranges of source code when showing source. |
| [[gcc -fdiagnostics-show-line-numbers|-fdiagnostics-show-line-numbers]] | Show line numbers in the left margin when showing source. |
| [[gcc -fdiagnostics-show-location|-fdiagnostics-show-location=]] | How often to emit source location at the beginning of line-wrapped diagnostics. |
| [[gcc -fdiagnostics-show-option|-fdiagnostics-show-option]] | Amend appropriate diagnostic messages with the command line option that controls them. |
| [[gcc -fdiagnostics-show-path-depths|-fdiagnostics-show-path-depths]] | Show stack depths of events in paths. |
| [[gcc -fdiagnostics-show-rules|-fdiagnostics-show-rules]] | Print any rules associated with diagnostic messages. |
| [[gcc -fdiagnostics-urls|-fdiagnostics-urls=]] | Embed URLs in diagnostics. |
| [[gcc -fdisable-|-fdisable-]] | Disable an optimization pass. |
| [[gcc -fdump-analyzer-callgraph|-fdump-analyzer-callgraph]] | Dump analyzer-specific call graph information to a SRCFILE.callgraph.dot file. |
| [[gcc -fdump-analyzer-exploded-graph|-fdump-analyzer-exploded-graph]] | Dump the analyzer exploded graph to a SRCFILE.eg.dot file. |
| [[gcc -fdump-analyzer-exploded-nodes-2|-fdump-analyzer-exploded-nodes-2]] | Dump a textual representation of the exploded graph to SRCFILE.eg.txt. |
| [[gcc -fdump-analyzer-exploded-nodes-3|-fdump-analyzer-exploded-nodes-3]] | Dump a textual representation of the exploded graph to SRCFILE.eg-ID.txt. |
| [[gcc -fdump-analyzer-exploded-nodes|-fdump-analyzer-exploded-nodes]] | Emit diagnostics showing the location of nodes in the exploded graph. |
| [[gcc -fdump-analyzer-exploded-paths|-fdump-analyzer-exploded-paths]] | Dump a textual representation of each diagnostic's exploded path to SRCFILE.IDX.KIND.epath.txt. |
| [[gcc -fdump-analyzer-feasibility|-fdump-analyzer-feasibility]] | Dump various analyzer internals to SRCFILE.*.fg.dot and SRCFILE.*.tg.dot. |
| [[gcc -fdump-analyzer-json|-fdump-analyzer-json]] | Dump analyzer-specific data to a SRCFILE.analyzer.json.gz file. |
| [[gcc -fdump-analyzer-state-purge|-fdump-analyzer-state-purge]] | Dump state-purging information to a SRCFILE.state- purge.dot file. |
| [[gcc -fdump-analyzer-stderr|-fdump-analyzer-stderr]] | Dump various analyzer internals to stderr. |
| [[gcc -fdump-analyzer-supergraph|-fdump-analyzer-supergraph]] | Dump the analyzer supergraph to a SRCFILE.supergraph.dot file. |
| [[gcc -fdump-analyzer-untracked|-fdump-analyzer-untracked]] | Emit custom warnings with internal details intended for analyzer developers. |
| [[gcc -fdump-analyzer|-fdump-analyzer]] | Dump various analyzer internals to SRCFILE.analyzer.txt. |
| [[gcc -fdump-final-insns=filename|-fdump-final-insns=filename]] | Dump to filename the insns at the end of translation. |
| [[gcc -fdump-go-spec=filename|-fdump-go-spec=filename]] | Write all declarations to file as Go code. |
| [[gcc -fdump-internal-locations|-fdump-internal-locations]] | Dump detailed information on GCC's internal representation of source code locations. |
| [[gcc -fdump-noaddr|-fdump-noaddr]] | Suppress output of addresses in debugging dumps. |
| [[gcc -fdump-passes|-fdump-passes]] | Dump optimization passes. |
| [[gcc -fdump-unnumbered-links|-fdump-unnumbered-links]] | Suppress output of previous and next insn numbers in debugging dumps. |
| [[gcc -fdump-unnumbered|-fdump-unnumbered]] | Suppress output of instruction numbers, line number notes and addresses in debugging dumps. |
| [[gcc -fdump-|-fdump-]] | Dump various compiler internals to a file. |
| [[gcc -fdwarf2-cfi-asm|-fdwarf2-cfi-asm]] | Enable CFI tables via GAS assembler directives. |
| [[gcc -feliminate-unused-debug-symbols|-feliminate-unused-debug-symbols]] | Perform unused symbol elimination in debug info. |
| [[gcc -feliminate-unused-debug-types|-feliminate-unused-debug-types]] | Perform unused type elimination in debug info. |
| [[gcc -femit-class-debug-always|-femit-class-debug-always]] | Do not suppress C++ class debug information. |
| [[gcc -fenable-|-fenable-]] | Enable an optimization pass. |
| [[gcc -ffat-lto-objects|-ffat-lto-objects]] | Output lto objects containing both the intermediate language and binary output. |
| [[gcc -ffile-prefix-map|-ffile-prefix-map=]] | Map one directory name to another in compilation result. |
| [[gcc -ffixed-|-ffixed-]] | Mark <register> as being unavailable to the compiler. |
| [[gcc -ffunction-sections|-ffunction-sections]] | Place each function into its own section. |
| [[gcc -fgnat-encodings|-fgnat-encodings=]] | Select the balance between GNAT encodings and standard DWARF emitted in the debug information. |
| [[gcc -fgnu-tm|-fgnu-tm]] | Enable support for GNU transactional memory. |
| [[gcc -fgnu-unique|-fgnu-unique]] | Use STB_GNU_UNIQUE if supported by the assembler. |
| [[gcc -fident|-fident]] | Process #ident directives. |
| [[gcc -finhibit-size-directive|-finhibit-size-directive]] | Do not generate .size directives. |
| [[gcc -finline-limit|-finline-limit=]] | Limit the size of inlined functions to <number>. |
| [[gcc -finstrument-functions-exclude-file-list=filename,|-finstrument-functions-exclude-file-list=filename,...]] | Do not instrument functions listed in files. |
| [[gcc -finstrument-functions-exclude-function-list=name,|-finstrument-functions-exclude-function-list=name,...]] | Do not instrument listed functions. |
| [[gcc -finstrument-functions-once|-finstrument-functions-once]] | Instrument function entry and exit with profiling calls invoked once. |
| [[gcc -finstrument-functions|-finstrument-functions]] | Instrument function entry and exit with profiling calls. |
| [[gcc -fira-verbose|-fira-verbose=]] | Control IRA's level of diagnostic messages. |
| [[gcc -fkeep-inline-functions|-fkeep-inline-functions]] | Generate code for functions even if they are fully inlined. |
| [[gcc -fkeep-static-consts|-fkeep-static-consts]] | Emit static const variables even if they are not used. |
| [[gcc -fkeep-static-functions|-fkeep-static-functions]] | Generate code for static functions even if they are never called. |
| [[gcc -flarge-source-files|-flarge-source-files]] | Improve GCC's ability to track column numbers in large source files, at the expense of slower compilation. |
| [[gcc -fleading-underscore|-fleading-underscore]] | Give external symbols a leading underscore. |
| [[gcc -floop-block|-floop-block]] | Enable loop nest transforms. Same as -floop-nest- optimize. Same as -floop-nest-optimize. |
| [[gcc -floop-strip-mine|-floop-strip-mine]] | Enable loop nest transforms. Same as -floop-nest- optimize. Same as -floop-nest-optimize. |
| [[gcc -flto-compression-level|-flto-compression-level=]] | Use zlib/zstd compression level <number> for IL. |
| [[gcc -flto-partition|-flto-partition=]] | Specify the algorithm to partition symbols and vars at linktime. |
| [[gcc -flto-report-wpa|-flto-report-wpa]] | Report various link-time optimization statistics for WPA only. |
| [[gcc -flto-report|-flto-report]] | Report various link-time optimization statistics. |
| [[gcc -flto|-flto]] | Enable link-time optimization. |
| [[gcc -fmax-errors|-fmax-errors=]] | Maximum number of errors to report. |
| [[gcc -fmem-report-wpa|-fmem-report-wpa]] | Report on permanent memory allocation in WPA only. |
| [[gcc -fmem-report|-fmem-report]] | Report on permanent memory allocation. |
| [[gcc -fmerge-all-constants|-fmerge-all-constants]] | Attempt to merge identical constants and constant variables. |
| [[gcc -fmerge-constants|-fmerge-constants]] | Attempt to merge identical constants across compilation units. |
| [[gcc -fmerge-debug-strings|-fmerge-debug-strings]] | Attempt to merge identical debug strings across compilation units. |
| [[gcc -fmessage-length|-fmessage-length=]] | Limit diagnostics to <number> characters per line. 0 suppresses line-wrapping. |
| [[gcc -fmultiflags|-fmultiflags]] | Building block for specs-based multilib-aware TFLAGS. |
| [[gcc -foffload-abi|-foffload-abi=]] | Set the ABI to use in an offload compiler. |
| [[gcc -foffload-options|-foffload-options=]] | Specify options for the offloading targets. |
| [[gcc -fpcc-struct-return|-fpcc-struct-return]] | Return small aggregates in memory, not registers. |
| [[gcc -fpermitted-flt-eval-methods|-fpermitted-flt-eval-methods=]] | Specify which values of FLT_EVAL_METHOD are permitted. |
| [[gcc -fplugin-arg-|-fplugin-arg-]] | Specify argument <key>=<value> for plugin <name>. |
| [[gcc -fplugin|-fplugin=]] | Specify a plugin to load. |
| [[gcc -fpost-ipa-mem-report|-fpost-ipa-mem-report]] | Report on memory allocation before interprocedural optimization. |
| [[gcc -fpre-ipa-mem-report|-fpre-ipa-mem-report]] | Report on memory allocation before interprocedural optimization. |
| [[gcc -fprofile-abs-path|-fprofile-abs-path]] | Generate absolute source path names for gcov. |
| [[gcc -fprofile-arcs|-fprofile-arcs]] | Insert arc-based program profiling code. |
| [[gcc -fprofile-correction|-fprofile-correction]] | Enable correction of flow inconsistent profile data input. |
| [[gcc -fprofile-dir|-fprofile-dir=]] | Set the top-level directory for storing the profile data. The default is 'pwd'. |
| [[gcc -fprofile-exclude-files|-fprofile-exclude-files=]] | Instrument only functions from files whose name does not match any of the regular expressions (separated by semi-colons). |
| [[gcc -fprofile-filter-files|-fprofile-filter-files=]] | Instrument only functions from files whose name matches any of the regular expressions (separated by semi-colons). |
| [[gcc -fprofile-generate|-fprofile-generate]] | Enable common options for generating profile info for profile feedback directed optimizations. |
| [[gcc -fprofile-info-section|-fprofile-info-section]] | Register the profile information in the .gcov_info section instead of using a constructor/ destructor. |
| [[gcc -fprofile-note|-fprofile-note=]] | Select the name for storing the profile note file. |
| [[gcc -fprofile-prefix-map|-fprofile-prefix-map=]] | Map one directory name to another in GCOV coverage result. |
| [[gcc -fprofile-prefix-path|-fprofile-prefix-path=]] | Remove prefix from absolute path before mangling name for -fprofile-generate= and -fprofile-use=. |
| [[gcc -fprofile-report|-fprofile-report]] | Report on consistency of profile. |
| [[gcc -fprofile-reproducible|-fprofile-reproducible=]] | Control level of reproducibility of profile gathered by -fprofile- generate. |
| [[gcc -fprofile-update|-fprofile-update=]] | Set the profile update method. |
| [[gcc -fprofile-use|-fprofile-use]] | Enable common options for performing profile feedback directed optimizations. |
| [[gcc -fprofile-values|-fprofile-values]] | Insert code to profile values of expressions. |
| [[gcc -fprofile|-fprofile]] | Enable basic program profiling code. |
| [[gcc -frandom-seed|-frandom-seed=]] | Make compile reproducible using <string>. |
| [[gcc -frecord-gcc-switches|-frecord-gcc-switches]] | Record gcc command line switches in the object file. |
| [[gcc -freport-bug|-freport-bug]] | Collect and dump debug information into temporary file if ICE in C/C++ compiler occurred. |
| [[gcc -fsanitize-coverage|-fsanitize-coverage=]] | Select type of coverage sanitization. |
| [[gcc -fsanitize-recover|-fsanitize-recover=]] | After diagnosing undefined behavior attempt to continue execution. |
| [[gcc -fsanitize-sections|-fsanitize-sections=]] | Sanitize global variables in user-defined sections. |
| [[gcc -fsanitize-trap|-fsanitize-trap=]] | Use traps instead of diagnostics of undefined behavior sanitizers. |
| [[gcc -fsanitize|-fsanitize=]] | Select what to sanitize. |
| [[gcc -fsched-verbose|-fsched-verbose=]] | Set the verbosity level of the scheduler. |
| [[gcc -fself-test|-fself-test=]] | Run self-tests, using the given path to locate test files. |
| [[gcc -fshow-column|-fshow-column]] | Show column numbers in diagnostics, when available. Default on. |
| [[gcc -fsplit-stack|-fsplit-stack]] | Generate discontiguous stack frames. |
| [[gcc -fstack-limit-register|-fstack-limit-register=]] | Trap if the stack goes past <register>. |
| [[gcc -fstack-limit-symbol|-fstack-limit-symbol=]] | Trap if the stack goes past symbol <name>. |
| [[gcc -fstack-usage|-fstack-usage]] | Output stack usage information on a per-function basis. |
| [[gcc -fstrict-overflow|-fstrict-overflow]] | Treat signed overflow as undefined. Negated as -fwrapv -fwrapv-pointer. |
| [[gcc -fsync-libcalls|-fsync-libcalls]] | Implement __atomic operations via libcalls to legacy __sync functions. |
| [[gcc -fsyntax-only|-fsyntax-only]] | Check for syntax errors, then stop. |
| [[gcc -ftabstop|-ftabstop=]] | -ftabstop=<number> Distance between tab stops for column reporting. |
| [[gcc -ftest-coverage|-ftest-coverage]] | Create data files needed by "gcov". |
| [[gcc -ftime-report-details|-ftime-report-details]] | Record times taken by sub-phases separately. |
| [[gcc -ftime-report|-ftime-report]] | Report the time taken by each compiler pass. |
| [[gcc -ftls-model|-ftls-model=]] | Set the default thread-local storage code generation model. |
| [[gcc -ftrampolines|-ftrampolines]] | For targets that normally need trampolines for nested functions, always generate them instead of using descriptors. |
| [[gcc -ftree-loop-linear|-ftree-loop-linear]] | Enable loop nest transforms. Same as -floop-nest- optimize. Same as -floop-nest-optimize. |
| [[gcc -funit-at-a-time|-funit-at-a-time]] | Compile whole compilation unit at a time. |
| [[gcc -fuse-ld=bfd|-fuse-ld=bfd]] | Use the bfd linker instead of the default linker. |
| [[gcc -fuse-ld=gold|-fuse-ld=gold]] | Use the gold linker instead of the default linker. |
| [[gcc -fuse-ld=lld|-fuse-ld=lld]] | Use the lld LLVM linker instead of the default linker. |
| [[gcc -fuse-ld=mold|-fuse-ld=mold]] | Use the Modern linker (MOLD) linker instead of the default linker. |
| [[gcc -fverbose-asm|-fverbose-asm]] | Add extra commentary to assembler output. |
| [[gcc -fvisibility|-fvisibility=]] | Set the default symbol visibility. |
| [[gcc -fvtable-verify|-fvtable-verify=]] | Validate vtable pointers before using them. |
| [[gcc -fvtv-counts|-fvtv-counts]] | Output vtable verification counters. |
| [[gcc -fvtv-debug|-fvtv-debug]] | Output vtable verification pointer sets information. |
| [[gcc -fwhole-program|-fwhole-program]] | Perform whole program optimizations. |
| [[gcc -fzero-call-used-regs|-fzero-call-used-regs=]] | Clear call-used registers upon function return. |
| [[gcc -fzero-initialized-in-bss|-fzero-initialized-in-bss]] | Put zero initialized data in the bss section. |
| [[gcc -gas-loc-support|-gas-loc-support]] | Assume assembler support for (DWARF2+) .loc directives. |
| [[gcc -gas-locview-support|-gas-locview-support]] | Assume assembler support for view in (DWARF2+) .loc directives. |
| [[gcc -gbtf|-gbtf]] | Generate BTF debug information at default level. |
| [[gcc -gcolumn-info|-gcolumn-info]] | Record DW_AT_decl_column and DW_AT_call_column in DWARF. |
| [[gcc -gctf|-gctf]] | Generate CTF debug information at default level. |
| [[gcc -gdescribe-dies|-gdescribe-dies]] | Add description attributes to some DWARF DIEs that have no name attribute. |
| [[gcc -gdwarf-|-gdwarf-]] | Generate debug information in DWARF v2 (or later) format. |
| [[gcc -gdwarf32|-gdwarf32]] | Use 32-bit DWARF format when emitting DWARF debug information. |
| [[gcc -gdwarf64|-gdwarf64]] | Use 64-bit DWARF format when emitting DWARF debug information. |
| [[gcc -gdwarf|-gdwarf]] | Generate debug information in default version of DWARF format. |
| [[gcc -ggdb|-ggdb]] | Generate debug information in default extended format. |
| [[gcc -ggnu-pubnames|-ggnu-pubnames]] | Generate DWARF pubnames and pubtypes sections with GNU extensions. |
| [[gcc -ginline-points|-ginline-points]] | Generate extended entry point information for inlined functions. |
| [[gcc -ginternal-reset-location-views|-ginternal-reset-location-views]] | Compute locview reset points based on insn length estimates. |
| [[gcc -gno-pubnames|-gno-pubnames]] | Don't generate DWARF pubnames and pubtypes sections. |
| [[gcc -gpubnames|-gpubnames]] | Generate DWARF pubnames and pubtypes sections. |
| [[gcc -grecord-gcc-switches|-grecord-gcc-switches]] | Record gcc command line switches in DWARF DW_AT_producer. |
| [[gcc -gsplit-dwarf|-gsplit-dwarf]] | Generate debug information in separate .dwo files. |
| [[gcc -gstrict-dwarf|-gstrict-dwarf]] | Don't emit DWARF additions beyond selected version. |
| [[gcc -gtoggle|-gtoggle]] | Toggle debug information generation. |
| [[gcc -gvariable-location-views|-gvariable-location-views]] | Augment variable location lists with progressive views. |
| [[gcc -gvms|-gvms]] | Generate debug information in VMS format. |
| [[gcc -gz|-gz]] | Generate compressed debug sections. |
| [[gcc -g|-g]] | Generate debug information in default format. |
| [[gcc -imultiarch|-imultiarch]] | Set <dir> to be the multiarch include subdirectory. |
| [[gcc -iplugindir|-iplugindir=]] | Set <dir> to be the default plugin directory. |
| [[gcc -mverbose-cost-dump|-mverbose-cost-dump]] | Enable more verbose RTX cost dumps during debug. For GCC developers use only. |
| [[gcc -pedantic-errors|-pedantic-errors]] | Like -pedantic but issue them as errors. |
| [[gcc -quiet|-quiet]] | Do not display functions compiled or elapsed time. |
| [[gcc -version|-version]] | Display the compiler's version. |

## Related
- [[GCC]]
- [[Compiler Flags]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
