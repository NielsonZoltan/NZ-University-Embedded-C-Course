---
tags: [reference, index, gcc-option]
status: stub
gen: bc076add86b7
---
# GCC Options - C Language

gcc options: C Language. From `arm-none-eabi-gcc --help`.

| Option | What it does |
|---|---|
| [[gcc -A|-A]] | Assert the <answer> to <question>. Putting '-' before <question> disables the <answer> to <question>. |
| [[gcc -CC|-CC]] | Do not discard comments in macro expansions. |
| [[gcc -C|-C]] | Do not discard comments. |
| [[gcc -D|-D]] | Define a <macro> with <val> as its value. If just <macro> is given, <val> is taken to be 1. |
| [[gcc -F|-F]] | Add <dir> to the end of the main framework include path. |
| [[gcc -H|-H]] | Print the name of header files as they are used. |
| [[gcc -I|-I]] | Add <dir> to the end of the main include path. |
| [[gcc -MD|-MD]] | Generate make dependencies and compile. |
| [[gcc -MF|-MF]] | Write dependency output to the given file. |
| [[gcc -MG|-MG]] | Treat missing header files as generated files. |
| [[gcc -MMD|-MMD]] | Like -MD but ignore system header files. |
| [[gcc -MM|-MM]] | Like -M but ignore system header files. |
| [[gcc -MP|-MP]] | Generate phony targets for all headers. |
| [[gcc -MQ|-MQ]] | Add a target that may require quoting. |
| [[gcc -MT|-MT]] | Add a target that does not require quoting. |
| [[gcc -M|-M]] | Generate make dependencies. |
| [[gcc -P|-P]] | Do not generate #line directives. |
| [[gcc -U|-U]] | Undefine <macro>. |
| [[gcc -Werror|-Werror]] | Treat all warnings as errors. |
| [[gcc -ansi|-ansi]] | A synonym for -std=c89 (for C) or -std=c++98 (for C++). |
| [[gcc -fada-spec-parent=unit|-fada-spec-parent=unit]] | Dump Ada specs as child units of given parent. |
| [[gcc -fasm|-fasm]] | Recognize the "asm" keyword. |
| [[gcc -fbuiltin|-fbuiltin]] | Recognize built-in functions. |
| [[gcc -fcanonical-system-headers|-fcanonical-system-headers]] | Where shorter, use canonicalized paths to systems headers. |
| [[gcc -fchkp-check-incomplete-type|-fchkp-check-incomplete-type]] | This switch has no effect. |
| [[gcc -fchkp-first-field-has-own-bounds|-fchkp-first-field-has-own-bounds]] | This switch has no effect. |
| [[gcc -fchkp-flexible-struct-trailing-arrays|-fchkp-flexible-struct-trailing-arrays]] | This switch has no effect. |
| [[gcc -fchkp-instrument-marked-only|-fchkp-instrument-marked-only]] | This switch has no effect. |
| [[gcc -fchkp-narrow-to-innermost-array|-fchkp-narrow-to-innermost-array]] | This switch has no effect. |
| [[gcc -fchkp-treat-zero-dynamic-size-as-infinite|-fchkp-treat-zero-dynamic-size-as-infinite]] | This switch has no effect. |
| [[gcc -fchkp-use-fast-string-functions|-fchkp-use-fast-string-functions]] | This switch has no effect. |
| [[gcc -fchkp-use-nochk-string-functions|-fchkp-use-nochk-string-functions]] | This switch has no effect. |
| [[gcc -fchkp-use-static-const-bounds|-fchkp-use-static-const-bounds]] | This switch has no effect. |
| [[gcc -fchkp-zero-input-bounds-for-main|-fchkp-zero-input-bounds-for-main]] | This switch has no effect. |
| [[gcc -fcond-mismatch|-fcond-mismatch]] | Allow the arguments of the '?' operator to have different types. |
| [[gcc -fdebug-cpp|-fdebug-cpp]] | Emit debug annotations during preprocessing. |
| [[gcc -fdirectives-only|-fdirectives-only]] | Preprocess directives only. |
| [[gcc -fdollars-in-identifiers|-fdollars-in-identifiers]] | Permit '$' as an identifier character. |
| [[gcc -fdump-ada-spec-slim|-fdump-ada-spec-slim]] | Write all declarations as Ada code for the given file only. |
| [[gcc -fdump-ada-spec|-fdump-ada-spec]] | Write all declarations as Ada code transitively. |
| [[gcc -femit-struct-debug-baseonly|-femit-struct-debug-baseonly]] | Aggressive reduced debug info for structs. |
| [[gcc -femit-struct-debug-detailed|-femit-struct-debug-detailed=]] | Detailed reduced debug info for structs. |
| [[gcc -femit-struct-debug-reduced|-femit-struct-debug-reduced]] | Conservative reduced debug info for structs. |
| [[gcc -fexec-charset|-fexec-charset=]] | Convert all strings and character constants to character set <cset>. |
| [[gcc -fextended-identifiers|-fextended-identifiers]] | Permit universal character names (\u and \U) in identifiers. |
| [[gcc -ffreestanding|-ffreestanding]] | Do not assume that standard C libraries and "main" exist. |
| [[gcc -fgimple|-fgimple]] | Enable parsing GIMPLE. |
| [[gcc -fgnu89-inline|-fgnu89-inline]] | Use traditional GNU semantics for inline functions. |
| [[gcc -fhosted|-fhosted]] | Assume normal C execution environment. |
| [[gcc -finput-charset|-finput-charset=]] | Specify the default character set for source files. |
| [[gcc -flax-vector-conversions|-flax-vector-conversions]] | Allow implicit conversions between vectors with differing numbers of subparts and/or differing element types. |
| [[gcc -fmacro-prefix-map|-fmacro-prefix-map=]] | Map one directory name to another in __FILE__, __BASE_FILE__, and __builtin_FILE(). |
| [[gcc -fmax-include-depth|-fmax-include-depth=]] | fmax-include-depth=<number> Set the maximum depth of the nested #include. |
| [[gcc -fms-extensions|-fms-extensions]] | Don't warn about uses of Microsoft extensions. |
| [[gcc -fopenacc-dim|-fopenacc-dim=]] | Specify default OpenACC compute dimensions. |
| [[gcc -fopenacc|-fopenacc]] | Enable OpenACC. |
| [[gcc -fopenmp-simd|-fopenmp-simd]] | Enable OpenMP's SIMD directives. |
| [[gcc -fopenmp|-fopenmp]] | Enable OpenMP (implies -frecursive in Fortran). |
| [[gcc -fpch-preprocess|-fpch-preprocess]] | Look for and use PCH files even when preprocessing. |
| [[gcc -fplan9-extensions|-fplan9-extensions]] | Enable Plan 9 language extensions. |
| [[gcc -fpreprocessed|-fpreprocessed]] | Treat the input file as already preprocessed. |
| [[gcc -fsigned-bitfields|-fsigned-bitfields]] | When "signed" or "unsigned" is not given make the bitfield signed. |
| [[gcc -fsigned-char|-fsigned-char]] | Make "char" signed by default. |
| [[gcc -fsso-struct|-fsso-struct=]] | Set the default scalar storage order. |
| [[gcc -fstrict-flex-arrays|-fstrict-flex-arrays=]] | -fstrict-flex-arrays=<level> Control when to treat the trailing array of a structure as a flexible array member for the purposes of accessing the elements of such an array. The default is treating all trailing arrays of structures as flexible array members. |
| [[gcc -ftrack-macro-expansion|-ftrack-macro-expansion=]] | Track locations of tokens coming from macro expansion and display them in error messages. |
| [[gcc -funsigned-bitfields|-funsigned-bitfields]] | When "signed" or "unsigned" is not given make the bitfield unsigned. |
| [[gcc -funsigned-char|-funsigned-char]] | Make "char" unsigned by default. |
| [[gcc -fwide-exec-charset|-fwide-exec-charset=]] | Convert all wide strings and character constants to character set <cset>. |
| [[gcc -fworking-directory|-fworking-directory]] | Generate a #line directive pointing at the current working directory. |
| [[gcc -idirafter|-idirafter]] | Add <dir> to the end of the system include path. |
| [[gcc -imacros|-imacros]] | Accept definition of macros in <file>. |
| [[gcc -imultilib|-imultilib]] | Set <dir> to be the multilib include subdirectory. |
| [[gcc -include|-include]] | Include the contents of <file> before other files. |
| [[gcc -iprefix|-iprefix]] | Specify <path> as a prefix for next two options. |
| [[gcc -iquote|-iquote]] | Add <dir> to the end of the quote include path. |
| [[gcc -isysroot|-isysroot]] | Set <dir> to be the system root directory. |
| [[gcc -isystem|-isystem]] | Add <dir> to the start of the system include path. |
| [[gcc -iwithprefixbefore|-iwithprefixbefore]] | Add <dir> to the end of the main include path. |
| [[gcc -iwithprefix|-iwithprefix]] | Add <dir> to the end of the system include path. |
| [[gcc -nostdinc|-nostdinc]] | Do not search standard system include directories (those specified with -isystem will still be used). |
| [[gcc -remap|-remap]] | Remap file names when including files. |
| [[gcc -std=c11|-std=c11]] | Conform to the ISO 2011 C standard. |
| [[gcc -std=c17|-std=c17]] | Conform to the ISO 2017 C standard (published in 2018). |
| [[gcc -std=c18|-std=c18]] | Conform to the ISO 2017 C standard (published in 2018). Same as -std=c17. |
| [[gcc -std=c2x|-std=c2x]] | Conform to the ISO 202X C standard draft (experimental and incomplete support). |
| [[gcc -std=c89|-std=c89]] | Conform to the ISO 1990 C standard. Same as -std=c90. |
| [[gcc -std=c90|-std=c90]] | Conform to the ISO 1990 C standard. |
| [[gcc -std=c99|-std=c99]] | Conform to the ISO 1999 C standard. |
| [[gcc -std=gnu11|-std=gnu11]] | Conform to the ISO 2011 C standard with GNU extensions. |
| [[gcc -std=gnu17|-std=gnu17]] | Conform to the ISO 2017 C standard (published in 2018) with GNU extensions. |
| [[gcc -std=gnu18|-std=gnu18]] | Conform to the ISO 2017 C standard (published in 2018) with GNU extensions. Same as -std=gnu17. |
| [[gcc -std=gnu2x|-std=gnu2x]] | Conform to the ISO 202X C standard draft with GNU extensions (experimental and incomplete support). |
| [[gcc -std=gnu89|-std=gnu89]] | Conform to the ISO 1990 C standard with GNU extensions. Same as -std=gnu90. |
| [[gcc -std=gnu90|-std=gnu90]] | Conform to the ISO 1990 C standard with GNU extensions. |
| [[gcc -std=gnu99|-std=gnu99]] | Conform to the ISO 1999 C standard with GNU extensions. |
| [[gcc -std=iso9899 1990|-std=iso9899:1990]] | Conform to the ISO 1990 C standard. Same as -std=c90. |
| [[gcc -std=iso9899 199409|-std=iso9899:199409]] | Conform to the ISO 1990 C standard as amended in 1994. |
| [[gcc -std=iso9899 1999|-std=iso9899:1999]] | Conform to the ISO 1999 C standard. Same as -std=c99. |
| [[gcc -std=iso9899 2011|-std=iso9899:2011]] | Conform to the ISO 2011 C standard. Same as -std=c11. |
| [[gcc -std=iso9899 2017|-std=iso9899:2017]] | Conform to the ISO 2017 C standard (published in 2018). Same as -std=c17. |
| [[gcc -std=iso9899 2018|-std=iso9899:2018]] | Conform to the ISO 2017 C standard (published in 2018). Same as -std=c17. |
| [[gcc -traditional-cpp|-traditional-cpp]] | Enable traditional preprocessing. |
| [[gcc -trigraphs|-trigraphs]] | Support ISO C trigraphs. |
| [[gcc -undef|-undef]] | Do not predefine system-specific and GCC-specific macros. |
| [[gcc -v|-v]] | Enable verbose output. |
| [[gcc -w|-w]] | Suppress warnings. |

## Related
- [[GCC]]
- [[Compiler Flags]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
