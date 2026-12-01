import sys

import pyperclip

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================


# オブジェクト取得
def get_paste_obj():
    paste_obj = pyperclip.paste()
    if paste_obj == "":
        sys.exit("テキストの選択が必要です プログラムを終了します")

    print(f"{line_obj}\n<選択完了>\n{paste_obj}\n{line_obj}")

    return paste_obj


# オブジェクトの文字数検証
def get_count_obj(paste_obj, first_text, second_text, other_text):

    if len(paste_obj) >= 400:
        print(f"{line_obj}\n{first_text}\n400 {second_text}です.\n{line_obj}")
    elif len(paste_obj) >= 200:
        print(f"{line_obj}\n{first_text}\n200 {second_text}です.\n{line_obj}")
    elif len(paste_obj) >= 100:
        print(f"{line_obj}\n{first_text}\n100 {second_text}です.\n{line_obj}")
    elif len(paste_obj) >= 50:
        print(f"{line_obj}\n{first_text}\n50 {second_text}です.\n{line_obj}")
    elif len(paste_obj) >= 20:
        print(f"{line_obj}\n{first_text}\n20 {second_text}です.\n{line_obj}")
    elif len(paste_obj) >= 10:
        print(f"{line_obj}\n{first_text}\n10 {second_text}です.\n{line_obj}")
    else:
        print(f"{line_obj}\n{first_text}\n10 {other_text}です.\n{line_obj}")


# オブジェクトのlist型変換
def get_list_obj(paste_obj):
    list_obj = paste_obj.split("\n")
    return list_obj


# 記号追加処理
def get_new_list(list_obj):
    new_list = []
    head_item = "･"
    for i, obj in enumerate(list_obj):
        if not obj.startswith("･"):
            lines = head_item + obj
            new_list.append(lines)
            print(f"<行数:{i + 1}> 追加")
        else:
            lines = obj
            new_list.append(lines)
            print(f"<行数:{i + 1}> {head_item} 該当 追加処理スキップ")

    print(f"{line_obj}\n<記号処理すべて実行完了>\n{line_obj}")
    return new_list


# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = "\n".join(new_list)
    return new_obj


# ========================================
# プログラム実行結果
def get_save_obj():
    paste_obj = get_paste_obj()
    get_count_obj(paste_obj, "<選択範囲>", "<字以上>", "<字未満>")
    list_obj = get_list_obj(paste_obj)
    new_list = get_new_list(list_obj)
    save_obj = get_new_obj(new_list)

    return save_obj


# ========================================
# 機能の集約
def main():
    save_obj = get_save_obj()
    pyperclip.copy(save_obj)
    print(f"<下記貼付可能> <合計文字数 {len(save_obj)}>\n{line_obj}")
    print(f"{save_obj}")


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================
"""
テキスト選択
コピー
Python起動
貼付
出力結果確認
"""
# ======================================
# テキストサンプル-2
# ======================================
"""
テキスト選択
･コピー
Python起動
･貼付
出力結果確認
"""

# ======================================
# テキストサンプル-3
# ======================================
"""
テキスト選択
"""
