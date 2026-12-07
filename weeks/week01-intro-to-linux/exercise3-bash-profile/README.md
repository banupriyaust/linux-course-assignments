# Exercise 3: .bash_profile

## Task
Modify `.bash_profile` so that on every login it:
1. appends the output of `date` to `my_logins.txt`
2. changes the mode of that file so everyone can read, write and execute it
3. appends the output of `finger` to `who_was_at_xena.txt`
4. empties `.bash_history` without deleting it

## Solution
See [bash_profile](bash_profile). On the server it is saved as `~/.bash_profile`.

```bash
date >> ~/my_logins.txt
chmod 777 ~/my_logins.txt
finger >> ~/who_was_at_xena.txt
: > ~/.bash_history
```

## Testing
```bash
bash ~/.bash_profile
cat ~/my_logins.txt
ls -l ~/my_logins.txt          # should show -rwxrwxrwx
tail ~/who_was_at_xena.txt
wc -c ~/.bash_history          # 0 bytes, file still exists
```

## Notes
- `>>` appends, `>` overwrites. `date | cat >> file` gives the same result as `date >> file`; the pipe is not needed.
- `: > file` and `truncate -s 0 file` empty a file completely. `echo "" > file` leaves one empty line behind.
- Bash writes the session's commands to `.bash_history` when you log out, so the file only stays empty if history is cleared at the end of the session too (`history -c` before `exit`).

[terminal_output.txt](terminal_output.txt) is the first version of the script, taken from the server.
