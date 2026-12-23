import sys

# 型ヒントの宣言
from typing import Final

import pyperclip

# 区切線
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# クラス定義
class Paste:
    def get_paste_obj(self):
        paste_obj = pyperclip.paste()
        try:
            if paste_obj == "":
                msg = "テキストが未選択です."

            # クリップボードの文字数検証
            elif len(paste_obj) >= 400:
                paste_range = "400~"

            elif 300 <= len(paste_obj) < 400:
                paste_range = "300~400"

            elif 200 <= len(paste_obj) < 300:
                paste_range = "200~300"

            elif 100 <= len(paste_obj) < 200:
                paste_range = "100~200"

            elif 1 <= len(paste_obj) < 100:
                paste_range = "1~100"

            print(f"<選択範囲検証> <{paste_range}> です.")

        # 例外処理
        except UnboundLocalError:
            sys.exit(f"{msg} プログラムを終了します")

        return paste_obj


# ======================================
# クラス定義
class Copy:
    def __init__(self):
        self.new_list = []

    # 記号追加処理
    def get_new_list(self, list_obj, head_item="･", info="記号追加"):
        for i, obj in enumerate(list_obj):
            if not obj.startswith(head_item):
                self.new_list.append(head_item + obj)
                print(f"{i + 1}行目 <{info} 完了>")
            else:
                self.new_list.append(obj)
                print(f"{i + 1}行目 <{info} スキップ> | ({head_item}) 該当")

        save_obj = "\n".join(self.new_list)
        return save_obj


# ======================================
# インスタンス生成
p = Paste()
p_list = Copy()


# ======================================
# 記号処理結果
def get_save_obj():
    paste_obj = p.get_paste_obj()
    save_obj = p_list.get_new_list(list_obj=paste_obj.split("\n"))

    return save_obj


# ======================================
# クリップボード貼付処理
def get_copy_obj(save_obj, msg):
    print(f"{BORDER_LINE}\n{msg} {len(save_obj)} 文字")
    pyperclip.copy(save_obj)
    print(save_obj)


# ========================================
# 機能の集約
# ========================================
def main():
    save_obj = get_save_obj()
    get_copy_obj(save_obj, msg="貼付可能 (記号含む)")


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
