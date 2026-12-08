# Graph Report - homerum--website  (2026-12-08)

## Corpus Check
- 145 files · ~202,045 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 52 file(s) not represented in the graph (top: .csv 38, (none) 7, .woff2 4)
- WARNING: 52 of 242 files seen (21%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1395 nodes · 2780 edges · 101 communities (53 shown, 48 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 185 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `da0b0a76`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- swiper-bundle.min.js
- .handle
- ModelAdmin
- pathlib
- validate_data.py
- site_tags.py
- seed_site.py
- core/views.py
- os
- glightbox.min.js
- core/models.py
- format_tokens_css
- rewards/views.py
- core/admin.py
- format_preview_html
- _TagCollector
- design_system.py
- DesignSystemGenerator
- UI/UX Pro Max - Design Intelligence
- dealers/views.py
- format_ascii_box
- .generate
- test_design_system_preview.py
- core.py
- preview.py
- dealers/forms.py
- ProductAdmin
- BM25
- search
- read_rows
- TestWebStackFreshness
- Ponytail Help
- Homerum web sitesi: eksikler ve yapılacaklar
- _style_is_dark_primary
- TestSearchDomains
- django_apps
- Pre-Delivery Checklist (canonical — the only one)
- Quick Reference
- detect_domain
- write_preview_html
- TestDomainDetection
- RtlFilterTest
- _select_palette_for_mode
- test_core.py
- _contrast_ratio
- resolve_preview_locale
- DesignSystemGenerator
- test_text_layout_resilience.py
- SiteCSPMiddleware
- _normalize
- format_markdown
- ._resolve_style
- TestStyleTaxonomy
- django_db
- Homerum web sitesi
- TestChineseTypographySelection
- Frontend Design
- ponytail-audit/SKILL.md
- TestThresholdGate
- TestSearchCliOptions
- _row_identities
- CatalogSummaryLineEndingsTest
- Ponytail Gain
- split_values
- TokenCliTest
- ponytail-review/SKILL.md
- TestCjkProductSearchAliases
- TestBm25CoreBehavior
- TestStackFlagWithDesignSystem
- TestMetricMath
- RtlCliTest
- Ponytail
- _flatten_tokens
- ponytail-debt/SKILL.md
- TestFixtureValidation
- _filter_anti_patterns_for_mode
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- cloudflare-ips.sh
- setup.sh
- update.sh
- manage.py
- test_design_system_mode.py
- test_skill_script_paths.py
- TestTokenizer
- read_rows

## God Nodes (most connected - your core abstractions)
1. `DesignSystemGenerator` - 58 edges
2. `generate_design_system()` - 34 edges
3. `format_preview_html()` - 28 edges
4. `ne` - 26 edges
5. `c()` - 25 edges
6. `SiteSettings` - 23 edges
7. `p()` - 23 edges
8. `e()` - 22 edges
9. `a()` - 21 edges
10. `o()` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Command` --uses--> `ProductGroup`  [INFERRED]
  core/management/commands/seed_site.py → catalog/models.py
- `apply()` --uses--> `SiteSettings`  [INFERRED]
  dealers/views.py → core/models.py
- `request_gift()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `_require_enabled()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `index()` --uses--> `HomiCharacter`  [INFERRED]
  rewards/views.py → core/models.py

## Import Cycles
- None detected.

## Communities (101 total, 48 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (42): m, Me(), a(), b(), c(), D(), O(), Ce() (+34 more)

### Community 1 - ".handle"
Cohesion: 0.06
Nodes (9): read_ambient_rows(), TestAmbientMotionPresets, CatalogRefreshTest, TestFormErrorHandling, ux_rows(), TestImeGuidance, TestMapGuidance, _rows() (+1 more)

### Community 2 - "ModelAdmin"
Cohesion: 0.10
Nodes (9): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, InfoCardAdmin, InstagramPostAdmin, PageAdmin, SiteSettingsAdmin, StatAdmin (+1 more)

### Community 4 - "validate_data.py"
Cohesion: 0.06
Nodes (45): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, TestLandingAndStackContract, _catalog_date() (+37 more)

### Community 5 - "site_tags.py"
Cohesion: 0.05
Nodes (22): campaign_whatsapp(), directions_url(), field(), homi_src(), icon(), instagram_url(), map_embed_url(), place_url() (+14 more)

### Community 6 - "seed_site.py"
Cohesion: 0.07
Nodes (19): Campaign, Meta, Product, Meta, dashboard_callback(), _is_placeholder(), optimize_image_field(), OptimizedImagesMixin (+11 more)

### Community 7 - "core/views.py"
Cohesion: 0.07
Nodes (20): CampaignQuerySet, ProductGroup, Meta, tr_slugify(), group_detail(), group_list(), InfoCard, Meta (+12 more)

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "core/models.py"
Cohesion: 0.12
Nodes (6): site(), MaintenanceModeMiddleware, SingletonModel, Meta, SiteSettings, Meta

### Community 11 - "format_tokens_css"
Cohesion: 0.10
Nodes (11): build_design_tokens(), format_tokens_css(), generate_design_system(), _root_block(), TestPreviewNoScriptInjectionInCss, DarkModeTokenTest, GenerateTokensRoundTripTest, _node_available() (+3 more)

### Community 12 - "rewards/views.py"
Cohesion: 0.08
Nodes (20): client_ip(), Coupon, Meta, CouponBatch, Meta, GiftRequest, Meta, new_code() (+12 more)

### Community 13 - "core/admin.py"
Cohesion: 0.09
Nodes (9): ProductImageInline, ProductInline, ProductImage, Meta, thumb(), GiftRequestInline, new_gift_badge(), StarTransactionInline (+1 more)

### Community 15 - "_TagCollector"
Cohesion: 0.17
Nodes (3): _parse(), _TagCollector, TestPreviewStructure

### Community 16 - "design_system.py"
Cohesion: 0.08
Nodes (14): _char_display_width(), _css_font_family(), _detect_page_type(), format_page_override_md(), format_tokens_dtcg(), _generate_intelligent_overrides(), persist_design_system(), _split_word_to_width() (+6 more)

### Community 17 - "DesignSystemGenerator"
Cohesion: 0.14
Nodes (4): _palette_is_dark(), _relative_luminance(), TestEndToEndCoherence, TestLuminance

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "dealers/views.py"
Cohesion: 0.15
Nodes (6): notify_new_application(), is_enabled(), site_key(), verify(), apply(), thanks()

### Community 20 - "format_ascii_box"
Cohesion: 0.23
Nodes (7): ansi_ljust(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), section_header(), TestAnsiDisplayWidth

### Community 21 - ".generate"
Cohesion: 0.10
Nodes (7): _light_mode_search_query(), _matches_phrase(), _pattern_is_landing(), _query_wants_app_shell(), _query_wants_dense_style(), _resolve_dial(), TestDensityAndAppShellCoherence

### Community 22 - "test_design_system_preview.py"
Cohesion: 0.17
Nodes (4): _run_search(), TestPreviewCli, TestPreviewDarkMode, TestPreviewEscaping

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _exact_stack_identifier(), _normalize_rtl_level(), _passes_threshold(), _query_coverage(), _rtl_row_filter(), _suggest_terms(), _synonym_rule()

### Community 24 - "preview.py"
Cohesion: 0.20
Nodes (8): _attr(), _css_color(), _css_font(), _format_ratio(), _google_fonts_href(), _is_dark(), _text(), _wcag_level()

### Community 25 - "dealers/forms.py"
Cohesion: 0.11
Nodes (10): DealerApplicationForm, Meta, BusinessType, Meta, DealerApplication, Meta, Region, Meta (+2 more)

### Community 26 - "ProductAdmin"
Cohesion: 0.19
Nodes (3): CampaignAdmin, ProductAdmin, ProductGroupAdmin

### Community 27 - "BM25"
Cohesion: 0.17
Nodes (3): BM25, _get_bm25(), _suggest_identities()

### Community 28 - "search"
Cohesion: 0.19
Nodes (9): _exact_match_diagnostic(), _load_rows_or_empty(), _project_row(), search(), _search_csv(), _search_csv_detailed(), search_stack(), _style_search_destination() (+1 more)

### Community 29 - "read_rows"
Cohesion: 0.15
Nodes (6): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action(), read_rows(), TestReasoningContract

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "Homerum web sitesi: eksikler ve yapılacaklar"
Cohesion: 0.20
Nodes (9): 1. Sitede görünen yer tutucular (yayından önce düzelmeli), 2. Homerum'dan gelecek bilgi ve görseller, 3. Dış kurulumlar (hesaplar), 4. Geliştirme, 5. Yol haritası (dokümanın 7. bölümü), Bilgi/hesap bekleyenler, Homerum web sitesi: eksikler ve yapılacaklar, Kararlar (+1 more)

### Community 33 - "_style_is_dark_primary"
Cohesion: 0.19
Nodes (5): _query_wants_dark(), _resolve_color_mode(), _style_is_dark_primary(), _style_suits_light_mode(), TestModeResolution

### Community 35 - "django_apps"
Cohesion: 0.12
Nodes (5): CatalogConfig, CoreConfig, DealersConfig, RewardsConfig, TeamConfig

### Community 36 - "Pre-Delivery Checklist (canonical — the only one)"
Cohesion: 0.15
Nodes (12): Accessibility, Common Rules for Professional UI + Pre-Delivery Checklist, Icons & Visual Elements, Interaction, Interaction (App), Layout, Layout & Spacing, Light/Dark Mode (+4 more)

### Community 37 - "Quick Reference"
Cohesion: 0.15
Nodes (12): 10. Charts & Data (LOW), 1. Accessibility (CRITICAL), 2. Touch & Interaction (CRITICAL), 3. Performance (HIGH), 4. Style Selection (HIGH), 5. Layout & Responsive (HIGH), 6. Typography & Color (MEDIUM), 7. Animation (MEDIUM) (+4 more)

### Community 38 - "detect_domain"
Cohesion: 0.18
Nodes (8): _contains_phrase(), detect_domain(), _domain_keywords(), _file_signature(), _load_csv(), _load_csv_snapshot(), _load_product_keywords(), _rewrite_query_for_domain()

### Community 39 - "write_preview_html"
Cohesion: 0.20
Nodes (4): safe_slug(), _write_persisted_file(), preview_destination(), write_preview_html()

### Community 42 - "_select_palette_for_mode"
Cohesion: 0.23
Nodes (4): _derive_dark_palette(), _derive_light_palette(), _select_palette_for_mode(), TestPaletteSelection

### Community 44 - "_contrast_ratio"
Cohesion: 0.22
Nodes (5): _button_outline_text_color(), _contrast_ratio(), format_master_md(), _role_contrast(), TestPreviewContrast

### Community 45 - "resolve_preview_locale"
Cohesion: 0.17
Nodes (5): _chinese_script(), _infer_chinese_lang(), resolve_preview_locale(), TestChineseScriptInference, TestTraditionalChineseAliases

### Community 46 - "DesignSystemGenerator"
Cohesion: 0.19
Nodes (3): DesignSystemGenerator, TestReasoningMatch, TestMapProductTypes

### Community 47 - "test_text_layout_resilience.py"
Cohesion: 0.20
Nodes (3): read_rows(), TestTextLayoutDataContracts, TestTextLayoutRetrieval

### Community 49 - "_normalize"
Cohesion: 0.22
Nodes (4): _legacy_successor_guidance(), _normalize(), _stack_query_requests_legacy(), _stack_row_filter()

### Community 50 - "format_markdown"
Cohesion: 0.24
Nodes (3): format_markdown(), _mode_support_labels(), TestLightResultOutputCoherence

### Community 53 - "django_db"
Cohesion: 0.13
Nodes (7): Migration, Migration, Migration, Migration, Migration, Migration, Migration

### Community 54 - "Homerum web sitesi"
Cohesion: 0.22
Nodes (8): Cloudflare ayarları, Geliştirme araçları (Claude Code), Güvenlik, Homerum web sitesi, Klasör yapısı, Neler var?, Sunucuya kurulum (Ubuntu 24.04 VPS), Yerelde çalıştırma (Windows)

### Community 56 - "Frontend Design"
Cohesion: 0.29
Nodes (6): Design principles, Frontend Design, Ground your designs in the subject matter, More on writing in design, Process: plan, review against the brief, build, critique, Restraint and self-critique

### Community 57 - "ponytail-audit/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Map first, 2. Look for, 3. Check before you report, 4. Output

### Community 60 - "_row_identities"
Cohesion: 0.33
Nodes (3): _exact_row_identity(), _row_identities(), _style_identity()

### Community 62 - "Ponytail Gain"
Cohesion: 0.40
Nodes (4): Boundaries, Honesty boundary, Ponytail Gain, Scoreboard

### Community 63 - "split_values"
Cohesion: 0.47
Nodes (3): split_values(), style_identities(), TestStyleIdentityContract

### Community 66 - "ponytail-review/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Understand first, 2. Look for, 3. Check before you report, 4. Output

### Community 72 - "Ponytail"
Cohesion: 0.40
Nodes (4): Before you write, Levels, Ponytail, The smallest complete change

### Community 74 - "ponytail-debt/SKILL.md"
Cohesion: 0.50
Nodes (3): Boundaries, Output, Scan

### Community 96 - "test_skill_script_paths.py"
Cohesion: 0.38
Nodes (3): resolve(), shipped_invocations(), SkillScriptPathsTest

## Knowledge Gaps
- **48 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DesignSystemGenerator` connect `DesignSystemGenerator` to `._multi_domain_search`, `pathlib`, `format_tokens_css`, `test_core.py`, `resolve_preview_locale`, `format_preview_html`, `design_system.py`, `DesignSystemGenerator`, `format_markdown`, `._resolve_style`, `.generate`, `TestChineseTypographySelection`, `read_rows`, `test_design_system_mode.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `DesignSystemGenerator` (e.g. with `TestChineseTypographySelection` and `TestReasoningMatch`) actually correct?**
  _`DesignSystemGenerator` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07527853056308341 - nodes in this community are weakly interconnected._
- **Why does `SiteSettings` connect `core/models.py` to `ModelAdmin`, `seed_site.py`, `core/views.py`, `rewards/views.py`, `core/admin.py`, `dealers/views.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `.handle` be split into smaller, more focused modules?**
  _Cohesion score 0.06033182503770739 - nodes in this community are weakly interconnected._
- **Why does `StarCard` connect `rewards/views.py` to `core/admin.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `ModelAdmin` be split into smaller, more focused modules?**
  _Cohesion score 0.09852216748768473 - nodes in this community are weakly interconnected._