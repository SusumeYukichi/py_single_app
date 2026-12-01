import sys
from pathlib import Path

# ======================================

"""
<実行コマンド>
python3 app_02.py sample.txt output.txt
<詳細>
引数-2:読込先
引数-3:出力先
"""

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================


# ファイルパス 取得
def get_path():
    dir_path = Path(__file__).parent
    if sys.argv[1] == "sample.txt" and sys.argv[2] == "output.txt":
        file_path, save_path = dir_path / sys.argv[1], dir_path / sys.argv[2]
    else:
        sys.exit("コマンドライン引数を設定してください プログラムを終了します")

    return file_path, save_path


# ファイル読込
def read_file(file_path, name):
    try:
        with open(file_path, encoding="utf-8") as file:
            read_obj = file.read()
            print(f"{name} 完了")
            print(f"{line_obj}\n{read_obj}\n{line_obj}")

    # 例外処理 読込ファイル検証
    except FileNotFoundError:
        sys.exit("読込ファイルが存在しません プログラムを終了します.")

    return read_obj


# オブジェクトのlist型変換
def get_list_obj(read_obj):
    list_obj = read_obj.split("\n")

    return list_obj


# 記号追加処理
def get_new_list(list_obj, name):
    new_list = []
    for i, obj in enumerate(list_obj):
        lines = obj.replace("：", ":\n").replace("。", ".")
        print(f"{i + 1} {name} 実行")
        new_list.append(lines)
    print(f"{name} <すべて実行完了>")

    return new_list


# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = "\n".join(new_list)

    return new_obj


# ファイル出力
def write_file(save_obj, save_path, name):
    with open(save_path, "w", encoding="utf-8") as file:
        file.write(save_obj)
        print(f"{line_obj}\n{name} <完了>\n{line_obj}")


# ========================================
# プログラム実行結果
def get_save_obj():
    file_path, save_path = get_path()
    read_obj = read_file(file_path, "<ファイル読込>")
    list_obj = get_list_obj(read_obj)
    new_list = get_new_list(list_obj, "<データ整形処理>")
    save_obj = get_new_obj(new_list)
    write_file(save_obj, save_path, "<ファイル出力処理>")


# ========================================
# 機能の集約
def main():
    get_save_obj()


# ========================================
# プログラム実行
main()

# ======================================
# コマンドサンプル-1
# ======================================
"""
python3 app_02.py sample
python3 app_02.py sample.txt output
"""
