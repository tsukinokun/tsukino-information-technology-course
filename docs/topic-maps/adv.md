# 高度情報技術編：シラバス案と回の対応

もとにした資料（2026年12月時点。どれも「案」）
- 科目A-1 共通 Ver.2.0.2／MG Ver.2.0.3／DA Ver.2.0.2／SY Ver.2.0.3
- 試験要綱 Ver.2.1.0：https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20261222.html
- シラバス案の一覧：https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20260630.html

正式版が出たら、この表を使って差分を確かめ、本文と frontmatter の `syllabus` を直す。

| 中分類 | 共通（第6部） | 専門（第7〜9部） | 土台になる基本情報の回 |
| --- | --- | --- | --- |
| 1 ビジネス変革の方法論 | adv-design | mg-innovation, mg-change | dx, tech-strategy |
| 2 経営戦略・デジタル戦略 | adv-strategy, adv-digital-strategy | mg-investment, sy-requirements | business-strategy, ppm, it-strategy, system-planning |
| 3 ビジネスモデル・プロセス | adv-strategy | mg-bizmodel, mg-marketing | marketing, business-process |
| 4 サービスマネジメント | （FEの範囲で足りる） | mg-service-design, mg-service-change, mg-service-ops, mg-continuity | sla, itil, availability |
| 5 プロジェクトマネジメント | （FEの範囲で足りる） | mg-pm-gov, mg-pm-team, mg-pm-schedule, mg-pm-cost, mg-pm-risk | pm-basics, wbs, arrow, evm, estimate |
| 6 デザインのアプローチ | adv-design | mg-bizmodel | hci |
| 7 マインド・スタンス | adv-howto | mg-change | how-to-study |
| 8 データマネジメント | adv-data-mgmt | da-strategy, da-governance, da-quality, da-metadata | db-basics |
| 9 データ分析・利活用 | adv-stats | da-analysis, da-statistics, da-regression, da-platform, da-pipeline | probability |
| 10 AI利活用 | adv-genai, adv-ethics | da-rag | dx |
| 11 経営・組織論 | adv-digital-strategy | mg-change, mg-pm-team | org, accounting |
| 12 ガバナンス・監査 | adv-sec-mgmt | mg-governance, mg-audit | audit, internal-control |
| 13 デジタルサービス・ツール | adv-digital-strategy | sy-physical | business-process, e-business |
| 14 システムの種類・構成 | adv-system | sy-embedded, sy-control, sy-reliability | system-config, performance |
| 15 クラウド | adv-cloud | sy-cloud, da-platform | cloud |
| 16 ネットワーク | adv-network | sy-net-lan, sy-net-routing, sy-net-wan, sy-net-ops | routing, subnet, wireless |
| 17 データベース | adv-db | da-modeling, da-distributed, da-sql | transaction, normalization, er, sql-join |
| 18 AI技術 | adv-ml, adv-genai | da-ml-eval, da-deep, da-rag | dx |
| 19 情報デザイン・メディア | adv-design | sy-web, da-analysis | hci, multimedia |
| 20 システムライフサイクル | adv-lifecycle | sy-requirements, sy-testing, sy-physical | requirements, design, testing |
| 21 開発・運用の方法論 | adv-methods | sy-architecture, sy-ddd, sy-cicd, sy-sre, sy-ai-dev | agile, dev-process |
| 22 アルゴリズム | adv-complexity | da-graph, da-dp | algorithm, tree, string-proc |
| 23 セキュリティの脅威 | adv-threats | sy-sec-web | threats, attacks-tech, attacks-human |
| 24 情報セキュリティマネジメント | adv-sec-mgmt | mg-continuity, mg-audit | isms |
| 25 セキュリティ対策 | adv-sec-tech, adv-sec-mgmt | sy-sec-infra | auth, crypto, signature, network-security |
| 26 セキュリティ実装・評価 | adv-sec-tech, adv-threats | sy-sec-web, sy-sec-infra | secure-dev, secb-web |
| 27 情報倫理・AI倫理 | adv-ethics | da-rag | compliance |
| 28 ビジネス関連法規 | adv-ethics | mg-law, mg-investment | ip-law, labor-law |
| 29 プライバシー法規 | adv-ethics | da-privacy | security-law |
| 30 セキュリティ法規 | （FEの範囲で足りる） | mg-law | security-law, compliance |

第10部（adv-a1-drill, mg-case, da-case, sy-case, adv-choose, adv-next）は、新しい知識を足さずに演習でまとめる。
