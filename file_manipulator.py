import argparse
import sys
from datetime import datetime
from pathlib import Path


def require_file(target):
    path = Path(target)
    if not path.is_file():
        print(f"エラー: ファイルが見つかりません: {path}", file=sys.stderr)
        sys.exit(1)
    return path


def do_reverse(input_path, output_path):
    with open(input_path, "r") as src_f, open(output_path, "w") as dst_f:
        src = src_f.read().strip("\n")
        dst = "".join(reversed(src))
        dst_f.write(dst + "\n")


def do_copy(input_path, output_path):
    with open(input_path, "r") as src_f, open(output_path, "w") as dst_f:
        src = src_f.read()
        dst_f.write(src)


def do_duplicate_contents(input_path, n):
    with open(input_path, "r") as src_f:
        src = src_f.read()
        try:
            print(src * int(n), end="")
        except ValueError:
            print("n は整数でお願いします")


def do_replace_string(input_path="", old_string="", new_string="", ignore_case=False):
    with open(input_path, "r") as f:
        src = f.read()
    with open(input_path, "w") as f:
        if ignore_case:
            replaced = src.lower().replace(old_string.lower(), new_string)
        else:
            replaced = src.replace(old_string, new_string)
        f.write(replaced)


def do_line_count(input_path):
    with open(input_path, "r") as f:
        print(len(f.readlines()))


def do_head(input_path, n):
    with open(input_path, "r") as f:
        content = f.readlines()
        n = int(n)
        if n > len(content):
            print(f"入力する数は{len(content)}以下としてください")
        else:
            for i in range(n):
                print(content[int(i)], end="")


def main():
    parser = argparse.ArgumentParser(
        prog="file manipulator program",
        description="6つのサブコマンドを持つファイル操作",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_reverse = subparsers.add_parser("reverse", help="中身を逆順にして書き出す")
    p_reverse.add_argument("input_path", help="source file")
    p_reverse.add_argument("output_path", help="destination file")

    p_copy = subparsers.add_parser("copy", help="ファイルを複製する")
    p_copy.add_argument("input_path", help="source file")
    p_copy.add_argument("output_path", help="destination file")

    p_dupicate = subparsers.add_parser("duplicate-contents", help="中身をn回繰り返す")
    p_dupicate.add_argument("input_path", help="source file")
    p_dupicate.add_argument("n", help="repeated n times")

    p_replace = subparsers.add_parser("replace-string", help="文字列を一括置換する")
    p_replace.add_argument("input_path", help="source file")
    p_replace.add_argument("old_string", help="old string")
    p_replace.add_argument("new_string", help="new string")
    p_replace.add_argument("--ignore-case", action="store_true", help="ignore case")

    p_count = subparsers.add_parser("line-count", help="ファイルの行数を出力する")
    p_count.add_argument("input_path", help="source file")

    p_head = subparsers.add_parser("head", help="ファイルの先頭n行を出力する")
    p_head.add_argument("input_path", help="source file")
    p_head.add_argument("n", help="print line n")

    args = parser.parse_args()

    with open("history.log", "a") as f:
        now = datetime.now()
        date = now.strftime("%Y/%m/%d %H:%M:%S")
        content = f"{date} {args}"
        f.write(content + "\n")

    if args.command in {
        "reverse",
        "copy",
        "duplicate-contents",
        "replace-string",
        "line-count",
        "head",
    }:
        require_file(args.input_path)

    match args.command:
        case "reverse":
            do_reverse(args.input_path, args.output_path)
        case "copy":
            do_copy(args.input_path, args.output_path)
        case "duplicate-contents":
            do_duplicate_contents(args.input_path, args.n)
        case "replace-string":
            do_replace_string(
                args.input_path,
                args.old_string,
                args.new_string,
                args.ignore_case,
            )
        case "line-count":
            do_line_count(args.input_path)
        case "head":
            do_head(args.input_path, args.n)
        case _:
            print("適切なサブコマンドを入力してください")


if __name__ == "__main__":
    main()
