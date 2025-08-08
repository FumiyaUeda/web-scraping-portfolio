import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# Set Japanese font for matplotlib
mpl.rcParams['font.family'] = 'Meiryo'
mpl.rcParams['axes.unicode_minus'] = False

# 1. ディレクトリ設定
RAW_DIR       = os.path.abspath("data/raw/challenge07_api")
PROCESSED_DIR = os.path.abspath("data/processed/challenge08_analysis")
os.makedirs(PROCESSED_DIR, exist_ok=True)

# 2. CSV 読み込み
posts    = pd.read_csv(f"{RAW_DIR}/posts.csv",    encoding="utf-8-sig")
comments = pd.read_csv(f"{RAW_DIR}/comments.csv", encoding="utf-8-sig")
users    = pd.read_csv(f"{RAW_DIR}/users.csv",    encoding="utf-8-sig")

# 3. サンプル集計例：ユーザー別投稿数
user_post_counts = posts.groupby("userId").size()

# 4. 可視化例：ユーザー別投稿数の棒グラフ
plt.figure(figsize=(8, 4))
user_post_counts.plot(kind="bar")
plt.title("ユーザー別投稿数")
plt.xlabel("userId")
plt.ylabel("投稿数")
plt.tight_layout()
plt.savefig(f"{PROCESSED_DIR}/user_post_counts.png")
print("Saved user_post_counts.png")

# 5. 集計結果を CSV に出力
user_post_counts.to_csv(f"{PROCESSED_DIR}/user_post_counts.csv", header=["count"])
print("Saved user_post_counts.csv")
