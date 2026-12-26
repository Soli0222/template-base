# AGENTS.md

## プロジェクト概要

特定の言語や公開先を前提としない、リポジトリの最小構成。CI、Renovate、GitHub Release の設定を持つ。

## 設計境界

- 利用手順は [README.md](README.md)、検証の定義は [CI](.github/workflows/ci.yaml) と [設定チェッカー](scripts/check_config.py) が正本。
- initializer がある場合、生成先のプレースホルダー置換と初期化ファイルの削除を担当する。元テンプレートでは何もしない。生成時も `.github/workflows/` は書き換えず、`init.yaml` のみ削除する。
- リリース対象は `version.txt` と GitHub Release。公開済みの reusable workflow 参照を変更する場合は、呼び出し契約を確認する。

## 検証

- `python3 scripts/check_config.py`: ルートの JSON と `version.txt` を検証する。CI と pre-commit で実行する。
- initializer がある場合は `python3 .github/template/test_init.py` も実行する。生成先への置換、元テンプレートの非改変、残存 workflow のバイト一致を検証する。

## 外部認証なしのローカル QA

[README のローカル QA 手順](README.md#ローカル-qa)を使う。Python 3 と Git だけで検証でき、GitHub トークンや実データは不要。
