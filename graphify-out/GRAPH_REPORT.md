# Graph Report - homerum--website  (2026-12-07)

## Corpus Check
- 132 files · ~196,171 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 48 file(s) not represented in the graph (top: .csv 38, (none) 7, .example 1)
- WARNING: 48 of 219 files seen (22%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1285 nodes · 2557 edges · 96 communities (52 shown, 44 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 172 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- swiper-bundle.min.js
- .handle
- ModelAdmin
- pathlib
- validate_data.py
- site_tags.py
- core/models.py
- core/views.py
- os
- glightbox.min.js
- core/models.py
- format_tokens_css
- test_core_data_quality.py
- core/admin.py
- format_preview_html
- django_urls
- design_system.py
- DesignSystemGenerator
- UI/UX Pro Max - Design Intelligence
- dealers/views.py
- format_ascii_box
- .generate
- test_design_system_preview.py
- core.py
- test_data_contracts.py
- dashboard.py
- ProductAdmin
- BM25
- search
- read_rows
- TestWebStackFreshness
- Ponytail Help
- search_stack
- _style_is_dark_primary
- TestSearchDomains
- django_apps
- Pre-Delivery Checklist (canonical — the only one)
- Quick Reference
- detect_domain
- safe_slug
- TestDomainDetection
- RtlFilterTest
- _select_palette_for_mode
- test_design_system_tokens.py
- _contrast_ratio
- resolve_preview_locale
- DesignSystemGenerator
- test_text_layout_resilience.py
- middleware.py
- _stack_row_filter
- format_markdown
- TestGeneratedCatalogContract
- _detect_page_type
- catalog/migrations/0001_initial.py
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
- TestTraditionalChineseAliases
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- cloudflare-ips.sh
- setup.sh
- update.sh
- manage.py
- TestDiagnosticsContracts

## God Nodes (most connected - your core abstractions)
1. `DesignSystemGenerator` - 58 edges
2. `generate_design_system()` - 34 edges
3. `format_preview_html()` - 28 edges
4. `ne` - 26 edges
5. `c()` - 25 edges
6. `p()` - 23 edges
7. `e()` - 22 edges
8. `a()` - 21 edges
9. `o()` - 21 edges
10. `ProductGroup` - 20 edges

## Surprising Connections (you probably didn't know these)
- `apply()` --uses--> `SiteSettings`  [INFERRED]
  dealers/views.py → core/models.py
- `dashboard_callback()` --uses--> `Product`  [INFERRED]
  core/dashboard.py → catalog/models.py
- `Command` --uses--> `Product`  [INFERRED]
  core/management/commands/seed_site.py → catalog/models.py
- `ProductGroupSitemap` --uses--> `ProductGroup`  [INFERRED]
  core/sitemaps.py → catalog/models.py
- `DealerApplicationForm` --uses--> `ProductGroup`  [INFERRED]
  dealers/forms.py → catalog/models.py

## Import Cycles
- None detected.

## Communities (96 total, 44 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (42): m, Me(), a(), b(), c(), D(), O(), Ce() (+34 more)

### Community 1 - ".handle"
Cohesion: 0.05
Nodes (10): read_ambient_rows(), TestAmbientMotionPresets, CatalogRefreshTest, TestLandingAndStackContract, TestFormErrorHandling, ux_rows(), TestImeGuidance, TestMapGuidance (+2 more)

### Community 2 - "ModelAdmin"
Cohesion: 0.10
Nodes (9): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, InfoCardAdmin, InstagramPostAdmin, PageAdmin, SiteSettingsAdmin, StatAdmin (+1 more)

### Community 4 - "validate_data.py"
Cohesion: 0.12
Nodes (30): _catalog_date(), _check_app_interface_contract(), _check_catalog_contract(), _check_catalog_summary(), _check_chart_contract(), _check_color_contract(), _check_core_data_contract(), _check_file() (+22 more)

### Community 5 - "site_tags.py"
Cohesion: 0.10
Nodes (18): campaign_whatsapp(), directions_url(), field(), homi_src(), icon(), instagram_url(), map_embed_url(), place_url() (+10 more)

### Community 6 - "core/models.py"
Cohesion: 0.08
Nodes (15): CampaignQuerySet, tr_slugify(), optimize_image_field(), OptimizedImagesMixin, Meta, Migration, HomeSection, Meta (+7 more)

### Community 7 - "core/views.py"
Cohesion: 0.11
Nodes (19): Campaign, Meta, ProductGroup, Meta, group_detail(), group_list(), Command, HomiCharacter (+11 more)

### Community 8 - "os"
Cohesion: 0.12
Nodes (4): _write_persisted_file(), write_preview_html(), env_bool(), env_list()

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "core/models.py"
Cohesion: 0.14
Nodes (7): site(), Page, Meta, SingletonModel, Meta, SiteSettings, Meta

### Community 11 - "format_tokens_css"
Cohesion: 0.09
Nodes (12): build_design_tokens(), format_tokens_css(), format_tokens_dtcg(), generate_design_system(), persist_design_system(), _root_block(), TestPersistence, DarkModeTokenTest (+4 more)

### Community 12 - "test_core_data_quality.py"
Cohesion: 0.14
Nodes (11): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, _check_typography_contract(), _configured_font_names(), contrast_ratio() (+3 more)

### Community 13 - "core/admin.py"
Cohesion: 0.09
Nodes (9): ProductImageInline, ProductInline, Product, Meta, ProductImage, Meta, thumb(), new_application_badge() (+1 more)

### Community 14 - "format_preview_html"
Cohesion: 0.12
Nodes (11): _attr(), _css_color(), _css_font(), format_preview_html(), _format_ratio(), _google_fonts_href(), _is_dark(), _text() (+3 more)

### Community 15 - "django_urls"
Cohesion: 0.11
Nodes (3): ProductGroupSitemap, StaticSitemap, robots_txt()

### Community 16 - "design_system.py"
Cohesion: 0.07
Nodes (14): _char_display_width(), _css_font_family(), _derive_light_palette(), _light_mode_search_query(), _matches_phrase(), _pattern_is_landing(), _query_wants_app_shell(), _query_wants_dense_style() (+6 more)

### Community 17 - "DesignSystemGenerator"
Cohesion: 0.14
Nodes (4): _palette_is_dark(), _relative_luminance(), TestEndToEndCoherence, TestLuminance

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "dealers/views.py"
Cohesion: 0.12
Nodes (8): DealerApplicationForm, Meta, notify_new_application(), is_enabled(), verify(), apply(), client_ip(), thanks()

### Community 20 - "format_ascii_box"
Cohesion: 0.15
Nodes (9): ansi_ljust(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), hex_to_ansi(), section_header(), TestAnsiDisplayWidth (+1 more)

### Community 21 - ".generate"
Cohesion: 0.15
Nodes (3): _collect_dial_conflicts(), _style_is_blur_heavy(), TestDensityAndAppShellCoherence

### Community 22 - "test_design_system_preview.py"
Cohesion: 0.09
Nodes (7): _parse(), _run_search(), _TagCollector, TestPreviewCli, TestPreviewDarkMode, TestPreviewEscaping, TestPreviewStructure

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _normalize_rtl_level(), _passes_threshold(), _query_coverage(), _rtl_row_filter(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 24 - "test_data_contracts.py"
Cohesion: 0.21
Nodes (5): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action(), _check_reasoning_contract()

### Community 25 - "dashboard.py"
Cohesion: 0.21
Nodes (6): dashboard_callback(), _is_placeholder(), DealerApplication, Meta, TeamMember, Meta

### Community 26 - "ProductAdmin"
Cohesion: 0.19
Nodes (3): CampaignAdmin, ProductAdmin, ProductGroupAdmin

### Community 27 - "BM25"
Cohesion: 0.11
Nodes (4): BM25, _get_bm25(), _suggest_identities(), TestTokenizer

### Community 28 - "search"
Cohesion: 0.22
Nodes (8): _contains_phrase(), detect_domain(), _exact_match_diagnostic(), _normalize(), _rewrite_query_for_domain(), search(), _search_csv(), _search_csv_detailed()

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 33 - "_style_is_dark_primary"
Cohesion: 0.10
Nodes (6): _query_wants_dark(), _resolve_color_mode(), _style_is_dark_primary(), _style_suits_light_mode(), TestModeResolution, TestStyleTaxonomy

### Community 35 - "django_apps"
Cohesion: 0.15
Nodes (4): CatalogConfig, CoreConfig, DealersConfig, TeamConfig

### Community 36 - "Pre-Delivery Checklist (canonical — the only one)"
Cohesion: 0.15
Nodes (12): Accessibility, Common Rules for Professional UI + Pre-Delivery Checklist, Icons & Visual Elements, Interaction, Interaction (App), Layout, Layout & Spacing, Light/Dark Mode (+4 more)

### Community 37 - "Quick Reference"
Cohesion: 0.15
Nodes (12): 10. Charts & Data (LOW), 1. Accessibility (CRITICAL), 2. Touch & Interaction (CRITICAL), 3. Performance (HIGH), 4. Style Selection (HIGH), 5. Layout & Responsive (HIGH), 6. Typography & Color (MEDIUM), 7. Animation (MEDIUM) (+4 more)

### Community 38 - "detect_domain"
Cohesion: 0.22
Nodes (6): _domain_keywords(), _file_signature(), _load_csv(), _load_csv_snapshot(), _load_product_keywords(), _load_rows_or_empty()

### Community 41 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 44 - "_contrast_ratio"
Cohesion: 0.18
Nodes (6): _button_outline_text_color(), _contrast_ratio(), _derive_dark_palette(), format_master_md(), _role_contrast(), TestPreviewContrast

### Community 45 - "resolve_preview_locale"
Cohesion: 0.22
Nodes (4): _chinese_script(), _infer_chinese_lang(), resolve_preview_locale(), TestChineseScriptInference

### Community 46 - "DesignSystemGenerator"
Cohesion: 0.15
Nodes (3): DesignSystemGenerator, TestReasoningMatch, TestMapProductTypes

### Community 47 - "test_text_layout_resilience.py"
Cohesion: 0.20
Nodes (3): read_rows(), TestTextLayoutDataContracts, TestTextLayoutRetrieval

### Community 50 - "format_markdown"
Cohesion: 0.15
Nodes (5): _filter_anti_patterns_for_mode(), format_markdown(), _mode_support_labels(), TestAntiPatternGating, TestLightResultOutputCoherence

### Community 52 - "_detect_page_type"
Cohesion: 0.28
Nodes (5): _detect_page_type(), format_page_override_md(), _generate_intelligent_overrides(), test_keywords_inside_other_words_do_not_match(), test_whole_words_and_plurals_still_match()

### Community 54 - "Homerum web sitesi"
Cohesion: 0.22
Nodes (8): Cloudflare ayarları, Geliştirme araçları (Claude Code), Güvenlik, Homerum web sitesi, Klasör yapısı, Neler var?, Sunucuya kurulum (Ubuntu 24.04 VPS), Yerelde çalıştırma (Windows)

### Community 56 - "Frontend Design"
Cohesion: 0.29
Nodes (6): Design principles, Frontend Design, Ground your designs in the subject matter, More on writing in design, Process: plan, review against the brief, build, critique, Restraint and self-critique

### Community 57 - "ponytail-audit/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Map first, 2. Look for, 3. Check before you report, 4. Output

### Community 58 - "TestThresholdGate"
Cohesion: 0.15
Nodes (4): TestThresholdGate, resolve(), shipped_invocations(), SkillScriptPathsTest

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

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DesignSystemGenerator` connect `DesignSystemGenerator` to `pathlib`, `format_tokens_css`, `format_preview_html`, `design_system.py`, `DesignSystemGenerator`, `format_markdown`, `.generate`, `TestChineseTypographySelection`, `test_data_contracts.py`, `read_rows`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `DesignSystemGenerator` (e.g. with `TestChineseTypographySelection` and `TestReasoningMatch`) actually correct?**
  _`DesignSystemGenerator` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07527853056308341 - nodes in this community are weakly interconnected._
- **Why does `generate_design_system()` connect `format_tokens_css` to `pathlib`, `os`, `test_design_system_tokens.py`, `_contrast_ratio`, `DesignSystemGenerator`, `format_preview_html`, `design_system.py`, `format_markdown`, `format_ascii_box`, `.generate`, `test_design_system_preview.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `.handle` be split into smaller, more focused modules?**
  _Cohesion score 0.05202661826981246 - nodes in this community are weakly interconnected._
- **Why does `ProductGroup` connect `core/views.py` to `core/models.py`, `core/admin.py`, `django_urls`, `dealers/views.py`, `dashboard.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `ModelAdmin` be split into smaller, more focused modules?**
  _Cohesion score 0.09852216748768473 - nodes in this community are weakly interconnected._