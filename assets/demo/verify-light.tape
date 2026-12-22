# Records the full run: gate, tests, seal. Run from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 320
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 -I run_all.py 2>&1 | grep -E '^(===|[0-9]+ passed|proveniencia|run_all)'" Sleep 500ms Enter
Sleep 6s
