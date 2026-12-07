# Week 1: Introduction to Linux

Course material: Introduction to Linux, Rene Herrmann (Arcada UAS, 2025).
Exercises were done on the course server `xena.sit.fi`, logged in over SSH with PuTTY.

## Topics covered
- Getting help: `help`, `info`, `man`
- Moving around the directory tree: `pwd`, `ls`, `cd`
- Directories and permissions: `mkdir`, `ls -l`, `ls -al`, `chmod`
- Users and processes: `finger`, `top`, `ps`, `kill`
- Working with files: `echo`, `cat`, `less`, `>`, `>>`, pipes `|`
- `.bash_profile` and `.bash_history`, `head`, `tail`, `nano`
- Copying and removing: `cp`, `mv`, `rm -r`
- Remote access: `ssh`, `scp`
- Disk usage: `df`, `du`
- Compression: `gzip`, `gunzip`
- Searching: `find`, `grep`

## Exercises
| Exercise | Task | Folder |
|---|---|---|
| 1 | Shared file ownership with `chown` (needs superuser rights, not possible on xena) | skipped |
| 2 | Three slides on `tar`, `curl` and `rsync` | [exercise2-tar-curl-rsync](exercise2-tar-curl-rsync/) |
| 3 | Login script in `.bash_profile` | [exercise3-bash-profile](exercise3-bash-profile/) |
| 4 | Five sentences on the learning experience | [exercise4-learning-experience](exercise4-learning-experience/) |

## Short command reference
```bash
pwd                      # where am I
ls -al                   # list everything, including hidden files, with permissions
mkdir check              # make a directory
chmod 700 check          # owner rwx, group and others nothing
echo "my school" > file_c.txt
echo "job" >> file_c.txt # >> appends, > overwrites
finger | cat >> active.txt
ps                       # my processes and their IDs
kill -9 <pid>            # stop one of my processes
du -sh ~                 # size of my home directory
gzip file.txt            # -> file.txt.gz
grep -n "pattern" file   # search inside a file
```
