import csv
import json
import re
import sys
from pathlib import Path

# 型ヒントの宣言
from typing import Final

import pyperclip

# ======================================
# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# 出力先のフォルダ作成
OUT_FOLDER = Path(__file__).parent / "my_word"

# クリップボードオブジェクト
PASTE_OBJ = pyperclip.paste()


# ======================================
# クラス定義
class Paste:
    # 初期化
    def __init__(self, paste_obj):
        OUT_FOLDER.mkdir(exist_ok=True)
        print(BORDER_LINE.format("<フォルダ作成完了>"))
        self.paste_obj = paste_obj

    # 英文字抽出
    def get_match_obj(self):

        # 正規表現
        pattern_obj = re.compile(
            r"""
            [a-zA-Z]+ # 1文字以上の英文字
            """,
            re.VERBOSE,
        )

        self.match_obj = pattern_obj.findall(self.paste_obj)

        # 英文字がクリップボードに存在しない場合は，処理終了
        if not self.match_obj:
            print(BORDER_LINE.format("英文字の該当無し."))
            print("検索文字=", self.paste_obj)
            sys.exit("プログラムを終了します")

    # 重複削除・A-Z順
    def set_list(self):
        self.set_obj = set(self.match_obj)
        self.sort_list = sorted(self.set_obj)

    # クリップボード貼付処理
    def get_copy_obj(self):
        # 文字型変換
        self.copy_obj = " / ".join(self.sort_list)
        print(BORDER_LINE.format("<IT用語 貼付可能 重複削除済>"))
        pyperclip.copy(f"キーワード一覧:\n{self.copy_obj}")

    # jsonファイル保存
    def save_json(self):
        with open(OUT_FOLDER.joinpath("word.json"), mode="w", encoding="utf-8") as f:
            json.dump(self.sort_list, f, ensure_ascii=False, indent=2)
            print(BORDER_LINE.format("<jsonファイル保存完了>"))

    # csv保存
    def save_csv(self):
        # リストのリスト
        self.data = [self.sort_list]
        with open(OUT_FOLDER.joinpath("word.csv"), mode="w", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(self.data)
            print(BORDER_LINE.format("<csvファイル保存完了>"))


# ========================================
# 機能の集約
def main():
    if PASTE_OBJ == "":
        sys.exit("<テキスト選択が必要です プログラムを終了します")
    p1 = Paste(PASTE_OBJ)
    p1.get_match_obj()
    p1.set_list()
    p1.get_copy_obj()
    p1.save_csv()
    p1.save_json()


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
