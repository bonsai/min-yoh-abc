# 民謡ABC（min-yoh-abc）— monorepo

ZINE MIN'YO ABC とその周辺制作物の monorepo（2026-11-30 再編）。民謡ABCの正本はこのリポジトリ。

## 構成

| 置き場 | 内容 |
|---|---|
| `zine/` | 本誌 ZINE MIN'YO ABC（`zine-data.json` が正本、ビルドスクリプト、原稿、成果物） |
| `receipt/` | 号外レシート／まきもの（ReceiptLine 正本、A3割り付け、印刷アニメ） |
| `content/` | クイズ・企画書・原稿記録（安来節・おてもやん・江州音頭ほか） |
| `docs/` | 提案・方針ドキュメント（アーカイブ） |
| `index.html` | 案内ページ（GitHub Pages で公開） |

## 正本ルール

- 民謡ABC（本誌・号外・コンテンツ）の正本はこの repo に置く。
- neo-minyo-land は民謡全体のハブとして別に存続する。ABC の成果物はここを正とし、land 側の `editorial/` は移行元（今後の編集はここで行う）。
- 民謡レーダー（bonsai/kaidou-minyou）は別アプリのため対象外。

## 経緯

- 2026-10-12 リポジトリ作成（民謡の書誌・教材／出版プロジェクト）
- 2026-11-05 zine 企画書・原稿メモを追加
- 2026-11-08 neo-minyo-land をハブとする再編で land へ統合（この repo は移転案内のみに）
- 2026-11-30 民謡ABC専用の monorepo として再編。本誌（land `editorial/zine/`）・レシート（bonsai/minyo-abc-receipt）・コンテンツ（land `editorial/`）を集約

## 関連repo（疎結合の連携）

民謡の4repoはコードをimportし合わず、契約とリンクだけでつながる。役割分担と共有契約は [RELATED.md](RELATED.md) を参照（登録簿と契約の正本はハブ neo-minyo-land の docs/repo-map）。
