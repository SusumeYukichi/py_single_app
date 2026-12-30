import sys
import time

# 型ヒントの宣言
from typing import Final

import pyperclip

# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# クリップボードオブジェクト
PASTE_OBJ = pyperclip.paste()


# ======================================
# クラス定義
class Paste:
    # 初期化
    def __init__(self, paste_obj):
        self.paste_obj = paste_obj
        self.get_paste_range()

    # 選択範囲検証
    def get_paste_range(self):
        # クリップボードの文字数検証
        if len(self.paste_obj) >= 400:
            paste_range = "400~"

        elif 300 <= len(self.paste_obj) < 400:
            paste_range = "300~400"

        elif 200 <= len(self.paste_obj) < 300:
            paste_range = "200~300"

        elif 100 <= len(self.paste_obj) < 200:
            paste_range = "100~200"

        elif 1 <= len(self.paste_obj) < 100:
            paste_range = "1~100"

        print(BORDER_LINE.format("<選択範囲検証>"))
        print(f"選択範囲は およそ{paste_range} 文字です.")
        # 3秒待つ
        time.sleep(3)

    @property
    def get_paste_obj(self):
        return self.paste_obj


# ======================================
# クラス定義
class Calc:
    # 初期化
    def __init__(self, p1):
        self.new_list = []
        self.paste_obj = p1.get_paste_obj.split("\n")

    # 記号追加処理
    def get_new_list(self, head_item="･"):
        for obj in self.paste_obj:
            if obj.startswith(head_item):
                self.new_list.append(obj)
            else:
                self.new_list.append(head_item + obj)

    # クリップボード貼付処理
    def get_copy_obj(self, fmt):
        self.copy_obj = "\n".join(self.new_list)
        print(fmt.format(len(self.copy_obj), (self.copy_obj)))
        pyperclip.copy(self.copy_obj)


# ======================================
def get_save_obj():
    if PASTE_OBJ == "":
        sys.exit("<テキスト選択が必要です プログラムを終了します")
    # インスタンス生成
    p1 = Paste(PASTE_OBJ)
    c1 = Calc(p1)
    c1.get_new_list(head_item="･")
    c1.get_copy_obj(fmt="全体文字数(記号含む) {0} 文字 貼付可能:\n{1}")


# ========================================
# 機能の集約
def main():
    get_save_obj()


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル
# ======================================

"""
･公開作業:Github・Note・Youtube
コード整理:関数化・データ構造化
"""
