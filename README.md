# 📁 Webスクレイピングポートフォリオ

![GitHub repo size](https://img.shields.io/github/repo-size/FumiyaUeda/web-scraping-portfolio) ![GitHub stars](https://img.shields.io/github/stars/FumiyaUeda/web-scraping-portfolio?style=social) ![GitHub license](https://img.shields.io/github/license/FumiyaUeda/web-scraping-portfolio)

Python を用いてチャレンジ形式で進めたスクレイピングとデータ分析のサンプル集です。GitHub Actions 通知や Docker 化など、実践的な開発フローを含みます。

---

## 🌟 目次
1. [プロジェクト概要](#プロジェクト概要)
2. [フォルダ構成](#フォルダ構成)
3. [前提環境](#前提環境)
4. [セットアップ手順](#セットアップ手順)
5. [チャレンジ一覧](#チャレンジ一覧)
6. [Docker 実行例 (任意)](#docker-実行例-任意)
7. [ライセンス](#ライセンス)

---

## 📌 プロジェクト概要
- **目的**：各種ウェブサイトおよび REST API からデータを取得し、整形・可視化までを行う一連のワークフロー習得。
- **習得スキル**：Selenium、aiohttp / asyncio、JSON Schema バリデーション、Pandas、Matplotlib、Docker、GitHub Actions

---

## 📂 フォルダ構成
```text
├── .venv/                                 # Python 仮想環境
├── .github/workflows/                    # GitHub Actions CI 設定
├── challenges/
│   ├── challenge01_static/              # 静的 HTML スクレイピング
│   ├── challenge02_pagination/          # ページネーション対応スクレイピング
│   ├── challenge03_dynamic/             # 動的レンダリング対応スクレイピング
│   ├── challenge04_infinite_scroll/     # 無限スクロール対応スクレイピング
│   ├── challenge05_login/               # ログイン必須サイトのスクレイピング
│   ├── challenge06_captcha/             # CAPTCHA 処理 PoC
│   ├── challenge07_api/                 # REST API 並列取得
│   │   └── scrape_api.py                # API 取得＆CSV出力スクリプト
│   └── challenge08_analysis/            # データ分析＆可視化
│       └── run_analysis.py             # 分析スクリプト
├── data/
│   ├── raw/                             # 取得した生データ
│   │   └── challenge07_api/
│   └── processed/                       # 分析・可視化後の成果物
│       └── challenge08_analysis/
├── drivers/                             # WebDriver 実行ファイル
├── requirements.txt                     # Python パッケージ一覧
└── README.md                            # プロジェクト概要 / インストール手順
```

---

## 🛠️ 前提環境
- Python 3.11
- Git
- Docker (任意)
- Windows / macOS / Linux

---

## ⚙️ セットアップ手順
1. **リポジトリをクローン**
   ```bash
   git clone git@github.com:FumiyaUeda/web-scraping-portfolio.git
   cd web-scraping-portfolio
   ```
2. **仮想環境の作成＆有効化**
   ```bash
   python -m venv .venv
   # Windows
   .\.venv\Scripts\activate.bat
   # macOS/Linux
   source .venv/bin/activate
   ```
3. **依存パッケージのインストール**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🏆 チャレンジ一覧
| No | チャレンジ                                  | 説明                                    | フォルダ                               |
|----|---------------------------------------------|----------------------------------------|----------------------------------------|
| 01 | 静的 HTML スクレイピング                    | BeautifulSoup で静的ページを解析      | `challenges/challenge01_static/`     |
| 02 | ページネーション対応                        | 複数ページからデータ収集               | `challenges/challenge02_pagination/` |
| 03 | 動的レンダリング対応                        | Selenium で JS 描画後の取得            | `challenges/challenge03_dynamic/`    |
| 04 | 無限スクロール対応                          | スクロールを自動化して全記事抽出       | `challenges/challenge04_infinite_scroll/` |
| 05 | ログイン必須サイトのスクレイピング          | 認証付きサイトへのログイン処理         | `challenges/challenge05_login/`      |
| 06 | CAPTCHA 処理 PoC                            | 2Captcha API・Docker 連携             | `challenges/challenge06_captcha/`    |
| 07 | REST API 並列取得                           | aiohttp + asyncio + JSON Schema 検証  | `challenges/challenge07_api/`        |
| 08 | データ分析＆可視化                          | Pandas・Matplotlib で集計・可視化      | `challenges/challenge08_analysis/`   |

---

## 🐳 Docker 実行例 (チャレンジ07)
1. **イメージのビルド**
   ```bash
   cd challenges/challenge07_api
   docker build -t challenge07_api .
   ```
2. **コンテナ実行**
   ```bash
   docker run --rm \
     -v "${PWD}/data/raw/challenge07_api:/app/data/raw/challenge07_api" \
     challenge07_api
   ```

---

## 📄 ライセンス
MIT License
