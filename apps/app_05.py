import sqlite3
import sys
from datetime import date
from pathlib import Path

# ======================================

"""
<実行コマンド>
python3 app_05.py db.sqlite db.txt
<詳細>
引数-2:データベース読込先
引数-3:出力先
"""

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================

# 登録日 YYYY-MM-DD
print(f"{line_obj}\n用語の登録日\n{date.today()}\n{line_obj}")

# ======================================


# ファイルパス 取得 (読込先・出力先)
def get_path():
    dir_path = Path(__file__).parent
    if sys.argv[1] == "db.sqlite" and sys.argv[2] == "db.txt":
        db_path, save_path = dir_path / sys.argv[1], dir_path / sys.argv[2]
    else:
        sys.exit("コマンドライン引数を設定してください プログラムを終了します")

    return db_path, save_path


# ========================================
# テーブル生成に関するコード
# ========================================

# テーブル定義
create_table_sql = """
    CREATE TABLE IF NOT EXISTS my_words
    (
        date TEXT,
        name TEXT NOT NULL UNIQUE,
        jp TEXT,
        info TEXT
    )
    STRICT;
"""


# Connection_objの取得
def get_Connection_obj(db_path):
    conn = sqlite3.connect(db_path, isolation_level=None)
    return conn


# テーブル生成
def db_create(conn):
    conn.execute(create_table_sql)


# ========================================
# データベース操作に関するコード
# ========================================


# 用語登録
def db_insert(conn, name="既に用語は登録済です."):
    word_list = [
        ("2026-11-29", "artificial intelligence", "人工知能", "インターネット"),
        ("2026-11-29", "mindfulness", "マインドフルネス", "ビジネス書"),
        ("2026-11-29", "-", "ペンフィールド情調オルガン", "小説"),
    ]
    try:
        conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word_list[0])
        conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word_list[1])
        conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word_list[2])

    except sqlite3.IntegrityError:
        print(f"{line_obj}\n{name}\n{line_obj}")


# 用語検索開始
def db_search(conn):
    my_obj = """
        SELECT * FROM my_words;
    """
    search_obj = conn.execute(my_obj).fetchall()

    return search_obj


# データベース操作関数集約
def get_db_obj(conn):
    db_create(conn)
    db_insert(conn)
    search_obj = db_search(conn)
    return search_obj


# ========================================
# 検索用語 リスト生成
# ========================================


def get_new_list(search_obj, name="検索", title="動画タイトル候補"):
    new_list = []
    date_obj = date.today()
    new_list.append(f"<用語検索日>\n{date_obj.strftime('%Y/%m/%d')}")
    i = 0
    for obj in search_obj:
        i = i + 1
        new_list.append(f"{line_obj} Google {name} {line_obj}")
        new_list.append(f'完全一致:"{obj[1]}" "{obj[2]}"')
        new_list.append(f"PDF {name}:{obj[2]} filetype:pdf")
        new_list.append(f"{line_obj} Youtube {name} {line_obj}")
        new_list.append(f"{title}-1:【初心者向け】{obj[2]}")
        new_list.append(f"{title}-2:【要約】{obj[2]}")
        new_list.append(f"{line_obj}")
        new_list.append("-完了-")
        print(f"{i}. {obj[1]} {obj[2]}")
    return new_list


# ========================================
# 保存処理に関するコード
# ========================================


def get_save_obj(search_obj):
    new_list = get_new_list(search_obj)
    save_obj = "\n".join(new_list)
    return save_obj


# 保存処理の選択 数値入力
def write_file(save_obj, save_path, name="ファイル出力"):
    try:
        print(f"{name}を開始したい場合は1を入力してください")
        task = input(">")
        if task == "1":
            print(f"{name} 開始.")
            with open(save_path, "w", encoding="utf-8") as file:
                file.write(save_obj)
        else:
            print(f"{name} がキャンセルされました.")

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください プログラムを終了します")


# ========================================
# 機能の集約
def main():
    db_path, save_path = get_path()
    conn = get_Connection_obj(db_path)
    search_obj = get_db_obj(conn)
    save_obj = get_save_obj(search_obj)
    write_file(save_obj, save_path)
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
