import sys
import time
from typing import Final

import pyperclip

# 区切線
BORDER_LINE: Final[str] = "***{0}***"


class Paste:
    def __init__(self):
        self.paste_obj = pyperclip.paste()
        if self.paste_obj == "":
            sys.exit("<テキスト選択が必要です プログラムを終了します")

        self.new_list = []

    # クリップボードの選択範囲文字数取得
    @property
    def get_paste_range(self):
        if len(self.paste_obj) >= 400:
            self.paste_range = "400~"

        elif 300 <= len(self.paste_obj) < 400:
            self.paste_range = "300~400"

        elif 200 <= len(self.paste_obj) < 300:
            self.paste_range = "200~300"

        elif 100 <= len(self.paste_obj) < 200:
            self.paste_range = "100~200"

        elif 1 <= len(self.paste_obj) < 100:
            self.paste_range = "1~100"

        return self.paste_range

    # 記号処理
    def set_new_list(self, head_item="･"):
        for obj in self.paste_obj.split("\n"):
            if obj.startswith(head_item):
                self.new_list.append(obj)
            else:
                self.new_list.append(head_item + obj)

        self.copy_obj = "\n".join(self.new_list)

    # クリップボード貼付処理
    def get_copy_obj(self):
        # 3秒待機
        time.sleep(3)
        print(f"全体文字数(記号含む): {len(self.copy_obj)}")
        pyperclip.copy(self.copy_obj)
        print(self.copy_obj)


def get_save_obj():
    p1 = Paste()
    print(f"テキスト選択範囲 {p1.get_paste_range} です.")
    p1.set_new_list(head_item="･")
    p1.get_copy_obj()


def main():
    get_save_obj()


# プログラム実行
main()


# テキストサンプル
"""
･公開作業:Github・Note・Youtube
コード整理:関数化・データ構造化
"""
