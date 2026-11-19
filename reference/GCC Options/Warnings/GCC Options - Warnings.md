---
tags: [reference, index, gcc-option]
status: stub
gen: e47c563e926b
---
# GCC Options - Warnings

gcc options: Warnings. From `arm-none-eabi-gcc --help`.

| Option | What it does |
|---|---|
| [[gcc -WNSObject-attribute|-WNSObject-attribute]] | Warn if the NSObject attribute is applied to a non-typedef. |
| [[gcc -Wabi|-Wabi]] | Warn about things that will change when compiling with an ABI-compliant compiler. |
| [[gcc -Wabsolute-value|-Wabsolute-value]] | Warn on suspicious calls of standard functions computing absolute values. |
| [[gcc -Waddress-of-packed-member|-Waddress-of-packed-member]] | Warn when the address of packed member of struct or union is taken. |
| [[gcc -Waddress|-Waddress]] | Warn about suspicious uses of memory addresses. |
| [[gcc -Walloc-size-larger-than|-Walloc-size-larger-than=]] | Warn for calls to allocation functions that attempt to allocate objects larger than the specified number of bytes. |
| [[gcc -Walloc-zero|-Walloc-zero]] | Warn for calls to allocation functions that specify zero bytes. |
| [[gcc -Walloca-larger-than|-Walloca-larger-than=]] | Warn on unbounded uses of alloca, and on bounded uses of alloca whose bound can be larger than <number> bytes. |
| [[gcc -Walloca|-Walloca]] | Warn on any use of alloca. |
| [[gcc -Wall|-Wall]] | Enable most warning messages. |
| [[gcc -Warith-conversion|-Warith-conversion]] | Warn if conversion of the result of arithmetic might change the value even though converting the operands cannot. |
| [[gcc -Warray-compare|-Warray-compare]] | Warn about comparisons between two operands of array type. |
| [[gcc -Warray-parameter|-Warray-parameter]] | Warn about mismatched declarations of array parameters and unsafe accesses to them. Same as -Warray-parameter=. |
| [[gcc -Wbad-function-cast|-Wbad-function-cast]] | Warn about casting functions to incompatible types. |
| [[gcc -Wbidi-chars|-Wbidi-chars=]] | -Wbidi-chars=[none\|unpaired\|any\|ucn] Warn about UTF-8 bidirectional control characters. |
| [[gcc -Wbool-compare|-Wbool-compare]] | Warn about boolean expression compared with an integer value different from true/false. |
| [[gcc -Wbool-operation|-Wbool-operation]] | Warn about certain operations on boolean expressions. |
| [[gcc -Wbuiltin-declaration-mismatch|-Wbuiltin-declaration-mismatch]] | Warn when a built-in function is declared with the wrong signature. |
| [[gcc -Wbuiltin-macro-redefined|-Wbuiltin-macro-redefined]] | Warn when a built-in preprocessor macro is undefined or redefined. |
| [[gcc -Wc++-compat|-Wc++-compat]] | Warn about C constructs that are not in the common subset of C and C++. |
| [[gcc -Wc11-c2x-compat|-Wc11-c2x-compat]] | Warn about features not present in ISO C11, but present in ISO C2X. |
| [[gcc -Wc90-c99-compat|-Wc90-c99-compat]] | Warn about features not present in ISO C90, but present in ISO C99. |
| [[gcc -Wc99-c11-compat|-Wc99-c11-compat]] | Warn about features not present in ISO C99, but present in ISO C11. |
| [[gcc -Wcast-function-type|-Wcast-function-type]] | Warn about casts between incompatible function types. |
| [[gcc -Wcast-qual|-Wcast-qual]] | Warn about casts which discard qualifiers. |
| [[gcc -Wchar-subscripts|-Wchar-subscripts]] | Warn about subscripts whose type is "char". |
| [[gcc -Wclobbered|-Wclobbered]] | Warn about variables that might be changed by "longjmp" or "vfork". |
| [[gcc -Wcomments|-Wcomments]] | Synonym for -Wcomment. Same as -Wcomment. |
| [[gcc -Wcomment|-Wcomment]] | Warn about possibly nested block comments, and C++ comments spanning more than one physical line. |
| [[gcc -Wconversion|-Wconversion]] | Warn for implicit type conversions that may change a value. |
| [[gcc -Wcpp|-Wcpp]] | Warn when a #warning directive is encountered. |
| [[gcc -Wdangling-else|-Wdangling-else]] | Warn about dangling else. |
| [[gcc -Wdangling-pointer|-Wdangling-pointer]] | Warn for uses of pointers to auto variables whose lifetime has ended. Same as -Wdangling-pointer=. |
| [[gcc -Wdate-time|-Wdate-time]] | Warn about __TIME__, __DATE__ and __TIMESTAMP__ usage. |
| [[gcc -Wdeclaration-after-statement|-Wdeclaration-after-statement]] | Warn when a declaration is found after a statement. |
| [[gcc -Wdesignated-init|-Wdesignated-init]] | Warn about positional initialization of structs requiring designated initializers. |
| [[gcc -Wdiscarded-array-qualifiers|-Wdiscarded-array-qualifiers]] | Warn if qualifiers on arrays which are pointer targets are discarded. |
| [[gcc -Wdiscarded-qualifiers|-Wdiscarded-qualifiers]] | Warn if type qualifiers on pointers are discarded. |
| [[gcc -Wdiv-by-zero|-Wdiv-by-zero]] | Warn about compile-time integer division by zero. |
| [[gcc -Wdouble-promotion|-Wdouble-promotion]] | Warn about implicit conversions from "float" to "double". |
| [[gcc -Wduplicate-decl-specifier|-Wduplicate-decl-specifier]] | Warn when a declaration has duplicate const, volatile, restrict or _Atomic specifier. |
| [[gcc -Wduplicated-branches|-Wduplicated-branches]] | Warn about duplicated branches in if-else statements. |
| [[gcc -Wduplicated-cond|-Wduplicated-cond]] | Warn about duplicated conditions in an if-else-if chain. |
| [[gcc -Wempty-body|-Wempty-body]] | Warn about an empty body in an if or else statement. |
| [[gcc -Wendif-labels|-Wendif-labels]] | Warn about stray tokens after #else and #endif. |
| [[gcc -Wenum-compare|-Wenum-compare]] | Warn about comparison of different enum types. |
| [[gcc -Wenum-conversion|-Wenum-conversion]] | Warn about implicit conversion of enum types. |
| [[gcc -Wenum-int-mismatch|-Wenum-int-mismatch]] | Warn about enum/integer type mismatches. |
| [[gcc -Wexpansion-to-defined|-Wexpansion-to-defined]] | Warn if "defined" is used outside #if. |
| [[gcc -Wextra|-Wextra]] | Print extra (possibly unwanted) warnings. |
| [[gcc -Wfloat-conversion|-Wfloat-conversion]] | Warn for implicit type conversions that cause loss of floating point precision. |
| [[gcc -Wfloat-equal|-Wfloat-equal]] | Warn if testing floating point numbers for equality. |
| [[gcc -Wformat-contains-nul|-Wformat-contains-nul]] | Warn about format strings that contain NUL bytes. |
| [[gcc -Wformat-diag|-Wformat-diag]] | Warn about GCC format strings with strings unsuitable for diagnostics. |
| [[gcc -Wformat-extra-args|-Wformat-extra-args]] | Warn if passing too many arguments to a function for its format string. |
| [[gcc -Wformat-nonliteral|-Wformat-nonliteral]] | Warn about format strings that are not literals. |
| [[gcc -Wformat-overflow|-Wformat-overflow]] | Warn about function calls with format strings that write past the end of the destination region. Same as -Wformat-overflow=1. Same as -Wformat-overflow=. |
| [[gcc -Wformat-security|-Wformat-security]] | Warn about possible security problems with format functions. |
| [[gcc -Wformat-signedness|-Wformat-signedness]] | Warn about sign differences with format functions. |
| [[gcc -Wformat-truncation|-Wformat-truncation]] | Warn about calls to snprintf and similar functions that truncate output. Same as -Wformat- truncation=1. Same as -Wformat-truncation=. |
| [[gcc -Wformat-y2k|-Wformat-y2k]] | Warn about strftime formats yielding 2-digit years. |
| [[gcc -Wformat-zero-length|-Wformat-zero-length]] | Warn about zero-length formats. |
| [[gcc -Wformat|-Wformat]] | Warn about printf/scanf/strftime/strfmon format string anomalies. Same as -Wformat=. |
| [[gcc -Wframe-address|-Wframe-address]] | Warn when __builtin_frame_address or __builtin_return_address is used unsafely. |
| [[gcc -Wif-not-aligned|-Wif-not-aligned]] | Warn when the field in a struct is not aligned. |
| [[gcc -Wignored-attributes|-Wignored-attributes]] | Warn whenever attributes are ignored. |
| [[gcc -Wignored-qualifiers|-Wignored-qualifiers]] | Warn whenever type qualifiers are ignored. |
| [[gcc -Wimplicit-function-declaration|-Wimplicit-function-declaration]] | Warn about implicit function declarations. |
| [[gcc -Wimplicit-int|-Wimplicit-int]] | Warn when a declaration does not specify a type. |
| [[gcc -Wimplicit|-Wimplicit]] | Warn about implicit declarations. |
| [[gcc -Wincompatible-pointer-types|-Wincompatible-pointer-types]] | Warn when there is a conversion between pointers that have incompatible types. |
| [[gcc -Winfinite-recursion|-Winfinite-recursion]] | Warn for infinitely recursive calls. |
| [[gcc -Winit-self|-Winit-self]] | Warn about variables which are initialized to themselves. |
| [[gcc -Wint-conversion|-Wint-conversion]] | Warn about incompatible integer to pointer and pointer to integer conversions. |
| [[gcc -Wint-in-bool-context|-Wint-in-bool-context]] | Warn for suspicious integer expressions in boolean context. |
| [[gcc -Wint-to-pointer-cast|-Wint-to-pointer-cast]] | Warn when there is a cast to a pointer from an integer of a different size. |
| [[gcc -Winvalid-pch|-Winvalid-pch]] | Warn about PCH files that are found but not used. |
| [[gcc -Winvalid-utf8|-Winvalid-utf8]] | Warn about invalid UTF-8 characters. |
| [[gcc -Wjump-misses-init|-Wjump-misses-init]] | Warn when a jump misses a variable initialization. |
| [[gcc -Wlogical-not-parentheses|-Wlogical-not-parentheses]] | Warn when logical not is used on the left hand side operand of a comparison. |
| [[gcc -Wlogical-op|-Wlogical-op]] | Warn when a logical operator is suspiciously always evaluating to true or false. |
| [[gcc -Wlong-long|-Wlong-long]] | Do not warn about using "long long" when -pedantic. |
| [[gcc -Wmain|-Wmain]] | Warn about suspicious declarations of "main". |
| [[gcc -Wmaybe-uninitialized|-Wmaybe-uninitialized]] | Warn about maybe uninitialized automatic variables. |
| [[gcc -Wmemset-elt-size|-Wmemset-elt-size]] | Warn about suspicious calls to memset where the third argument contains the number of elements not multiplied by the element size. |
| [[gcc -Wmemset-transposed-args|-Wmemset-transposed-args]] | Warn about suspicious calls to memset where the third argument is constant literal zero and the second is not. |
| [[gcc -Wmisleading-indentation|-Wmisleading-indentation]] | Warn when the indentation of the code does not reflect the block structure. |
| [[gcc -Wmismatched-dealloc|-Wmismatched-dealloc]] | Warn for deallocation calls with arguments returned from mismatched allocation functions. |
| [[gcc -Wmissing-attributes|-Wmissing-attributes]] | Warn about declarations of entities that may be missing attributes that related entities have been declared with. |
| [[gcc -Wmissing-braces|-Wmissing-braces]] | Warn about possibly missing braces around initializers. |
| [[gcc -Wmissing-declarations|-Wmissing-declarations]] | Warn about global functions without previous declarations. |
| [[gcc -Wmissing-field-initializers|-Wmissing-field-initializers]] | Warn about missing fields in struct initializers. |
| [[gcc -Wmissing-include-dirs|-Wmissing-include-dirs]] | Warn about user-specified include directories that do not exist. |
| [[gcc -Wmissing-parameter-type|-Wmissing-parameter-type]] | Warn about function parameters declared without a type specifier in K&R-style functions. |
| [[gcc -Wmissing-prototypes|-Wmissing-prototypes]] | Warn about global functions without prototypes. |
| [[gcc -Wmultichar|-Wmultichar]] | Warn about use of multi-character character constants. |
| [[gcc -Wmultistatement-macros|-Wmultistatement-macros]] | Warn about unsafe macros expanding to multiple statements used as a body of a clause such as if, else, while, switch, or for. |
| [[gcc -Wnarrowing|-Wnarrowing]] | Warn about narrowing conversions within { } that are ill-formed in C++11. |
| [[gcc -Wnested-externs|-Wnested-externs]] | Warn about "extern" declarations not at file scope. |
| [[gcc -Wno-alloc-size-larger-than|-Wno-alloc-size-larger-than]] | Disable Walloc-size-larger-than= warning. Equivalent to Walloc-size-larger-than=<SIZE_MAX> or larger. Same as -Walloc-size-larger-than=. |
| [[gcc -Wno-alloca-larger-than|-Wno-alloca-larger-than]] | Disable Walloca-larger-than= warning. Equivalent to Walloca-larger-than=<SIZE_MAX> or larger. Same as -Walloca-larger-than=. |
| [[gcc -Wno-vla-larger-than|-Wno-vla-larger-than]] | Disable Wvla-larger-than= warning. Equivalent to Wvla-larger-than=<SIZE_MAX> or larger. Same as -Wvla-larger-than=. |
| [[gcc -Wnonnull-compare|-Wnonnull-compare]] | Warn if comparing pointer parameter with nonnull attribute with NULL. |
| [[gcc -Wnonnull|-Wnonnull]] | Warn about NULL being passed to argument slots marked as requiring non-NULL. |
| [[gcc -Wnormalized|-Wnormalized=]] | Warn about non-normalized Unicode strings. |
| [[gcc -Wold-style-declaration|-Wold-style-declaration]] | Warn for obsolescent usage in a declaration. |
| [[gcc -Wold-style-definition|-Wold-style-definition]] | Warn if an old-style parameter definition is used. |
| [[gcc -Wopenacc-parallelism|-Wopenacc-parallelism]] | Warn about potentially suboptimal choices related to OpenACC parallelism. |
| [[gcc -Wopenmp-simd|-Wopenmp-simd]] | Warn if a simd directive is overridden by the vectorizer cost model. |
| [[gcc -Woverlength-strings|-Woverlength-strings]] | Warn if a string is longer than the maximum portable length specified by the standard. |
| [[gcc -Woverride-init-side-effects|-Woverride-init-side-effects]] | Warn about overriding initializers with side effects. |
| [[gcc -Woverride-init|-Woverride-init]] | Warn about overriding initializers without side effects. |
| [[gcc -Wpacked-bitfield-compat|-Wpacked-bitfield-compat]] | Warn about packed bit-fields whose offset changed in GCC 4.4. |
| [[gcc -Wpacked-not-aligned|-Wpacked-not-aligned]] | Warn when fields in a struct with the packed attribute are misaligned. |
| [[gcc -Wparentheses|-Wparentheses]] | Warn about possibly missing parentheses. |
| [[gcc -Wpedantic|-Wpedantic]] | Issue warnings needed for strict compliance to the standard. |
| [[gcc -Wpointer-arith|-Wpointer-arith]] | Warn about function pointer arithmetic. |
| [[gcc -Wpointer-compare|-Wpointer-compare]] | Warn when a pointer is compared with a zero character constant. |
| [[gcc -Wpointer-sign|-Wpointer-sign]] | Warn when a pointer differs in signedness in an assignment. |
| [[gcc -Wpointer-to-int-cast|-Wpointer-to-int-cast]] | Warn when a pointer is cast to an integer of a different size. |
| [[gcc -Wpragmas|-Wpragmas]] | Warn about misuses of pragmas. |
| [[gcc -Wprio-ctor-dtor|-Wprio-ctor-dtor]] | Warn if constructor or destructors with priorities from 0 to 100 are used. |
| [[gcc -Wredundant-decls|-Wredundant-decls]] | Warn about multiple declarations of the same object. |
| [[gcc -Wrestrict|-Wrestrict]] | Warn when an argument passed to a restrict- qualified parameter aliases with another argument. |
| [[gcc -Wreturn-type|-Wreturn-type]] | Warn whenever a function's return type defaults to "int" (C), or about inconsistent return types (C++). |
| [[gcc -Wscalar-storage-order|-Wscalar-storage-order]] | Warn on suspicious constructs involving reverse scalar storage order. |
| [[gcc -Wsequence-point|-Wsequence-point]] | Warn about possible violations of sequence point rules. |
| [[gcc -Wshift-count-negative|-Wshift-count-negative]] | Warn if shift count is negative. |
| [[gcc -Wshift-count-overflow|-Wshift-count-overflow]] | Warn if shift count >= width of type. |
| [[gcc -Wshift-negative-value|-Wshift-negative-value]] | Warn if left shifting a negative value. |
| [[gcc -Wshift-overflow|-Wshift-overflow]] | Warn if left shift of a signed value overflows. Same as -Wshift-overflow=. |
| [[gcc -Wsign-compare|-Wsign-compare]] | Warn about signed-unsigned comparisons. |
| [[gcc -Wsign-conversion|-Wsign-conversion]] | Warn for implicit type conversions between signed and unsigned integers. |
| [[gcc -Wsizeof-array-argument|-Wsizeof-array-argument]] | Warn when sizeof is applied on a parameter declared as an array. |
| [[gcc -Wsizeof-array-div|-Wsizeof-array-div]] | Warn about divisions of two sizeof operators when the first one is applied to an array and the divisor does not equal the size of the array element. |
| [[gcc -Wsizeof-pointer-div|-Wsizeof-pointer-div]] | Warn about suspicious divisions of two sizeof expressions that don't work correctly with pointers. |
| [[gcc -Wsizeof-pointer-memaccess|-Wsizeof-pointer-memaccess]] | Warn about suspicious length parameters to certain string functions if the argument uses sizeof. |
| [[gcc -Wstrict-aliasing|-Wstrict-aliasing=]] | Warn about code which might break strict aliasing rules. |
| [[gcc -Wstrict-flex-arrays|-Wstrict-flex-arrays]] | Warn about inproper usages of flexible array members according to the level of -fstrict-flex- arrays. |
| [[gcc -Wstrict-overflow|-Wstrict-overflow=]] | Warn about optimizations that assume that signed overflow is undefined. |
| [[gcc -Wstrict-prototypes|-Wstrict-prototypes]] | Warn about unprototyped function declarations. |
| [[gcc -Wstring-compare|-Wstring-compare]] | Warn about calls to strcmp and strncmp used in equality expressions that are necessarily true or false due to the length of one and size of the other argument. |
| [[gcc -Wstringop-overflow|-Wstringop-overflow]] | Warn about buffer overflow in string manipulation functions like memcpy and strcpy. Same as -Wstringop-overflow=. |
| [[gcc -Wstringop-overread|-Wstringop-overread]] | Warn about reading past the end of a source array in string manipulation functions like memchr and memcpy. |
| [[gcc -Wstringop-truncation|-Wstringop-truncation]] | Warn about truncation in string manipulation functions like strncat and strncpy. |
| [[gcc -Wsuggest-attribute=format|-Wsuggest-attribute=format]] | Warn about functions which might be candidates for format attributes. |
| [[gcc -Wswitch-bool|-Wswitch-bool]] | Warn about switches with boolean controlling expression. |
| [[gcc -Wswitch-default|-Wswitch-default]] | Warn about enumerated switches missing a "default:" statement. |
| [[gcc -Wswitch-enum|-Wswitch-enum]] | Warn about all enumerated switches missing a specific case. |
| [[gcc -Wswitch-outside-range|-Wswitch-outside-range]] | Warn about switch values that are outside of the switch's type range. |
| [[gcc -Wswitch|-Wswitch]] | Warn about enumerated switches, with no default, missing a case. |
| [[gcc -Wsync-nand|-Wsync-nand]] | Warn when __sync_fetch_and_nand and __sync_nand_and_fetch built-in functions are used. |
| [[gcc -Wsystem-headers|-Wsystem-headers]] | Do not suppress warnings from system headers. |
| [[gcc -Wtautological-compare|-Wtautological-compare]] | Warn if a comparison always evaluates to true or false. |
| [[gcc -Wtraditional-conversion|-Wtraditional-conversion]] | Warn of prototypes causing type conversions different from what would happen in the absence of prototype. |
| [[gcc -Wtraditional|-Wtraditional]] | Warn about features not present in traditional C. |
| [[gcc -Wtrigraphs|-Wtrigraphs]] | Warn if trigraphs are encountered that might affect the meaning of the program. |
| [[gcc -Wundef|-Wundef]] | Warn if an undefined macro is used in an #if directive. |
| [[gcc -Wunicode|-Wunicode]] | Warn about invalid forms of delimited or named escape sequences. |
| [[gcc -Wuninitialized|-Wuninitialized]] | Warn about uninitialized automatic variables. |
| [[gcc -Wunknown-pragmas|-Wunknown-pragmas]] | Warn about unrecognized pragmas. |
| [[gcc -Wunsuffixed-float-constants|-Wunsuffixed-float-constants]] | Warn about unsuffixed float constants. |
| [[gcc -Wunused-const-variable|-Wunused-const-variable]] | Warn when a const variable is unused. Same as -Wunused-const-variable=. |
| [[gcc -Wunused-local-typedefs|-Wunused-local-typedefs]] | Warn when typedefs locally defined in a function are not used. |
| [[gcc -Wunused-macros|-Wunused-macros]] | Warn about macros defined in the main file that are not used. |
| [[gcc -Wunused-result|-Wunused-result]] | Warn if a caller of a function, marked with attribute warn_unused_result, does not use its return value. |
| [[gcc -Wunused-variable|-Wunused-variable]] | Warn when a variable is unused. |
| [[gcc -Wunused|-Wunused]] | Enable all -Wunused- warnings. |
| [[gcc -Wvarargs|-Wvarargs]] | Warn about questionable usage of the macros used to retrieve variable arguments. |
| [[gcc -Wvariadic-macros|-Wvariadic-macros]] | Warn about using variadic macros. |
| [[gcc -Wvla-larger-than|-Wvla-larger-than=]] | Warn on unbounded uses of variable-length arrays, and on bounded uses of variable-length arrays whose bound can be larger than <number> bytes. |
| [[gcc -Wvla-parameter|-Wvla-parameter]] | Warn about mismatched declarations of VLA parameters. |
| [[gcc -Wvla|-Wvla]] | Warn if a variable length array is used. |
| [[gcc -Wvolatile-register-var|-Wvolatile-register-var]] | Warn when a register variable is declared volatile. |
| [[gcc -Wxor-used-as-pow|-Wxor-used-as-pow]] | Warn about xor operators where it appears the user meant exponentiation. |
| [[gcc -Wzero-length-bounds|-Wzero-length-bounds]] | Warn about accesses to interior zero-length array members. |

## Related
- [[GCC]]
- [[Compiler Flags]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
