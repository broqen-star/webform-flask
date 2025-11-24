FROM python:3.11-slim

# 作業ディレクトリ
WORKDIR /app

# 依存ファイルをコピー
COPY requirements.txt ./

# ライブラリインストール（キャッシュ効率化）
RUN pip install --no-cache-dir -r requirements.txt

# アプリコードをコピー
COPY . .

# Flask を 0.0.0.0 で起動
CMD ["python", "app.py"]
