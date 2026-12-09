import re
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


# オブジェクトのlist型変換
def get_list_obj(paste_obj):
    list_obj = paste_obj.split("\n")
    return list_obj


# ======================================


# オブジェクト取得・データ整形
def get_new_list(list_obj, name="<データ整形処理>"):
    new_list = []
    for i, obj in enumerate(list_obj):
        lines = obj.replace("･", "").replace("：", ":").replace("。", ".")
        print(f"{i + 1} {name} 完了")
        new_list.append(lines)
    return new_list


# ======================================


# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = "\n".join(new_list)
    return new_obj


# ======================================


# オブジェクトの正規表現検索
def get_match_obj(search_obj, name="<検索該当>"):

    # 正規表現
    pattern_obj = re.compile(
        r"""
        (\w+:) # 1文字以上で:が続く文字
        (.*)  # 全ての文字
        """,
        re.VERBOSE,
    )

    # match_obj　list型
    match_obj = pattern_obj.findall(search_obj)

    if not match_obj:
        sys.exit(f"{name} 無し プログラムを終了します")

    count_obj = f"{name} {len(match_obj)}"

    return match_obj, count_obj


# ======================================


# 検索結果のIT用語化
def get_it_obj(match_obj, count_obj, name="<IT用語化>"):
    it_list = []
    i = 0

    for key, obj in match_obj:
        key, obj = key.strip(":"), obj.strip(".")
        i = i + 1
        it_list.append(f"{i}.[{key}] [{obj}]")

    it_obj = "\n".join(it_list)
    print(line_obj)
    print(f"{name} {count_obj} 件\nすべて完了")

    return it_obj


# ========================================
# プログラム実行結果
def get_save_obj(name="<記号含む合計文字数>"):
    paste_obj = get_paste_obj()
    list_obj = get_list_obj(paste_obj)
    new_list = get_new_list(list_obj)
    search_obj = get_new_obj(new_list)
    match_obj, count_obj = get_match_obj(search_obj)
    save_obj = get_it_obj(match_obj, count_obj)
    count_text = f"{name} {len(save_obj)}"

    return save_obj, count_text


# ========================================
# 機能の集約
def main():
    save_obj, count_text = get_save_obj()
    print(f"{line_obj}\n<貼付可能>\n{count_text} です.\n{line_obj}")
    pyperclip.copy(save_obj)
    print(save_obj)


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================

"""
･API：ソフトウェア同士が機能やデータをやり取りする仕組み。
･HTTP：Webブラウザとサーバー間で通信するためのプロトコル。
･HTTPS：HTTP通信をTLSによって暗号化する仕組み。
･DNS：ドメイン名をIPアドレスなどの情報に対応付ける仕組み。
･IPアドレス：ネットワーク上の機器を識別するためのアドレス。
･SQL：データベースのデータを検索・追加・更新・削除するための言語。
･DBMS：データベースを管理・操作するためのソフトウェア。
･Git：ソースコードなどの変更履歴を管理する分散型バージョン管理システム。
･Docker：アプリケーションをコンテナとして実行・管理するための技術。
･Flask：PythonでWebアプリケーションを構築するための軽量フレームワーク。
"""
