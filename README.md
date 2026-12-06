# 民謡ABC（min-yoh-abc）— monorepo

ZINE MIN'YO ABC とその周辺制作物の monorepo（2026-11-30 再編）。民謡ABCの正本はこのリポジトリ。

## 構成

| 置き場 | 内容 |
|---|---|
| `content/` | 原稿・資料の源泉（クイズ・企画書・原稿記録、寄稿 `columns/`、画像・資料 PDF `assets/`） |
| `products/zine/` | 本誌 ZINE MIN'YO ABC（`zine-data.json` が正本、ビルドスクリプト、原稿、成果物） |
| `products/receipt/` | 号外レシート／まきもの（ReceiptLine 正本、A3割り付け、印刷アニメ、寄稿依頼 `requests/`） |
| `docs/` | 提案・方針ドキュメント（アーカイブ） |
| `publish/` | 公開物の最終形（ビルド成果物のリリース置き場） |
| `index.html` | 案内ページ（GitHub Pages で公開） |

外部から頂いた素材・旧版ファイルは `_archive/`（git 管理外）に退避。

## 正本ルール

- 民謡ABC（本誌・号外・コンテンツ）の正本はこの repo に置く。
- neo-minyo-land は民謡全体のハブとして別に存続する。ABC の成果物はここを正とし、land 側の `editorial/` は移行元（今後の編集はここで行う）。
- 民謡レーダー（bonsai/kaidou-minyou）は別アプリのため対象外。

## 経緯

- 2026-10-12 リポジトリ作成（民謡の書誌・教材／出版プロジェクト）
- 2026-11-05 zine 企画書・原稿メモを追加
- 2026-11-08 neo-minyo-land をハブとする再編で land へ統合（この repo は移転案内のみに）
- 2026-11-30 民謡ABC専用の monorepo として再編。本誌（land `editorial/zine/`）・レシート（bonsai/minyo-abc-receipt）・コンテンツ（land `editorial/`）を集約

