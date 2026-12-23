import re
import sys

# 型ヒントの宣言
from typing import Final

import pyperclip

# ======================================
# 区切線
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# オブジェクト取得
def get_search_obj(name="<テキスト選択>"):
    search_obj = pyperclip.paste()

    if search_obj == "":
        info = f"{name}が必要です プログラムを終了します"
        sys.exit(info)

    return search_obj


# ========================================
# オブジェクトの正規表現検索
def get_match_obj(search_obj, name):

    # 正規表現
    pattern_obj = re.compile(
        r"""
        [a-zA-Z]+ # 1文字以上の英文字
        """,
        re.VERBOSE,
    )

    match_obj = pattern_obj.findall(search_obj)

    if not match_obj:
        info = f"{name} 無し プログラムを終了します"
        sys.exit(f"{info}")

    return match_obj


# ========================================
# 検索結果
def get_match_list():
    search_obj = get_search_obj()
    match_list = get_match_obj(search_obj, name="<検索該当>")
    return match_list


# ========================================
# set型生成
def get_set_obj(match_obj):
    set_obj = set(match_obj)
    return set_obj


# ========================================
# A-Z順にソート
def get_sort_obj(set_obj):
    sort_obj = sorted(set_obj)
    return sort_obj


# ========================================
# 重複削除とソート実施
def get_it_obj(match_list):
    set_obj = get_set_obj(match_list)
    sort_obj = get_sort_obj(set_obj)
    return sort_obj


# ========================================
# 機能の集約
def main():
    match_list = get_match_list()
    sort_obj = get_it_obj(match_list)
    print(f"{BORDER_LINE}\n<IT用語 貼付可能 重複削除済>\n{BORDER_LINE}")
    pyperclip.copy(sort_obj)
    print(sort_obj)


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

"""
# 取得結果
['API', 'DBMS', 'DNS', 'Docker', 'Flask', 'Git', 'HTTP', 'HTTPS', 'IP', 'Python', 'SQL', 'TLS', 'Web']
"""
