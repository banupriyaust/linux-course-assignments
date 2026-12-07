# Linux Course: Weekly Assignments

Weekly exercises from the Linux course at Arcada UAS (Master's in Machine Intelligence & Data Science).
Course material: [arcada-uas/BDA-Spec-Requirements](https://github.com/arcada-uas/BDA-Spec-Requirements)

Each week has its own folder with the exercise files, the commands used and short notes.
A small Python tool keeps the folders consistent and the table below up to date.

## Weeks
<!-- WEEK-INDEX:START -->
| Week | Topic | Folder |
|---|---|---|
| 1 | Introduction to Linux | [week01-intro-to-linux](weeks/week01-intro-to-linux/) |
<!-- WEEK-INDEX:END -->

## Repository layout
```
weeks/
  week01-intro-to-linux/
    README.md                       topics, exercise list, command reference
    exercise2-tar-curl-rsync/
    exercise3-bash-profile/
    exercise4-learning-experience/
src/assignments/                    helper tool (Python 3.9+, standard library only)
tests/                              pytest tests for the helper
```

## Adding a new week
```bash
pip install -e ".[dev]"                          # once
python -m assignments new 2 "Shell scripting"    # creates weeks/week02-shell-scripting/ and updates this table
# add your files, fill in the week README, then:
python -m assignments index                      # refresh the table if you renamed anything
git add . && git commit -m "Week 2: shell scripting" && git push
```

Other commands:
```bash
python -m assignments list     # show every week and its files
pytest                         # run the tests
```

## Author
Banupriya Selvaraj ([banupriyaust](https://github.com/banupriyaust))
