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
        info = f"{name}が必要です プログラムを終了します"
        sys.exit(info)

    return paste_obj


# ======================================
# オブジェクトの文字数検証
def get_count_obj(num, name="<選択範囲の文字数>"):
    if num >= 400:
        info = "400~"

    elif 300 <= num < 400:
        info = "300~400"

    elif 200 <= num < 300:
        info = "200~300"

    elif 100 <= num < 200:
        info = "100~200"

    elif 1 <= num < 100:
        info = "1~100"

    print(f"{name}は<{info}>です.")


# ========================================
# テキスト選択範囲機能
def get_info(func, name):
    paste_obj = func()
    num = len(paste_obj)
    get_count_obj(num)
    print(f"{name} 完了")


# ======================================
# オブジェクトのlist型変換
def get_list_obj(paste_obj):
    list_obj = paste_obj.split("\n")
    return list_obj


# ======================================
# 記号追加処理
def get_new_list(list_obj, head_item, name):
    new_list = []
    for i, obj in enumerate(list_obj):
        if not obj.startswith(head_item):
            lines = head_item + obj
            new_list.append(lines)
            info = f"{i + 1}行目 <{name} 開始>"
            print(info)
        else:
            lines = obj
            new_list.append(lines)
            info = f"{i + 1}行目 <{head_item} 該当 {name} スキップ>"
            print(info)

    return new_list


# ======================================
# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = "\n".join(new_list)
    return new_obj


# ========================================
# 記号処理結果
def get_save_obj():
    paste_obj = get_paste_obj()
    list_obj = get_list_obj(paste_obj)
    new_list = get_new_list(list_obj, head_item="･", name="記号処理")
    save_obj = get_new_obj(new_list)

    return save_obj


# ======================================
# クリップボード貼付処理
def get_copy_obj(save_obj, info):
    print(f"{line_obj}\n{info}\n{line_obj}")
    pyperclip.copy(save_obj)
    print(save_obj)


# ========================================
# 機能の集約
def main():
    get_info(get_paste_obj, name="<テキスト選択範囲チェック>")
    save_obj = get_save_obj()
    count_obj = len(save_obj)
    get_copy_obj(save_obj, info=f"<記号含む合計文字数> {count_obj} <貼付可能>")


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
