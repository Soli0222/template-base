# __APP_NAME__

`__REPOSITORY__` の開発用ベース。CI、Renovate、GitHub Release の最小構成を含む。

## 作成後

1. `Initialize repository` が成功し、この README の名前と初期化 workflow の削除を確認する。自動起動しなかった場合は Actions から手動実行する。
2. `gh repo edit __REPOSITORY__ --add-topic repo-baseline` で集中管理に参加する。テンプレートそのものには topic を付けない。
3. CI の成功を確認し、Conventional Commits で開発する。release PR は repo-baseline が日次で作り、CI 成功後に週次マージする。

App 鍵の登録は不要。release はこのリポジトリの GITHUB_TOKEN で作成する。管理から外すときは `repo-baseline` topic を外す。

このテンプレートは特定の言語や公開先を仮定しない。`version.txt` を release-please で更新し、GitHub Release だけを作成する。

## ローカル QA

リポジトリのルートで実行する。Python 3 と Git があれば、GitHub 認証、追加パッケージ、環境変数は不要。

```sh
python3 scripts/check_config.py
```

JSON と `version.txt` が正しければ終了コード 0。テンプレートまたは初期化前のリポジトリでは、initializer も検証する。

```sh
python3 .github/template/test_init.py
```

テストは一時ディレクトリだけで展開し、成功時に `OK` を表示する。停止するサービスはない。生成先では初期化後にこのテストファイルは削除される。

[Lefthook](https://lefthook.dev/installation/) を使う場合は、インストール後に `lefthook install` を一度実行する。コミット前の設定チェックは `lefthook run pre-commit` でも実行できる。
