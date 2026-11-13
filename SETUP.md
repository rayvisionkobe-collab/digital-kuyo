# セットアップ手順 - 初回だけ

## 1. GitHub で Private リポジトリを作る

1. https://github.com/new を開く
2. Repository name: `digital-kuyo`
3. **Private** を選ぶ (Public にしない)
4. 「Add a README file」はチェックしない (このファイルを使う)
5. Create repository

## 2. 管理用PCでフォルダを作る

```bash
mkdir -p ~/digital-kuyo/photos ~/digital-kuyo/data
cd ~/digital-kuyo
# ここに index.html / README.md / .gitignore / serve.py を置く
```

## 3. .gitignore が効いているか確認

```bash
cd ~/digital-kuyo
# ダミーの写真を置いてみる
touch photos/test.jpg
touch data/memorial-data.json
git status
# photos/ と data/ が表示されなければ OK
# 表示されたら push しない
```

## 4. 最初の push (コードだけ)

```bash
git init
git add index.html README.md .gitignore serve.py
git commit -m "init: digital kuyo PWA - code only"
git branch -M main
git remote add origin https://github.com/<あなた>/digital-kuyo.git
git push -u origin main
```

## 5. ローカルで動かす

```bash
python3 serve.py
# ブラウザで http://localhost:8000 を開く
```

## 6. 3台への同期 (写真だけ)

- 管理用PCの `photos/` を、自宅Wi-Fiで3台に同期する
- 方法: Syncthing / フォルダ共有 / USB のどれか1つ
- SH-03J / Note8 (Android 9) はインターネットに出さない。Wi-Fiは家の中だけ
- Fotoo は `photos/` をスライドショーで出す

## 7. バックアップ (ローカル)

- 管理用PCの `digital-kuyo/` 全体を、外付けHDD / USB にコピーする
- クラウドに写真・故人データを置かない
- バックアップは2つ持つ (PC + 外付け)
