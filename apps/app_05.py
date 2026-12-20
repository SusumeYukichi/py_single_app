import sqlite3
import sys
from datetime import date
from pathlib import Path

# ======================================

"""
<実行コマンド>
python3 app_05.py db.sqlite
<詳細>
引数-2:データベース読込先
"""

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================
# テーブル定義
create_table = """
    CREATE TABLE IF NOT EXISTS my_words
    (
        date TEXT,
        name TEXT NOT NULL UNIQUE,
        jp TEXT,
        info TEXT
    )
    STRICT;
"""

# ======================================
# 列の検索
my_obj = """
    SELECT * FROM my_words;
"""

# 登録する用語
word_list = [
    ("2026-11-29", "artificial intelligence", "人工知能", "インターネット"),
    ("2026-11-29", "mindfulness", "マインドフルネス", "ビジネス書"),
    ("2026-11-29", "-", "ペンフィールド情調オルガン", "小説"),
]


# ======================================
# クラス定義
class Today:
    today_obj = date.today()
    # プログラム実行日 YYYY/MM/DD
    date_01 = today_obj.strftime("%Y/%m/%d")

    @staticmethod
    def today_info():
        print("当日:", {Today.date_01})


# クラス定義
class DB:
    # ファイルパス 取得
    def file_path(info="コマンドライン引数を設定してください."):
        if sys.argv[1] == "db.sqlite":
            db_path = Path(__file__).parent / sys.argv[1]
        else:
            sys.exit(f"{info} プログラムを終了します")

        conn = sqlite3.connect(db_path, isolation_level=None)

        return conn


# ========================================
# インスタンス生成
db_01 = DB()


# ========================================
# データベース操作に関するコード
# ========================================
def get_db_obj(conn):
    try:
        i = 0
        for i, word in enumerate(word_list):
            conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word)
            print(f"{i + 1}. 用語登録完了")

    # 例外処理
    except sqlite3.IntegrityError:
        pass


# ========================================
# 検索用語 リスト生成
# ========================================
def get_main_list(*args):
    main_list = []
    for obj in args:
        info = obj
        main_list.append(info)

    return main_list


def get_search_list(search_obj, main_list):
    # 空リスト
    new_list = []
    for obj in search_obj:
        new_list.append(f'"{obj[1]}" "{obj[2]}"')
        new_list.append(f"{obj[2]} filetype:pdf")
        new_list.append(line_obj)
    for obj in search_obj:
        new_list.append(f"【初心者向け】{obj[2]}")
        new_list.append(f"【要約】{obj[2]}")
        new_list.append(line_obj)

    new_list.append("情報整理・補足事項:\nURL:")
    main_list.extend(new_list)
    save_obj = "\n".join(main_list)

    for obj in search_obj:
        print(f"{obj[1]} | {obj[2]}")

    return save_obj


# ========================================
# 保存処理に関するコード
# ========================================
# 保存処理の選択 数値入力
def write_file(save_obj, new_dir, msg="ファイル出力を開始したい場合"):
    try:
        print(f"{msg}は1を入力してください.")
        task = input(">")
        if task == "1":
            with open(new_dir / "search.txt", "w", encoding="utf-8") as file:
                file.write(save_obj)
        else:
            print("保存キャンセル", {msg[0]})

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください."
        sys.exit(f"{info} プログラムを終了します")


# ========================================
# データベース操作 (用語の登録と列検索)
def db_search():
    conn = db_01.file_path()
    conn.execute(create_table)
    get_db_obj(conn)

    search_obj = conn.execute(my_obj).fetchall()
    return search_obj


# ========================================
def get_save_obj():
    search_obj = db_search()

    main_list = get_main_list(
        f"用語検索日:{Today.date_01}",
        line_obj,
        "1.Google(完全一致/PDF)\n2.Youtube(動画タイトル)",
        line_obj,
    )

    save_obj = get_search_list(search_obj, main_list)

    # 出力先のディレクトリ作成
    new_dir = Path(__file__).parent / "search_file"
    new_dir.mkdir(exist_ok=True)
    write_file(save_obj, new_dir)


# ========================================
# 機能の集約
def main():
    # 静的メソッド
    Today.today_info()
    get_save_obj()
    conn = db_01.file_path()
    conn.close()
    sys.exit(f"{line_obj}\nデータベース接続終了\n{line_obj}")


# ========================================
# プログラム実行
main()

# ========================================
# データベース実装目的
"""
1.ブラウザや動画サイトから正確な検索結果を得たい.
2.用語を参照しながら文脈に合った正確な文章を書きたい.
3.関心のある書籍・解説動画の用語も整理したい.
"""
