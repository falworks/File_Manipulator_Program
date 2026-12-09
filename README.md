
# 【Recursion】File Manipulator Program

# Must課題

## Reverse
```
% ls
copied.txt		file_manipulator.py	hello.txt		README.md
% uv run python file_manipulator.py reverse hello.txt reversed.tx
% ls
copied.txt		file_manipulator.py	hello.txt		README.md		reversed.txt
% cat hello.txt
hello world
% cat reversed.txt
dlrow olleh
```

## Copy
```
% ls
file_manipulator.py	hello.txt		README.md		reversed.txt
% uv run python file_manipulator.py copy hello.txt copied.txt
% ls
copied.txt		file_manipulator.py	hello.txt		README.md		reversed.txt
% cat hello.txt
hello world
% cat copied.txt
hello world
```

## Duplicate-Contents
```
$ uv run python file_manipulator.py duplicate-contents hello.txt 5
hello world
hello world
hello world
hello world
hello world
```

## Replace-String
```
% cat copied.txt
hello world
% uv run python file_manipulator.py replace-string copied.txt world WORLD
% cat copied.txt
hello WORLD
```
