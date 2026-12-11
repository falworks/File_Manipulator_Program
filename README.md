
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

# ストレッチ課題

## ヘルプを出す、バリデーションを追加
```
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py -h
usage: file manipulator program [-h] {reverse,copy,duplicate-contents,replace-string,line-count,head} ...

6つのサブコマンドを持つファイル操作

positional arguments:
  {reverse,copy,duplicate-contents,replace-string,line-count,head}
    reverse             中身を逆順にして書き出す
    copy                ファイルを複製する
    duplicate-contents  中身をn回繰り返す
    replace-string      文字列を一括置換する
    line-count          ファイルの行数を出力する
    head                ファイルの先頭n行を出力する

options:
  -h, --help            show this help message and exit
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py reverse 1
usage: file manipulator program reverse [-h] input_path output_path
file manipulator program reverse: error: the following arguments are required: output_path
nana@m5-pro File_Manipulator_Program %
```

## サブコマンドを追加
```
nana@m5-pro File_Manipulator_Program % cat count.txt
1
2
3
4
5
6
7
8
9
10
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py line-count count.txt
10
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py head count.txt 5
1
2
3
4
5
nana@m5-pro File_Manipulator_Program %
```

## 大文字小文字を無視した置換、ログを残す
```
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py replace-string --ignore-case hello.txt WORLD HELLO
nana@m5-pro File_Manipulator_Program % cat hello.txt
hello HELLO
nana@m5-pro File_Manipulator_Program % uv run python file_manipulator.py replace-string --ignore-case hello.txt hello aiueo
nana@m5-pro File_Manipulator_Program % cat hello.txt
aiueo aiueo
nana@m5-pro File_Manipulator_Program % cat history.log
2026/12/11 09:36:29 Namespace(command='line-count', input_path='count.txt')
2026/12/11 09:36:32 Namespace(command='line-count', input_path='count.txt')
2026/12/11 09:36:41 Namespace(command='head', input_path='count.txt', n='5')
2026/12/11 09:53:13 Namespace(command='replace-string', input_path='hello.txt', old_string='WORLD', new_string='HELLO', ignore_case=True)
2026/12/11 09:53:22 Namespace(command='replace-string', input_path='hello.txt', old_string='hello', new_string='aiueo', ignore_case=True)
nana@m5-pro File_Manipulator_Program %
```
