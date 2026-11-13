# フォルダは作らなくていいか

## 結論

今は、作らなくていい。フラット (全部1つの階層) でいい。
17ファイルくらいなら、フラットが一番見やすい。

## なぜ今はフラットでいいか

- ファイルが少ない (17ファイル)
- GitHub で一覧を見れば、全部見える
- フォルダを開く手間がない
- 老年世帯・家族が見ても、迷わない
- 開発者 (自分) も、どこにあるか迷わない

フォルダを作ると、かえって迷う。
「どのフォルダに入れたっけ?」になる。

## フォルダを作るタイミング - あとで、増えたら

ファイルが 30個を超えたら、フォルダを考える。
特に、PWA のコードが増えたら、フォルダを作る。

その時の形 (案):

```
digital-kuyo/
  README.md
  .gitignore
  serve.py
  docs/  ← 今の .md は、ここに移す
    ORDER.md
    STORAGE.md
    PHOTOS.md
    ...
  app/  ← PWA の HTML / JS / CSS は、ここに置く
    index.html
    ...
```

今は、こうしなくていい。
PWA のコードができてから、分けても遅くない。

## 今の形 - フラット

```
digital-kuyo/
  README.md
  ROLES.md
  SETUP.md
  ORDER.md
  STORAGE.md
  PHOTOS.md
  DISPLAY_CACHE.md
  DISPLAY_AGNOSTIC.md
  HOME_HUB.md
  SLIDESHOW.md
  ALL_IN_ONE.md
  GOOGLE.md
  AMAZON.md
  FOUR_MODES.md
  REMAINING.md
  serve.py
  .gitignore
```

これでいい。

## まとめ

- 今は、フォルダは作らない。フラットでいい
- 増えたら、あとで docs / app に分ければいい
- 今、フォルダを作るのは、手間だけ増える
