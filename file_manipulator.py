import argparse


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
        print(src * int(n), end="")


def do_replace_string(input_path, old_string, new_string):
    with open(input_path, "r") as f:
        src = f.read()
    with open(input_path, "w") as f:
        replaced = src.replace(old_string, new_string)
        f.write(replaced)


def main():
    parser = argparse.ArgumentParser(
        prog="file manipulator program",
        description="4つのサブコマンドを持つファイル操作",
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

    args = parser.parse_args()

    match args.command:
        case "reverse":
            do_reverse(args.input_path, args.output_path)
        case "copy":
            do_copy(args.input_path, args.output_path)
        case "duplicate-contents":
            do_duplicate_contents(args.input_path, args.n)
        case "replace-string":
            do_replace_string(args.input_path, args.old_string, args.new_string)
        case _:
            print("適切なサブコマンドを入力してください")


if __name__ == "__main__":
    main()
