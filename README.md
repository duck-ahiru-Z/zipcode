# 郵便番号検索

郵便番号から住所を検索するStreamlitアプリです。検索には [zipcloud](https://zipcloud.ibsnet.co.jp/doc/api) のAPIを使います。

## 使い方

1. 郵便番号を入力します（例: `1000001`）。
2. 「検索」を押すと、取得した都道府県・市区町村・町域を表示します。
3. 該当結果がない場合は、その旨を表示します。

## ローカルで動かす

Python 3 を用意し、リポジトリのディレクトリで仮想環境を作成します。

```sh
python -m venv .venv
```

Windows PowerShell では `.venv\Scripts\Activate.ps1`、macOS / Linux では `source .venv/bin/activate` で有効にします。

```sh
python -m pip install -r requirements.txt requests
python -m streamlit run app2.py
```

`app2.py` はrequestsも直接利用するため、起動手順で明示的にインストールします。起動後、ターミナルに表示されるローカルURLを開きます。

## 通信と制約

入力した郵便番号は、Streamlitの実行先からzipcloud APIへ送信されます。ネットワーク接続が必要です。

複数の住所が返る場合は先頭の1件だけを表示します。通信タイムアウト・APIエラーに対する専用の例外処理や、入力値の事前検証はありません。

## 構成

- `app2.py`: 入力画面、APIへの問い合わせ、住所表示
- `requirements.txt`: Streamlitの依存定義
