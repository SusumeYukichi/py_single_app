import sys

import pyperclip

# ======================================

# 区切線
line_obj = "=" * 30

# 空のリスト
new_list = []


# ========================================
# クリップボードの取得処理
# ========================================
# オブジェクト取得
def get_paste_obj(info="<テキスト選択>"):
    paste_obj = pyperclip.paste()
    if paste_obj == "":
        sys.exit(f"{info}が必要です プログラムを終了します")

    return paste_obj


# 記号追加処理
def get_new_list(list_obj, head_item, info):
    for i, obj in enumerate(list_obj):
        if not obj.startswith(head_item):
            new_list.append(head_item + obj)
            print(f"{i + 1}行目 <{info} 完了>")
        else:
            new_list.append(obj)
            print(f"{i + 1}行目 <{info} スキップ> | ({head_item}) 該当")

    save_obj = "\n".join(new_list)
    return save_obj


# 記号処理結果
def get_save_obj():
    paste_obj = get_paste_obj()
    list_obj = paste_obj.split("\n")
    save_obj = get_new_list(list_obj, head_item="･", info="記号追加")
    pyperclip.copy(save_obj)
    print(f"{line_obj}\n<貼付可能> <記号含む合計文字数>\n<{len(save_obj)} 文字>")
    print(save_obj)


# ========================================
# クリップボードの文字数検証
# ========================================
def get_paste_range(func, info):
    num = len(func())
    if num >= 400:
        paste_range = "400~"

    elif 300 <= num < 400:
        paste_range = "300~400"

    elif 200 <= num < 300:
        paste_range = "200~300"

    elif 100 <= num < 200:
        paste_range = "100~200"

    elif 1 <= num < 100:
        paste_range = "1~100"

    print(f"{info} <{paste_range}> です.")


# ========================================
# 機能の集約
# ========================================
def main():
    get_paste_range(get_paste_obj, info="<選択範囲検証>")
    get_save_obj()


# ========================================
# プログラム実行
# ========================================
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
