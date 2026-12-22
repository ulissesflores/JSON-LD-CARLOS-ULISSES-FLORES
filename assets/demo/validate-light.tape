# Records the check of the graph and the README tests. Run from the repository root: vhs assets/demo/validate-light.tape
Output assets/demo/validate-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 420
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 -I scripts/validate.py" Sleep 500ms Enter
Sleep 3s
Type "python3 -I -m unittest discover -s tests_readme 2>&1 | grep -E '^(Ran|OK|FAILED)'" Sleep 500ms Enter
Sleep 5s
