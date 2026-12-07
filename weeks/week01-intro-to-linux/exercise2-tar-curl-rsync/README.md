# Exercise 2: tar, curl and rsync

Slides: [Linux_Week1_Exercise2.pptx](Linux_Week1_Exercise2.pptx)

## tar
Creates and extracts archives (`.tar`, `.tar.gz`, `.tgz`).

```bash
tar -cvf week1.tar check/           # create an archive from a folder
tar -czvf week1.tar.gz check/       # same, compressed with gzip
tar -tvf week1.tar.gz               # list contents without extracting
tar -xzvf week1.tar.gz              # extract
tar -xzvf week1.tar.gz -C /tmp/out  # extract into another folder
```
`c` create, `x` extract, `t` list, `z` gzip, `v` verbose, `f` archive file name.

## curl
Transfers data to or from a URL from the command line.

```bash
curl https://example.com                 # print the page to the terminal
curl -o page.html https://example.com    # save to a chosen file name
curl -O https://example.com/file.zip     # save with the remote file name
curl -I https://example.com              # headers only
curl -L http://example.com               # follow redirects
```

## rsync
Copies and synchronises files, sending only what has changed.

```bash
rsync -av check/ backup/                       # local copy, keeps permissions and times
rsync -av --delete check/ backup/              # also remove files deleted from the source
rsync -avz check/ user@xena.sit.fi:~/check/    # copy to another machine over SSH
rsync -av --dry-run check/ backup/             # show what would happen, change nothing
```
A trailing `/` on the source copies the folder's contents; without it the folder itself is copied.
