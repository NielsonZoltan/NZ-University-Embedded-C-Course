---
tags: [reference, index, ld-option]
status: stub
gen: ccedff1a6eb9
---
# Linker Options Index

Options for the GNU linker `ld`. From gcc, pass them with `-Wl,`.

| Option | What it does |
|---|---|
| [[ld -- no- fix-arm1176|--[no-]fix-arm1176]] | Disable/enable ARM1176 BLX immediate erratum fix |
| [[ld -- no- fix-cortex-a8|--[no-]fix-cortex-a8]] | Disable/enable Cortex-A8 Thumb-2 branch erratum fix |
| [[ld --accept-unknown-input-arch|--accept-unknown-input-arch]] | Accept input files whose architecture cannot be determined |
| [[ld --allow-multiple-definition|--allow-multiple-definition]] | Allow multiple definitions |
| [[ld --allow-shlib-undefined|--allow-shlib-undefined]] | Allow unresolved references in shared libraries |
| [[ld --architecture|--architecture]] | Set architecture |
| [[ld --as-needed|--as-needed]] | Only set DT_NEEDED for following dynamic libs if used |
| [[ld --audit|--audit]] | Specify a library to use for auditing |
| [[ld --be8|--be8]] | Output BE8 format image |
| [[ld --build-id|--build-id[]] | Generate build ID note |
| [[ld --check-sections|--check-sections]] | Check section addresses for overlaps (default) |
| [[ld --cmse-implib|--cmse-implib]] | Make import library to be a secure gateway import library as per ARMv8-M Security Extensions |
| [[ld --compress-debug-sections|--compress-debug-sections]] | Default: none |
| [[ld --copy-dt-needed-entries|--copy-dt-needed-entries]] | Copy DT_NEEDED links mentioned inside DSOs that follow |
| [[ld --cref|--cref]] | Output cross reference table |
| [[ld --ctf-share-types|--ctf-share-types]] | How to share CTF types between translation units. <method> is: share-unconflicted (default), share-duplicated |
| [[ld --ctf-variables|--ctf-variables]] | Emit names and types of static variables in CTF |
| [[ld --default-imported-symver|--default-imported-symver]] | Create default symbol version for imported symbols |
| [[ld --default-script|--default-script]] | Read default linker script |
| [[ld --default-symver|--default-symver]] | Create default symbol version |
| [[ld --defsym|--defsym]] | Define a symbol |
| [[ld --demangle|--demangle]] | Demangle symbol names [using STYLE] |
| [[ld --dependency-file|--dependency-file]] | Write dependency file |
| [[ld --disable-linker-version|--disable-linker-version]] | Disable the LINKER_VERSION linker script directive |
| [[ld --disable-multiple-abs-defs|--disable-multiple-abs-defs]] | Do not allow multiple definitions with symbols included in filename invoked by -R or --just-symbols |
| [[ld --disable-new-dtags|--disable-new-dtags]] | Disable new dynamic tags |
| [[ld --discard-all|--discard-all]] | Discard all local symbols |
| [[ld --discard-locals|--discard-locals]] | Discard temporary local symbols (default) |
| [[ld --discard-none|--discard-none]] | Don't discard any local symbols |
| [[ld --dynamic-list-cpp-new|--dynamic-list-cpp-new]] | Use C++ operator new/delete dynamic list |
| [[ld --dynamic-list-cpp-typeinfo|--dynamic-list-cpp-typeinfo]] | Use C++ typeinfo dynamic list |
| [[ld --dynamic-list-data|--dynamic-list-data]] | Add data symbols to dynamic list |
| [[ld --dynamic-list|--dynamic-list]] | Read dynamic list |
| [[ld --eh-frame-hdr|--eh-frame-hdr]] | Create .eh_frame_hdr section |
| [[ld --embedded-relocs|--embedded-relocs]] | Generate embedded relocs |
| [[ld --emit-relocs|--emit-relocs]] | Generate relocations in final output |
| [[ld --enable-linker-version|--enable-linker-version]] | Enable the LINKER_VERSION linker script directive |
| [[ld --enable-new-dtags|--enable-new-dtags]] | Enable new dynamic tags |
| [[ld --enable-non-contiguous-regions-warnings|--enable-non-contiguous-regions-warnings]] | Enable warnings when --enable-non-contiguous-regions may cause unexpected behaviour |
| [[ld --enable-non-contiguous-regions|--enable-non-contiguous-regions]] | Enable support of non-contiguous memory regions |
| [[ld --end-group|--end-group]] | End a group |
| [[ld --error-execstack|--error-execstack]] | Turn warnings about executable stacks into errors |
| [[ld --error-handling-script|--error-handling-script]] | SCRIPT Provide a script to help with undefined symbol errors |
| [[ld --error-rwx-segments|--error-rwx-segments]] | Turn warnings about loadable RWX segments into errors |
| [[ld --error-unresolved-symbols|--error-unresolved-symbols]] | Report unresolved symbols as errors |
| [[ld --exclude-libs|--exclude-libs]] | Make all symbols in LIBS hidden |
| [[ld --export-dynamic-symbol-list|--export-dynamic-symbol-list]] | FILE Read export dynamic symbol list |
| [[ld --export-dynamic-symbol|--export-dynamic-symbol]] | SYMBOL Export the specified symbol |
| [[ld --export-dynamic|--export-dynamic]] | Export all dynamic symbols |
| [[ld --fatal-warnings|--fatal-warnings]] | Treat warnings as errors |
| [[ld --filter|--filter]] | Filter for shared object symbol table |
| [[ld --fix-stm32l4xx-629360|--fix-stm32l4xx-629360]] | Specify how to fix STM32L4XX 629360 erratum |
| [[ld --fix-v4bx-interworking|--fix-v4bx-interworking]] | Rewrite BX rn branch to ARMv4 interworking veneer |
| [[ld --fix-v4bx|--fix-v4bx]] | Rewrite BX rn as MOV pc, rn for ARMv4 |
| [[ld --force-exe-suffix|--force-exe-suffix]] | Force generation of file with .exe suffix |
| [[ld --force-group-allocation|--force-group-allocation]] | Force group members out of groups |
| [[ld --format|--format]] | Specify target for following input files |
| [[ld --gc-keep-exported|--gc-keep-exported]] | Keep exported symbols when removing unused sections |
| [[ld --gc-sections|--gc-sections]] | Remove unused sections (on some targets) |
| [[ld --gpsize|--gpsize]] | Small data size (if no size, same as --shared) |
| [[ld --hash-size|--hash-size]] | Set default hash table size close to <NUMBER> |
| [[ld --hash-style|--hash-style]] | Set hash style to sysv/gnu/both. Default: sysv |
| [[ld --help|--help]] | Print option help |
| [[ld --ignore-unresolved-symbol|--ignore-unresolved-symbol]] | SYMBOL Unresolved SYMBOL will not cause an error or warning |
| [[ld --in-implib|--in-implib]] | Import library whose symbols address must remain stable |
| [[ld --just-symbols|--just-symbols]] | Just link symbols (if directory, same as --rpath) |
| [[ld --long-plt|--long-plt]] | Generate long .plt entries to handle large .plt/.got displacements |
| [[ld --map-whole-files|--map-whole-files]] | Ignored for gold option compatibility |
| [[ld --max-cache-size|--max-cache-size]] | Set the maximum cache size to SIZE bytes |
| [[ld --mri-script|--mri-script]] | Read MRI format linker script |
| [[ld --nmagic|--nmagic]] | Do not page align data |
| [[ld --no-accept-unknown-input-arch|--no-accept-unknown-input-arch]] | Reject input files whose architecture is unknown |
| [[ld --no-allow-shlib-undefined|--no-allow-shlib-undefined]] | Do not allow unresolved references in shared libs |
| [[ld --no-as-needed|--no-as-needed]] | Always set DT_NEEDED for dynamic libraries mentioned on the command line |
| [[ld --no-check-sections|--no-check-sections]] | Do not check section addresses for overlaps |
| [[ld --no-copy-dt-needed-entries|--no-copy-dt-needed-entries]] | Do not copy DT_NEEDED links mentioned inside DSOs that follow |
| [[ld --no-ctf-variables|--no-ctf-variables]] | Do not emit names and types of static variables in CTF |
| [[ld --no-define-common|--no-define-common]] | Do not define Common storage |
| [[ld --no-demangle|--no-demangle]] | Do not demangle symbol names |
| [[ld --no-dynamic-linker|--no-dynamic-linker]] | Produce an executable with no program interpreter header |
| [[ld --no-eh-frame-hdr|--no-eh-frame-hdr]] | Do not create .eh_frame_hdr section |
| [[ld --no-enum-size-warning|--no-enum-size-warning]] | Don't warn about objects with incompatible enum sizes |
| [[ld --no-error-execstack|--no-error-execstack]] | Do not turn warnings about executable stacks into errors |
| [[ld --no-error-rwx-segments|--no-error-rwx-segments]] | Do not turn warnings about loadable RWX segments into errors |
| [[ld --no-export-dynamic|--no-export-dynamic]] | Undo the effect of --export-dynamic |
| [[ld --no-fatal-warnings|--no-fatal-warnings]] | Do not treat warnings as errors (default) |
| [[ld --no-gc-sections|--no-gc-sections]] | Don't remove unused sections (default) |
| [[ld --no-keep-memory|--no-keep-memory]] | Use less memory and more disk I/O |
| [[ld --no-map-whole-files|--no-map-whole-files]] | Ignored for gold option compatibility |
| [[ld --no-merge-exidx-entries|--no-merge-exidx-entries]] | Disable merging exidx entries |
| [[ld --no-omagic|--no-omagic]] | Page align data, make text readonly |
| [[ld --no-print-map-discarded|--no-print-map-discarded]] | Do not show discarded sections in map file output |
| [[ld --no-print-map-locals|--no-print-map-locals]] | Do not show local symbols in map file output (default) |
| [[ld --no-relax|--no-relax]] | Do not use relaxation techniques to reduce code size |
| [[ld --no-strip-discarded|--no-strip-discarded]] | Do not strip symbols in discarded sections |
| [[ld --no-undefined-version|--no-undefined-version]] | Disallow undefined version |
| [[ld --no-undefined|--no-undefined]] | Do not allow unresolved references in object files |
| [[ld --no-warn-execstack|--no-warn-execstack]] | Do not generate a warning if creating an executable stack |
| [[ld --no-warn-mismatch|--no-warn-mismatch]] | Don't warn about mismatched input files |
| [[ld --no-warn-rwx-segments|--no-warn-rwx-segments]] | Do not generate a warning if a LOAD segments has RWX permissions |
| [[ld --no-warn-search-mismatch|--no-warn-search-mismatch]] | Don't warn on finding an incompatible library |
| [[ld --no-warnings|--no-warnings]] | Do not display any warning or error messages |
| [[ld --no-wchar-size-warning|--no-wchar-size-warning]] | Don't warn about objects with incompatible wchar_t sizes |
| [[ld --no-whole-archive|--no-whole-archive]] | Turn off --whole-archive |
| [[ld --noinhibit-exec|--noinhibit-exec]] | Create an output file even if errors occur |
| [[ld --oformat|--oformat]] | Specify target of output file |
| [[ld --omagic|--omagic]] | Do not page align data, do not make text readonly |
| [[ld --orphan-handling|--orphan-handling]] | Control how orphan sections are handled. |
| [[ld --out-implib|--out-implib]] | Generate import library |
| [[ld --output|--output]] | Set output file name |
| [[ld --package-metadata|--package-metadata[]] | Generate package metadata note |
| [[ld --pic-executable|--pic-executable]] | Create a position independent executable |
| [[ld --pic-veneer|--pic-veneer]] | Always generate PIC interworking veneers |
| [[ld --pop-state|--pop-state]] | Pop state of flags governing input file handling |
| [[ld --print-map-discarded|--print-map-discarded]] | Show discarded sections in map file output (default) |
| [[ld --print-map-locals|--print-map-locals]] | Show local symbols in map file output |
| [[ld --print-map|--print-map]] | Print map file on standard output |
| [[ld --print-memory-usage|--print-memory-usage]] | Report target memory usage |
| [[ld --print-output-format|--print-output-format]] | Print default output format |
| [[ld --print-sysroot|--print-sysroot]] | Print current sysroot |
| [[ld --push-state|--push-state]] | Push state of flags governing input file handling |
| [[ld --reduce-memory-overheads|--reduce-memory-overheads]] | Reduce memory overheads, possibly taking much longer |
| [[ld --relax|--relax]] | Reduce code size by using target specific optimizations |
| [[ld --relocatable|--relocatable]] | Generate relocatable output |
| [[ld --remap-inputs-file|--remap-inputs-file]] | Provide a FILE containing input remapings |
| [[ld --remap-inputs|--remap-inputs]] | PATTERN=FILE Remap input files matching PATTERN to FILE |
| [[ld --require-defined|--require-defined]] | Require SYMBOL be defined in the final output |
| [[ld --retain-symbols-file|--retain-symbols-file]] | Keep only symbols listed in FILE |
| [[ld --script|--script]] | Read linker script |
| [[ld --section-start|--section-start]] | SECTION=ADDRESS Set address of named section |
| [[ld --sort-common|--sort-common]] | Sort common symbols by alignment [in specified order] |
| [[ld --sort-section|--sort-section]] | Sort sections by name or maximum alignment |
| [[ld --spare-dynamic-tags|--spare-dynamic-tags]] | How many tags to reserve in .dynamic section |
| [[ld --split-by-file|--split-by-file]] | Split output sections every SIZE octets |
| [[ld --split-by-reloc|--split-by-reloc]] | Split output sections every COUNT relocs |
| [[ld --start-group|--start-group]] | Start a group |
| [[ld --stats|--stats]] | Print memory usage statistics |
| [[ld --strip-all|--strip-all]] | Strip all symbols |
| [[ld --strip-debug|--strip-debug]] | Strip debugging symbols |
| [[ld --strip-discarded|--strip-discarded]] | Strip symbols in discarded sections |
| [[ld --stub-group-size|--stub-group-size]] | Maximum size of a group of input sections that can be handled by one stub section. A negative value locates all stubs after their branches (with a group size of -N), while a positive value allows two groups of input sections, one before, and one after each stub section. Values of +/-1 indicate the linker should choose suitable defaults. |
| [[ld --sysroot|--sysroot]] | Override the default sysroot location |
| [[ld --target-help|--target-help]] | Display target specific options |
| [[ld --target1-abs|--target1-abs]] | Interpret R_ARM_TARGET1 as R_ARM_ABS32 |
| [[ld --target1-rel|--target1-rel]] | Interpret R_ARM_TARGET1 as R_ARM_REL32 |
| [[ld --target2|--target2]] | Specify definition of R_ARM_TARGET2 |
| [[ld --task-link|--task-link]] | Do task level linking |
| [[ld --thumb-entry|--thumb-entry]] | Set the entry point to be Thumb symbol <sym> |
| [[ld --trace|--trace]] | Trace file opens |
| [[ld --traditional-format|--traditional-format]] | Use same format as native linker |
| [[ld --undefined-version|--undefined-version]] | Allow undefined version |
| [[ld --unique|--unique]] | Don't merge input [SECTION \| orphan] sections |
| [[ld --unresolved-symbols|--unresolved-symbols]] | How to handle unresolved symbols. <method> is: ignore-all, report-all, ignore-in-object-files, ignore-in-shared-libs |
| [[ld --use-blx|--use-blx]] | Enable use of BLX instructions |
| [[ld --verbose|--verbose]] | Output lots of information during link |
| [[ld --version-exports-section|--version-exports-section]] | SYMBOL Take export symbols list from .exports, using SYMBOL as the version. |
| [[ld --version-script|--version-script]] | Read version information script |
| [[ld --version|--version]] | Print version information |
| [[ld --vfp11-denorm-fix|--vfp11-denorm-fix]] | Specify how to fix VFP11 denorm erratum |
| [[ld --warn-alternate-em|--warn-alternate-em]] | Warn if an object has alternate ELF machine code |
| [[ld --warn-common|--warn-common]] | Warn about duplicate common symbols |
| [[ld --warn-constructors|--warn-constructors]] | Warn if global constructors/destructors are seen |
| [[ld --warn-execstack-objects|--warn-execstack-objects]] | Generate a warning if an object file requests an executable stack |
| [[ld --warn-execstack|--warn-execstack]] | Generate a warning if creating an executable stack (default) |
| [[ld --warn-multiple-gp|--warn-multiple-gp]] | Warn if the multiple GP values are used |
| [[ld --warn-once|--warn-once]] | Warn only once per undefined symbol |
| [[ld --warn-rwx-segments|--warn-rwx-segments]] | Generate a warning if a LOAD segment has RWX permissions (default) |
| [[ld --warn-section-align|--warn-section-align]] | Warn if start of section changes due to alignment |
| [[ld --warn-textrel|--warn-textrel]] | Warn if output has DT_TEXTREL |
| [[ld --warn-unresolved-symbols|--warn-unresolved-symbols]] | Report unresolved symbols as warnings |
| [[ld --whole-archive|--whole-archive]] | Include all objects from following archives |
| [[ld --wrap|--wrap]] | Use wrapper functions for SYMBOL |
| [[ld -Bdynamic|-Bdynamic]] | Link against shared libraries |
| [[ld -Bgroup|-Bgroup]] | Selects group name lookup rules for DSO |
| [[ld -Bno-symbolic|-Bno-symbolic]] | Don't bind global references locally |
| [[ld -Bstatic|-Bstatic]] | Do not link against shared libraries |
| [[ld -Bsymbolic-functions|-Bsymbolic-functions]] | Bind global function references locally |
| [[ld -Bsymbolic|-Bsymbolic]] | Bind global references locally |
| [[ld -EB|-EB]] | Link big-endian objects |
| [[ld -EL|-EL]] | Link little-endian objects |
| [[ld -I|-I]] | PROGRAM, --dynamic-linker PROGRAM Set PROGRAM as the dynamic linker to use |
| [[ld -Map|-Map]] | Write a linker map to FILE or DIR/<outputname>.map |
| [[ld -O|-O]] | Optimize output file |
| [[ld -P|-P]] | AUDITLIB, --depaudit=AUDITLIB Specify a library to use for auditing dependencies |
| [[ld -Qy|-Qy]] | Ignored for SVR4 compatibility |
| [[ld -Tbss|-Tbss]] | Set address of .bss section |
| [[ld -Tdata|-Tdata]] | Set address of .data section |
| [[ld -Tldata-segment|-Tldata-segment]] | Set address of ldata segment |
| [[ld -Trodata-segment|-Trodata-segment]] | Set address of rodata segment |
| [[ld -Ttext-segment|-Ttext-segment]] | Set address of text segment |
| [[ld -Ttext|-Ttext]] | Set address of .text section |
| [[ld -Ur|-Ur]] | Build global constructor/destructor tables |
| [[ld -V|-V]] | Print version and emulation information |
| [[ld -assert|-assert]] | Ignored for SunOS compatibility |
| [[ld -a|-a]] | Shared library control for HP/UX compatibility |
| [[ld -d|-d]] | Force common symbols to be defined |
| [[ld -e|-e]] | ADDRESS, --entry ADDRESS Set start address |
| [[ld -fini|-fini]] | Call SYMBOL at unload-time |
| [[ld -flto-partition|-flto-partition]] | Ignored for GCC LTO option compatibility |
| [[ld -flto|-flto]] | Ignored for GCC LTO option compatibility |
| [[ld -fuse-ld|-fuse-ld]] | Ignored for GCC linker option compatibility |
| [[ld -f|-f]] | SHLIB, --auxiliary SHLIB Auxiliary filter for shared object symbol table |
| [[ld -g|-g]] | Ignored |
| [[ld -h|-h]] | FILENAME, -soname FILENAME Set internal name of shared library |
| [[ld -init|-init]] | Call SYMBOL at load-time |
| [[ld -l|-l]] | LIBNAME, --library LIBNAME Search for library LIBNAME |
| [[ld -m|-m]] | Set emulation |
| [[ld -no-pie|-no-pie]] | Create a position dependent executable (default) |
| [[ld -nostdlib|-nostdlib]] | Only use library directories specified on the command line |
| [[ld -plugin-opt|-plugin-opt]] | Send arg to last-loaded plugin |
| [[ld -plugin|-plugin]] | Load named plugin |
| [[ld -qmagic|-qmagic]] | Ignored for Linux compatibility |
| [[ld -rpath-link|-rpath-link]] | Set link time shared library search path |
| [[ld -rpath|-rpath]] | Set runtime shared library search path |
| [[ld -shared|-shared]] | Create a shared library |
| [[ld -u|-u]] | SYMBOL, --undefined SYMBOL Start with undefined reference to SYMBOL |
| [[ld -y|-y]] | SYMBOL, --trace-symbol SYMBOL Trace mentions of SYMBOL |
| [[ld -z combreloc|-z combreloc]] | Merge dynamic relocs into one section and sort |
| [[ld -z common-page-size=SIZE|-z common-page-size=SIZE]] | Set common page size to SIZE |
| [[ld -z common|-z common]] | Generate common symbols with STT_COMMON type |
| [[ld -z defs|-z defs]] | Report unresolved symbols in object files |
| [[ld -z execstack|-z execstack]] | Mark executable as requiring executable stack |
| [[ld -z globalaudit|-z globalaudit]] | Mark executable requiring global auditing |
| [[ld -z global|-z global]] | Make symbols in DSO available for subsequently loaded objects |
| [[ld -z initfirst|-z initfirst]] | Mark DSO to be initialized first at runtime |
| [[ld -z interpose|-z interpose]] | Mark object to interpose all DSOs but executable |
| [[ld -z lazy|-z lazy]] | Mark object lazy runtime binding (default) |
| [[ld -z loadfltr|-z loadfltr]] | Mark object requiring immediate process |
| [[ld -z max-page-size=SIZE|-z max-page-size=SIZE]] | Set maximum page size to SIZE |
| [[ld -z muldefs|-z muldefs]] | Allow multiple definitions |
| [[ld -z nocombreloc|-z nocombreloc]] | Don't merge dynamic relocs into one section |
| [[ld -z nocommon|-z nocommon]] | Generate common symbols with STT_OBJECT type |
| [[ld -z nocopyreloc|-z nocopyreloc]] | Don't create copy relocs |
| [[ld -z nodefaultlib|-z nodefaultlib]] | Mark object not to use default search paths |
| [[ld -z nodelete|-z nodelete]] | Mark DSO non-deletable at runtime |
| [[ld -z nodlopen|-z nodlopen]] | Mark DSO not available to dlopen |
| [[ld -z nodump|-z nodump]] | Mark DSO not available to dldump |
| [[ld -z noexecstack|-z noexecstack]] | Mark executable as not requiring executable stack |
| [[ld -z norelro|-z norelro]] | Don't create RELRO program header (default) |
| [[ld -z nosectionheader|-z nosectionheader]] | Do not generate section header |
| [[ld -z noseparate-code|-z noseparate-code]] | Don't create separate code program header (default) |
| [[ld -z nostart-stop-gc|-z nostart-stop-gc]] | Don't garbage collect __start/__stop (default) |
| [[ld -z notext|-z notext]] | Don't treat DT_TEXTREL in output as error (default) |
| [[ld -z nounique-symbol|-z nounique-symbol]] | Keep duplicated local symbol names (default) |
| [[ld -z nounique|-z nounique]] | Don't mark DSO as a loadable at most once |
| [[ld -z now|-z now]] | Mark object non-lazy runtime binding |
| [[ld -z origin|-z origin]] | Mark object requiring immediate $ORIGIN processing at runtime |
| [[ld -z relro|-z relro]] | Create RELRO program header |
| [[ld -z sectionheader|-z sectionheader]] | Generate section header (default) |
| [[ld -z separate-code|-z separate-code]] | Create separate code program header |
| [[ld -z stack-size=SIZE|-z stack-size=SIZE]] | Set size of stack segment |
| [[ld -z start-stop-gc|-z start-stop-gc]] | Enable garbage collection on __start/__stop |
| [[ld -z start-stop-visibility=V|-z start-stop-visibility=V]] | Set visibility of built-in __start/__stop symbols to DEFAULT, PROTECTED, HIDDEN or INTERNAL |
| [[ld -z textoff|-z textoff]] | Don't treat DT_TEXTREL in output as error (default) |
| [[ld -z text|-z text]] | Treat DT_TEXTREL in output as error |
| [[ld -z undefs|-z undefs]] | Ignore unresolved symbols in object files |
| [[ld -z unique-symbol|-z unique-symbol]] | Avoid duplicated local symbol names |
| [[ld -z unique|-z unique]] | Mark DSO to be loaded at most once by default, and only in the main namespace |

## Related
- [[Linker]]
- [[Linker Script]]

## My notes


## Sources
- `arm-none-eabi-ld --help` output (GNU Binutils, GNU Tools for STM32); GNU ld manual
