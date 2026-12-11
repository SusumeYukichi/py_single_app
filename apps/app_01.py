import sys

import pyperclip

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================


# オブジェクト取得
def get_paste_obj(name="<テキスト選択>"):
    paste_obj = pyperclip.paste()
    if paste_obj == "":
        sys.exit(f"{name}が必要です プログラムを終了します")

    print(f"{line_obj}\n{name} <完了>\n{paste_obj}\n{line_obj}")

    return paste_obj


# ======================================


# オブジェクトの文字数検証
def get_count_obj(paste_obj, name="<選択範囲の文字数>"):
    if len(paste_obj) >= 400:
        info = "400~"

    elif 300 <= len(paste_obj) < 400:
        info = "300~400"

    elif 200 <= len(paste_obj) < 300:
        info = "200~300"

    elif 100 <= len(paste_obj) < 200:
        info = "100~200"

    elif 1 <= len(paste_obj) < 100:
        info = "1~100"

    print(f"{name}は<{info}>です.")


# ======================================


# オブジェクトのlist型変換
def get_list_obj(paste_obj):
    list_obj = paste_obj.split("\n")
    return list_obj


# ======================================


# 記号追加処理
def get_new_list(list_obj, name="<記号処理>"):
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
            print(f"<行数:{i + 1}> {head_item} 該当 {name} スキップ")

    print(f"{line_obj}\n{name} 完了\n{line_obj}")
    return new_list


# ======================================


# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = "\n".join(new_list)
    return new_obj


# ========================================
# プログラム実行結果
def get_save_obj():
    paste_obj = get_paste_obj()
    get_count_obj(paste_obj)
    list_obj = get_list_obj(paste_obj)
    new_list = get_new_list(list_obj)
    save_obj = get_new_obj(new_list)

    return save_obj


# ========================================
# 機能の集約
def main():
    save_obj = get_save_obj()
    count_msg = f"<記号含む合計文字数> {len(save_obj)} です."
    print(f"{line_obj}\n<貼付可能>\n{count_msg}\n{line_obj}")
    pyperclip.copy(save_obj)
    print(save_obj)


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
# ======================================
# テキストサンプル-4
# ======================================
"""
<設定日>
2026/12/01
<共通タスク>
アプリ製作:アイデア言語化・要件定義・コーディング・動作検証
公開作業:Github・Note・Youtube
コード整理:関数化・データ構造化
分析作業:Noteのダッシュボード確認・前日比・差分集計
"""
