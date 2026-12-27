import sys

# 型ヒントの宣言
from typing import Final

import pyperclip

# 区切線
BORDER_LINE: Final[str] = "***{0}***"


# ======================================
# クラス定義
class Paste:
    # 初期化
    def __init__(self):
        self.paste_obj = pyperclip.paste()

    # 選択範囲検証
    def get_paste_obj(self):
        try:
            if self.paste_obj == "":
                msg = "テキストが未選択です."

            # クリップボードの文字数検証
            elif len(self.paste_obj) >= 400:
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

        # 例外処理
        except UnboundLocalError:
            sys.exit(f"{msg} プログラムを終了します")

        return self.paste_obj


# ======================================
# クラス定義
class Calc:
    # 初期化
    def __init__(self):
        self.new_list = []

    # list型生成
    def get_list_obj(self, paste_obj):
        self.list_obj = paste_obj.split("\n")

    # 記号追加処理
    def get_new_list(self, head_item="･"):
        for i, obj in enumerate(self.list_obj):
            if not obj.startswith(head_item):
                self.new_list.append(head_item + obj)
                print(f"{i + 1}行目 <記号追加 完了>")
            else:
                self.new_list.append(obj)
                print(f"{i + 1}行目 <記号追加 スキップ> | ({head_item}) 該当")

        self.save_obj = "\n".join(self.new_list)

    # クリップボード貼付処理
    def get_copy_obj(self):
        pyperclip.copy(self.save_obj)
        print("記号含む文字数 =", len(self.save_obj))
        print(BORDER_LINE.format("貼付可能:"))
        print(self.save_obj)


# ======================================
# 記号処理結果
def get_save_obj():
    # インスタンス生成
    p1 = Paste()
    paste_obj = p1.get_paste_obj()
    c1 = Calc()
    c1.get_list_obj(paste_obj)
    c1.get_new_list(head_item="･")
    c1.get_copy_obj()


# ========================================
# 機能の集約
# ========================================
def main():
    get_save_obj()


# ========================================
# プログラム実行
# ========================================
main()

# ======================================
# テキストサンプル
# ======================================

"""
･公開作業:Github・Note・Youtube
コード整理:関数化・データ構造化
"""
