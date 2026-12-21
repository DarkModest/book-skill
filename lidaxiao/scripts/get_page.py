#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按原书印刷页码查询《李大霄投资战略（第三版）》OCR 原文。

用法 / Usage:
    python scripts/get_page.py 27            # 第 27 页（printed）
    python scripts/get_page.py p27           # 同上
    python scripts/get_page.py 27-30         # 第 27–30 页（范围）
    python scripts/get_page.py 27..30        # 同上，用 .. 表示范围
    python scripts/get_page.py 27 30         # 同上，用空格表示范围
    python scripts/get_page.py front         # 全部前置页（printed -21 – 0）
    python scripts/get_page.py -5            # 单个前置页 printed -5

页码为原书“印刷页码（printed）”，不是 PDF 页序（PDF 页 = printed + 22）。
原文为 OCR 文字，可能存在识别误差，仅供定位原文使用。
"""
import os
import re
import sys

PRINTED_MIN, PRINTED_MAX = 1, 237
FRONT_MIN, FRONT_MAX = -21, 0
ERR_RANGE = "未找到该页码：printed pages are 1–237（前置页用 front 或负数页，如 -5 / -21..0）。"


def pages_dir():
    """pages/ 目录，位于本脚本所在目录的上一级（与 cwd 无关）。"""
    return os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pages"))


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def page_path(n):
    return os.path.join(pages_dir(), "p%03d.md" % n)


def front_path():
    return os.path.join(pages_dir(), "front-matter.md")


def front_section(n):
    """从 front-matter.md 抽取 `## p.<n>` 小节（含标题行）。"""
    text = read_text(front_path())
    head = re.compile(r"^## p\.%d[ \t]*\r?\n" % n, re.M)
    m = head.search(text)
    if not m:
        return None
    nxt = re.compile(r"^## p\.-?\d+[ \t]*\r?\n", re.M).search(text, m.end())
    end = nxt.start() if nxt else len(text)
    return text[m.start():end].rstrip("\r\n") + "\n"


def to_num(tok):
    tok = tok.strip()
    if tok[:1] in ("p", "P"):
        tok = tok[1:]
    return int(tok)


def parse_args(args):
    """返回 'front' 或整数（printed 页码，负数表示前置页）列表。"""
    if not args:
        return None
    if len(args) == 1 and args[0].strip().lower() == "front":
        return "front"
    if len(args) == 1:
        t = args[0].strip()
        if ".." in t:
            a, b = t.split("..", 1)
            return list(range(to_num(a), to_num(b) + 1))
        try:
            return [to_num(t)]
        except ValueError:
            pass
        m = re.match(r"^(p?-?\d+)-(p?-?\d+)$", t, re.I)
        if m:
            return list(range(to_num(m.group(1)), to_num(m.group(2)) + 1))
        return None
    if len(args) == 2:
        return list(range(to_num(args[0]), to_num(args[1]) + 1))
    return None


def emit(n):
    """输出单个页码；非法则返回 False。"""
    if PRINTED_MIN <= n <= PRINTED_MAX:
        sys.stdout.write(read_text(page_path(n)))
        return True
    if FRONT_MIN <= n <= FRONT_MAX:
        sec = front_section(n)
        if sec is None:
            return False
        sys.stdout.write(sec)
        return True
    return False


def main(argv):
    nums = parse_args(argv)
    if nums is None:
        sys.stderr.write("用法: python scripts/get_page.py 27 | 27-30 | 27..30 | 27 30 | p27 | front | -5\n")
        sys.stderr.write(ERR_RANGE + "\n")
        return 2
    if nums == "front":
        sys.stdout.write(read_text(front_path()))
        return 0
    out = []
    for n in nums:
        if not (PRINTED_MIN <= n <= PRINTED_MAX or FRONT_MIN <= n <= FRONT_MAX):
            sys.stderr.write(ERR_RANGE + "\n")
            return 2
        out.append(n)
    ok = True
    for n in out:
        if not emit(n):
            ok = False
    if not ok:
        sys.stderr.write(ERR_RANGE + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
