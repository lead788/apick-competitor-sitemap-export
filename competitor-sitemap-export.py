#!/usr/bin/env python3
"""경쟁사 페이지 구조 내보내기 — 경쟁 사이트의 페이지 주소 구조를 목록으로 뽑아 콘텐츠 구성을 파악합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
