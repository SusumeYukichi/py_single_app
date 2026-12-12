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


# 空リスト
new_list = []

# ======================================
# プログラム実行日 YYYY/MM/DD
date_obj = date.today()
today_obj = date_obj.strftime("%Y/%m/%d")
print(f"今日の日付:{today_obj}")

print(line_obj)

# 登録日 YYYY-MM-DD
print(f"用語の登録日:{date.today()}")

# ======================================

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

# ======================================

my_obj = """
    SELECT * FROM my_words;
"""

# ======================================


# ファイルパス 取得 (読込先・出力先)
def get_path(name="コマンドライン引数"):
    dir_path = Path(__file__).parent
    if sys.argv[1] == "db.sqlite" and sys.argv[2] == "db.txt":
        db_path, save_path = dir_path / sys.argv[1], dir_path / sys.argv[2]
        conn = sqlite3.connect(db_path, isolation_level=None)
        conn.execute(create_table_sql)
    else:
        info = f"{name}を設定してください."
        sys.exit(f"{info}プログラムを終了します.")

    return conn, save_path


# ========================================
# データベース操作に関するコード
# ========================================

word_list = [
    ("2026-11-29", "artificial intelligence", "人工知能", "インターネット"),
    ("2026-11-29", "mindfulness", "マインドフルネス", "ビジネス書"),
    ("2026-11-29", "-", "ペンフィールド情調オルガン", "小説"),
]


# Connection_objの取得
def get_db_obj(conn, name="既に用語は登録済です."):
    try:
        for word in word_list:
            conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word)

    except sqlite3.IntegrityError:
        print(f"{line_obj}\n{name}\n{line_obj}")


# ========================================
# 検索用語 リスト生成
# ========================================
def get_list_info(*args):
    for obj in args:
        list_obj = obj
        new_list.append(list_obj)


def get_common_info(func):

    return func(
        f"用語検索日:{today_obj}",
        line_obj,
    )


def get_search_list(search_obj):
    new_list.append("Google 完全一致 PDF 検索")
    for obj in search_obj:
        new_list.append(f'"{obj[1]}" "{obj[2]}"')
        new_list.append(f"{obj[2]} filetype:pdf")
        new_list.append(line_obj)
    new_list.append("Youtube 動画タイトル 検索")
    for obj in search_obj:
        new_list.append(f"【初心者向け】{obj[2]}")
        new_list.append(f"【要約】{obj[2]}")
        new_list.append(line_obj)

    for obj in search_obj:
        print(f"1.{obj[1]} | 2.{obj[2]}")
    new_list.append("情報整理・補足事項:")
    new_list.append("URL:")

    save_obj = "\n".join(new_list)
    return save_obj


# ========================================
# 保存処理に関するコード
# ========================================


# 保存処理の選択 数値入力
def write_file(save_obj, save_path, msg, name="ファイル出力"):
    try:
        print(f"{name}を開始したい場合は{msg}")
        task = input(">")
        if task == "1":
            info = f"{name} 開始."
            with open(save_path, "w", encoding="utf-8") as file:
                file.write(save_obj)
        else:
            info = f"{name} がキャンセルされました."
        print(info)

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください."
        sys.exit(f"{info}プログラムを終了します")


# ========================================
def get_save_obj():
    conn, save_path = get_path()
    get_db_obj(conn)
    search_obj = conn.execute(my_obj).fetchall()
    get_common_info(get_list_info)
    save_obj = get_search_list(search_obj)
    info = f"{line_obj}\n用語取得完了\n{line_obj}"
    print(info)
    write_file(save_obj, save_path, msg="1を入力してください")

    return conn


# ========================================
# 機能の集約
def main():
    conn = get_save_obj()
    conn.close()
    info = f"{line_obj}\nデータベース接続終了\n{line_obj}"
    sys.exit(info)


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
