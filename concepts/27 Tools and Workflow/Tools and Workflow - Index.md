---
tags: [index, tools]
status: index
gen: 0410f6489a14
---
# Tools and Workflow - Index

The tools you work in every day: version control, editors, build and CI.

## Version control
- [[Version Control]]: Recording every change to the code so you can go back, compare and collaborate
- [[Git]]: The distributed version-control system the course uses
- [[Repository]]: A project's files plus their full history
- [[Commit]]: A saved snapshot of changes with a message
- [[Commit Message]]: A short summary of what changed and why
- [[Staging Area]]: Where you collect changes (git add) before committing them
- [[Branch (git)]]: An independent line of development
- [[Merge (git)]]: Combining the changes from two branches
- [[Merge Conflict]]: Two branches changed the same lines; you choose the final version and commit it
- [[Rebase]]: Replaying commits on top of another branch for a linear history
- [[Remote (git)]]: A copy of the repository on a server like GitHub
- [[Push and Pull]]: Sending your commits to a remote and fetching theirs
- [[Fork]]: Your own server-side copy of someone else's repository
- [[Pull Request]]: A request to merge a branch, with review and discussion
- [[gitignore]]: A file listing paths git should not track, like build outputs
- [[git bisect]]: Binary-searching history to find the commit that introduced a bug
- [[Tag (git)]]: A name for a specific commit, usually a release version
- [[Git Submodule]]: A repository nested inside another at a fixed commit
- [[Git LFS]]: Large File Storage: keeps big binaries out of the main git history

## Environment
- [[IDE]]: Integrated development environment: editor, build and debugger in one (STM32CubeIDE)
- [[VS Code]]: A popular editor; with extensions it can build and debug STM32 projects
- [[Eclipse]]: The IDE platform STM32CubeIDE is built on
- [[MSYS2]]: A Windows environment providing GCC and Unix tools; used for the course's desktop C exercises
- [[Command Line]]: Typing commands in a shell instead of clicking
- [[Shell]]: The program that runs your commands: bash, PowerShell, cmd
- [[Environment Variable]]: A named setting in the shell environment, like PATH
- [[PATH]]: The list of folders the shell searches for programs
- [[Python for Firmware Tools]]: Python scripts for test fixtures, serial logging, code generation and data analysis

## Process
- [[Continuous Integration]]: Automatically building and testing every push (GitHub Actions)
- [[Code Formatter]]: A tool that formats code consistently (clang-format)
- [[Linter]]: A tool that flags suspicious or non-standard code
- [[Documentation]]: READMEs, comments and design notes explaining how and why
- [[Design Review]]: Reviewing a design before building it
- [[Issue Tracker]]: A list of bugs and tasks (GitHub Issues, Jira)
- [[Release Process]]: The steps to build, test, tag and publish a firmware version
- [[Anki]]: Spaced-repetition flashcard app; the course's flashcards live in flashcards/
- [[Spaced Repetition]]: Reviewing material at growing intervals so it moves into long-term memory
- [[Obsidian]]: A markdown note app where wiki-links connect notes into a graph

## Related
- [[Firmware - Map]]
