# Graph Report - homerum--website  (2026-12-08)

## Corpus Check
- 180 files · ~253,712 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: .csv 38, (none) 9, .woff2 4)
- WARNING: 58 of 288 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 4644 nodes · 8282 edges · 259 communities (119 shown, 140 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 383 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3c58d46c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- swiper-bundle.min.js
- CatalogRefreshTest
- core/admin.py
- pathlib
- validate_data.py
- site_tags.py
- generate_design_system
- os
- with
- glightbox.min.js
- django_db
- format_ascii_box
- provision.yml
- provision
- $
- ix
- zf
- vn
- UI/UX Pro Max - Design Intelligence
- rewards/admin.py
- format_preview_html
- DesignSystemGenerator
- RtlFilterTest
- core.py
- E_
- core/views.py
- .constructor
- BM25
- search
- rewards/views.py
- TestWebStackFreshness
- Ponytail Help
- API anahtarları ve yayın: GitHub Secrets ile
- TestStyleTaxonomy
- TestSearchDomains
- django_apps
- Pre-Delivery Checklist (canonical — the only one)
- Quick Reference
- detect_domain
- _m
- TestDomainDetection
- resources.py
- fn
- PublicPagesTests
- Es
- .updateWorldMatrix
- ag
- _n
- t
- _stack_row_filter
- On
- bn
- Tv
- Gr
- test_design_system_mode.py
- yu
- Frontend Design
- ponytail-audit/SKILL.md
- TestThresholdGate
- TestSearchCliOptions
- _row_identities
- zn
- Ponytail Gain
- test_site.py
- TokenCliTest
- core/models.py
- ponytail-review/SKILL.md
- TestCjkProductSearchAliases
- TestBm25CoreBehavior
- ua
- thumb
- RtlCliTest
- Ponytail
- test_data_contracts.py
- ponytail-debt/SKILL.md
- env
- Integrations
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- OptimizedImagesMixin
- setup.sh
- update.sh
- Zb
- Ks
- Pg
- TestTokenizer
- mr
- wc
- Yx
- Mc
- s
- sn
- nc
- Y
- ny
- Sr
- Bh
- Ct
- ls
- Ss
- quote.js
- Tc
- Sa
- us
- uc
- rh
- .constructor
- tn
- Io
- CE
- bl
- Hn
- ay
- ws
- launch.py
- fy
- gs
- Kv
- mf
- Na
- eo
- un
- nl
- Gy
- d_
- Rl
- .setupScene
- ya
- cv
- .dispatchEvent
- i
- Qr
- ao
- el
- ap
- ox
- .getDependency
- .add
- Xa
- hh
- Rh
- oc
- test_skill_script_paths.py
- _o
- ll
- vc
- DealerApplicationAdmin
- GiftRequestAdmin
- aa
- .constructor
- .constructor
- .loadMesh
- Ql
- Ia
- setValues
- kn
- Ki
- Pv
- hf
- kl
- deploy.yml
- TestNativeDesktopStackFreshness
- sc
- _detect_page_type
- An
- en
- seo.py
- jd
- deploy
- yo
- s_
- ._loadLight
- tr
- bg
- bo
- mh
- Vv
- search_stack
- GiftRequestAdmin
- env
- IntegrationsForm
- qy
- TestChineseTypographySelection
- TestFixtureValidation
- Hm
- ul
- resolve_preview_locale
- build_mo.py
- TestFormErrorHandling
- TestMapGuidance
- steps
- oo
- CatalogSummaryLineEndingsTest
- Zm
- yg
- fo
- $i
- Ja
- Ln
- vo
- TestAmbientMotionPresets
- .[Qy]
- il
- TestMetricMath
- jv
- tls.sh
- yy
- extendMaterialParams
- TestStackFlagWithDesignSystem
- rA
- workflow_run
- TestTextLayoutDataContracts
- onay
- Ep
- lo
- Np
- TestImeGuidance
- Sl
- Tl
- TestTraditionalChineseAliases
- getValue
- TestDiagnosticsContracts
- TestTextLayoutRetrieval
- fromJSON
- _$AK
- getTangent
- render_env.sh
- getUpdateComplete
- Qu
- Zp
- Lc

## God Nodes (most connected - your core abstractions)
1. `$` - 837 edges
2. `vn` - 117 edges
3. `E_` - 83 edges
4. `ix` - 82 edges
5. `fn` - 80 edges
6. `mr` - 64 edges
7. `On` - 61 edges
8. `DesignSystemGenerator` - 58 edges
9. `Sr` - 56 edges
10. `Hn` - 54 edges

## Surprising Connections (you probably didn't know these)
- `index()` --uses--> `HomiCharacter`  [INFERRED]
  rewards/views.py → core/models.py
- `request_gift()` --uses--> `HomiCharacter`  [INFERRED]
  rewards/views.py → core/models.py
- `request_gift()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `_require_enabled()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `ProductSitemap` --uses--> `Product`  [INFERRED]
  core/sitemaps.py → catalog/models.py

## Import Cycles
- None detected.

## Communities (259 total, 140 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (42): m, Me(), a(), b(), c(), D(), O(), Ce() (+34 more)

### Community 2 - "core/admin.py"
Cohesion: 0.05
Nodes (13): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, HomiPoseAdmin, InfoCardAdmin, InstagramPostAdmin, IntegrationsAdmin, LaunchTaskAdmin (+5 more)

### Community 3 - "pathlib"
Cohesion: 0.07
Nodes (7): format_tokens_dtcg(), format_output(), _require_design_system(), validate_args(), _node_available(), read_rows(), read_rows()

### Community 4 - "validate_data.py"
Cohesion: 0.06
Nodes (44): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, _catalog_date(), _check_app_interface_contract() (+36 more)

### Community 5 - "site_tags.py"
Cohesion: 0.18
Nodes (16): campaign_whatsapp(), directions_url(), field(), homi_src(), icon(), instagram_url(), map_embed_url(), og_image_url() (+8 more)

### Community 6 - "generate_design_system"
Cohesion: 0.06
Nodes (16): build_design_tokens(), _css_font_family(), _flatten_tokens(), format_tokens_css(), generate_design_system(), persist_design_system(), _resolve_token_reference(), _root_block() (+8 more)

### Community 7 - "os"
Cohesion: 0.12
Nodes (3): env_bool(), env_list(), main()

### Community 8 - "with"
Cohesion: 0.06
Nodes (35): env, DJANGO_ALLOWED_HOSTS, DJANGO_DEBUG, DJANGO_HSTS_SECONDS, DJANGO_SECRET_KEY, DJANGO_SERVE_MEDIA, DJANGO_SSL_REDIRECT, PYTHON_VERSION (+27 more)

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "django_db"
Cohesion: 0.06
Nodes (16): Migration, Migration, Migration, Migration, Migration, Migration, Migration, move_poses_to_library() (+8 more)

### Community 11 - "format_ascii_box"
Cohesion: 0.10
Nodes (12): ansi_ljust(), _char_display_width(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), format_markdown(), _mode_support_labels() (+4 more)

### Community 12 - "provision.yml"
Cohesion: 0.18
Nodes (8): ci_ssh_setup.sh script, ci_sync.sh script, concurrency, cancel-in-progress, group, name, permissions, contents

### Community 13 - "provision"
Cohesion: 0.15
Nodes (13): VPS_HOST, VPS_PORT, VPS_USER, jobs, provision, env, environment, if (+5 more)

### Community 14 - "$"
Cohesion: 0.01
Nodes (328): $, __, _a, a_, Aa, Ac, Ad, aE (+320 more)

### Community 16 - "zf"
Cohesion: 0.07
Nodes (15): af, cb(), ct(), db(), Gc, hb, ht(), lb() (+7 more)

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "rewards/admin.py"
Cohesion: 0.05
Nodes (16): Command, normalize_phone(), GiftRequestInline, StarTransactionInline, Coupon, Meta, CouponBatch, Meta (+8 more)

### Community 20 - "format_preview_html"
Cohesion: 0.05
Nodes (22): _button_outline_text_color(), safe_slug(), _write_persisted_file(), _attr(), _css_color(), _css_font(), format_preview_html(), _format_ratio() (+14 more)

### Community 21 - "DesignSystemGenerator"
Cohesion: 0.05
Nodes (15): _collect_dial_conflicts(), DesignSystemGenerator, _light_mode_search_query(), _matches_phrase(), _pattern_is_landing(), _query_wants_app_shell(), _query_wants_dense_style(), _resolve_dial() (+7 more)

### Community 22 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _passes_threshold(), _query_coverage(), _rtl_row_filter(), _search_csv(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 25 - "core/views.py"
Cohesion: 0.07
Nodes (27): Campaign, Meta, ProductGroup, Meta, normalize(), score(), search_products(), group_detail() (+19 more)

### Community 26 - ".constructor"
Cohesion: 0.04
Nodes (15): Bm, Cm, Dm, Em, Fm, Im, Lm, Mm (+7 more)

### Community 27 - "BM25"
Cohesion: 0.17
Nodes (3): BM25, _get_bm25(), _suggest_identities()

### Community 28 - "search"
Cohesion: 0.22
Nodes (8): _contains_phrase(), detect_domain(), _exact_match_diagnostic(), _normalize(), _normalize_rtl_level(), _rewrite_query_for_domain(), search(), _search_csv_detailed()

### Community 29 - "rewards/views.py"
Cohesion: 0.09
Nodes (15): from_address(), send_site_mail(), is_enabled(), site_key(), verify(), apply(), client_ip(), CouponForm (+7 more)

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "API anahtarları ve yayın: GitHub Secrets ile"
Cohesion: 0.06
Nodes (28): Alan adı (Güzel Hosting DNS), API anahtarları ve yayın: GitHub Secrets ile, E-posta (SMTP), Google (Analytics ve Search Console), İş akışları (GitHub › Actions), Kurulum bitince, Meta: WhatsApp ve Instagram, Secret listesi (+20 more)

### Community 33 - "TestStyleTaxonomy"
Cohesion: 0.10
Nodes (6): _query_wants_dark(), _resolve_color_mode(), _style_is_dark_primary(), _style_suits_light_mode(), TestModeResolution, TestStyleTaxonomy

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
Cohesion: 0.22
Nodes (6): _domain_keywords(), _file_signature(), _load_csv(), _load_csv_snapshot(), _load_product_keywords(), _load_rows_or_empty()

### Community 39 - "_m"
Cohesion: 0.10
Nodes (6): bm(), g_(), _m, vm(), xm(), ym()

### Community 41 - "resources.py"
Cohesion: 0.07
Nodes (8): Product, Meta, tr_slugify(), GroupByNameWidget, ProductResource, Meta, TrBooleanWidget, CatalogTests

### Community 43 - "PublicPagesTests"
Cohesion: 0.07
Nodes (7): AdminTests, DealerFormTests, PrelaunchTests, PrivacyTests, PublicPagesTests, RewardsTests, SeededTestCase

### Community 46 - "ag"
Cohesion: 0.12
Nodes (5): $a, ag, eg, hg(), JA()

### Community 48 - "t"
Cohesion: 0.06
Nodes (24): al(), cd(), c(), dc, Dp, t(), hd(), i() (+16 more)

### Community 52 - "Tv"
Cohesion: 0.05
Nodes (3): jm, Km(), Tv

### Community 54 - "test_design_system_mode.py"
Cohesion: 0.07
Nodes (15): _contrast_ratio(), _derive_dark_palette(), _derive_light_palette(), _filter_anti_patterns_for_mode(), format_master_md(), hex_to_ansi(), _palette_is_dark(), _relative_luminance() (+7 more)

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

### Community 63 - "test_site.py"
Cohesion: 0.09
Nodes (8): DealerApplicationForm, Meta, BusinessType, Meta, DealerApplication, Meta, Region, Meta

### Community 65 - "core/models.py"
Cohesion: 0.05
Nodes (15): CampaignQuerySet, site(), dashboard_callback(), MaintenanceModeMiddleware, SiteCSPMiddleware, Page, Meta, SingletonModel (+7 more)

### Community 66 - "ponytail-review/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Understand first, 2. Look for, 3. Check before you report, 4. Output

### Community 70 - "thumb"
Cohesion: 0.08
Nodes (11): CampaignAdmin, ExcelMixin, ProductAdmin, ProductGroupAdmin, ProductImageInline, ProductInline, ProductImage, Meta (+3 more)

### Community 72 - "Ponytail"
Cohesion: 0.40
Nodes (4): Before you write, Levels, Ponytail, The smallest complete change

### Community 73 - "test_data_contracts.py"
Cohesion: 0.11
Nodes (8): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action(), split_values(), style_identities(), TestLandingAndStackContract, TestStyleIdentityContract

### Community 74 - "ponytail-debt/SKILL.md"
Cohesion: 0.50
Nodes (3): Boundaries, Output, Scan

### Community 75 - "env"
Cohesion: 0.14
Nodes (14): ADMIN_EMAIL, ADMIN_PASSWORD, ADMIN_USERNAME, DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER (+6 more)

### Community 76 - "Integrations"
Cohesion: 0.08
Nodes (15): ApiError, _check_https(), download(), request_json(), refresh_token(), sync(), _clean(), send_notification() (+7 more)

### Community 80 - "OptimizedImagesMixin"
Cohesion: 0.10
Nodes (7): optimize_image_field(), OptimizedImagesMixin, Meta, TeamMemberAdmin, TeamMember, Meta, team_list()

### Community 95 - "Ks"
Cohesion: 0.14
Nodes (7): cl, createThumbnail(), lc, Qn, sh(), vh(), wr

### Community 98 - "mr"
Cohesion: 0.08
Nodes (5): fg, ks, mr, na, xa

### Community 101 - "Yx"
Cohesion: 0.08
Nodes (3): Bx, Jx, Yx

### Community 103 - "s"
Cohesion: 0.10
Nodes (19): clone(), DS, FS(), GS(), HS(), IS(), Js(), r() (+11 more)

### Community 104 - "sn"
Cohesion: 0.05
Nodes (27): _$AE(), C(), connectedCallback(), constructor(), copy(), createRenderRoot(), _d, disconnectedCallback() (+19 more)

### Community 106 - "Y"
Cohesion: 0.08
Nodes (8): et, it, j(), J, K(), b(), R(), Y

### Community 107 - "ny"
Cohesion: 0.08
Nodes (6): ey(), Fl, iy, ny, ry, sy

### Community 108 - "Sr"
Cohesion: 0.07
Nodes (6): dn(), Er(), extendParams(), pn(), Sr, i()

### Community 109 - "Bh"
Cohesion: 0.08
Nodes (24): addInitializer(), Bh(), bu, createProperty(), _$Ei(), m(), _$Eu(), finalize() (+16 more)

### Community 110 - "Ct"
Cohesion: 0.09
Nodes (17): _$EM(), _$ET(), Ct(), jc(), Nc(), nd(), a(), s() (+9 more)

### Community 111 - "ls"
Cohesion: 0.10
Nodes (3): cs, hs, ls

### Community 113 - "quote.js"
Cohesion: 0.44
Nodes (9): add(), clampQty(), count(), load(), render(), renderPage(), save(), toast() (+1 more)

### Community 115 - "Sa"
Cohesion: 0.07
Nodes (7): qc(), d(), g(), m(), o(), u(), Sa

### Community 118 - "rh"
Cohesion: 0.17
Nodes (5): ah(), ch(), lh(), oh(), rh

### Community 119 - ".constructor"
Cohesion: 0.10
Nodes (9): b(), bc, io, no, ro, B(), D(), R() (+1 more)

### Community 120 - "tn"
Cohesion: 0.21
Nodes (23): bd(), A(), b(), D(), f(), g(), H(), L() (+15 more)

### Community 121 - "Io"
Cohesion: 0.12
Nodes (22): Bo(), Co(), Do(), Fo(), getPoint(), go(), Ho(), Io() (+14 more)

### Community 123 - "bl"
Cohesion: 0.11
Nodes (5): bl, Fp, np(), vl, xl

### Community 125 - "ay"
Cohesion: 0.13
Nodes (4): ay, hy, oy, zd()

### Community 127 - "launch.py"
Cohesion: 0.13
Nodes (12): smtp_configured(), _admin(), build_sections(), page_url(), _field_default(), is_placeholder(), launch_badge(), summary() (+4 more)

### Community 130 - "Kv"
Cohesion: 0.12
Nodes (3): Id, Kv, Wv()

### Community 131 - "mf"
Cohesion: 0.11
Nodes (6): If, mf, sf, Sf, vf, xf

### Community 132 - "Na"
Cohesion: 0.12
Nodes (4): eA(), ga, Na, Oa()

### Community 134 - "un"
Cohesion: 0.12
Nodes (3): pc, rs, un()

### Community 135 - "nl"
Cohesion: 0.12
Nodes (3): ip(), nl, s()

### Community 138 - "Rl"
Cohesion: 0.13
Nodes (6): Dl(), fl(), gl(), ml(), Rl, wl

### Community 140 - "ya"
Cohesion: 0.16
Nodes (3): createNodeMesh(), da, ya

### Community 142 - ".dispatchEvent"
Cohesion: 0.18
Nodes (4): dispose(), dt, fr, vr

### Community 143 - "i"
Cohesion: 0.12
Nodes (13): Fv(), i, Jf(), rp(), sp(), ty(), Uc(), r() (+5 more)

### Community 146 - "el"
Cohesion: 0.13
Nodes (3): el, _l, yl

### Community 147 - "ap"
Cohesion: 0.12
Nodes (4): ap, Cp, Sp, wp

### Community 152 - "hh"
Cohesion: 0.14
Nodes (4): hh, to, uh(), Vm

### Community 153 - "Rh"
Cohesion: 0.13
Nodes (14): au(), fh(), fu(), gu(), Hh(), jh(), kh(), mu() (+6 more)

### Community 155 - "test_skill_script_paths.py"
Cohesion: 0.38
Nodes (3): resolve(), shipped_invocations(), SkillScriptPathsTest

### Community 157 - "ll"
Cohesion: 0.13
Nodes (6): Ks, ll, rl(), sl(), so, Vc()

### Community 159 - "DealerApplicationAdmin"
Cohesion: 0.20
Nodes (3): BusinessTypeAdmin, DealerApplicationAdmin, RegionAdmin

### Community 162 - ".constructor"
Cohesion: 0.22
Nodes (9): Bt(), Gt(), Ht(), kt(), Nt(), Ot(), Qt(), Rt() (+1 more)

### Community 163 - ".constructor"
Cohesion: 0.20
Nodes (4): Gg, c(), h(), l()

### Community 164 - ".loadMesh"
Cohesion: 0.29
Nodes (3): Ga, $p(), za

### Community 165 - "Ql"
Cohesion: 0.12
Nodes (3): gc, op(), Ql

### Community 167 - "setValues"
Cohesion: 0.12
Nodes (9): dl, Ha, md(), v(), x(), y(), pl, setValues() (+1 more)

### Community 169 - "Ki"
Cohesion: 0.22
Nodes (7): dh(), In(), Ji(), Ki(), nn(), Rn, wn()

### Community 171 - "hf"
Cohesion: 0.19
Nodes (3): cf(), hf, $m

### Community 173 - "deploy.yml"
Cohesion: 0.22
Nodes (8): render(), ci_push_secrets.sh script, concurrency, cancel-in-progress, group, name, permissions, contents

### Community 176 - "_detect_page_type"
Cohesion: 0.28
Nodes (5): _detect_page_type(), format_page_override_md(), _generate_intelligent_overrides(), test_keywords_inside_other_words_do_not_match(), test_whole_words_and_plurals_still_match()

### Community 178 - "en"
Cohesion: 0.31
Nodes (10): en(), fd(), G(), j(), Q(), V(), W(), gh() (+2 more)

### Community 179 - "seo.py"
Cohesion: 0.26
Nodes (8): _business(), canonical_url(), jsonld(), og_image_url(), origin(), _real(), canonical_url(), llms_txt()

### Community 181 - "deploy"
Cohesion: 0.22
Nodes (9): env, environment, if, runs-on, VPS_HOST, VPS_PORT, VPS_USER, jobs (+1 more)

### Community 182 - "yo"
Cohesion: 0.20
Nodes (3): Ao(), tl(), yo

### Community 188 - "mh"
Cohesion: 0.20
Nodes (6): a(), d(), Gn, mh(), S(), p()

### Community 190 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 191 - "GiftRequestAdmin"
Cohesion: 0.13
Nodes (3): CouponAdmin, CouponBatchAdmin, GiftRequestAdmin

### Community 192 - "env"
Cohesion: 0.18
Nodes (11): DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER, EMAIL_PORT, HOST_KEY, SSH_KEY (+3 more)

### Community 198 - "Hm"
Cohesion: 0.43
Nodes (3): Gm(), Hm, zm()

### Community 199 - "ul"
Cohesion: 0.12
Nodes (5): hl, Kp(), la, ul, Ee()

### Community 201 - "resolve_preview_locale"
Cohesion: 0.22
Nodes (4): _chinese_script(), _infer_chinese_lang(), resolve_preview_locale(), TestChineseScriptInference

### Community 206 - "steps"
Cohesion: 0.25
Nodes (8): steps, id, if, name, run, uses, with, ref

### Community 209 - "Zm"
Cohesion: 0.40
Nodes (5): ef, nf, rf(), tf, Zm

### Community 212 - "$i"
Cohesion: 0.40
Nodes (3): $i(), It(), Mt()

### Community 220 - ".[Qy]"
Cohesion: 0.50
Nodes (3): Fy(), Ny(), Uy()

### Community 224 - "tls.sh"
Cohesion: 0.83
Nodes (3): apply_conf(), points_here(), tls.sh script

### Community 225 - "yy"
Cohesion: 0.50
Nodes (3): gy, Qy, yy

### Community 226 - "extendMaterialParams"
Cohesion: 0.67
Nodes (3): extendMaterialParams(), getMaterialType(), lp()

### Community 229 - "workflow_run"
Cohesion: 0.33
Nodes (6): on, workflow_dispatch, workflow_run, branches, types, workflows

### Community 231 - "onay"
Cohesion: 0.33
Nodes (6): onay, on, workflow_dispatch, description, required, inputs

## Knowledge Gaps
- **1 isolated node(s):** `DEBIAN_FRONTEND`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2095 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **140 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `$` connect `$` to `ix`, `zf`, `vn`, `E_`, `.constructor`, `_m`, `fn`, `Es`, `.updateWorldMatrix`, `ag`, `_n`, `t`, `On`, `bn`, `Tv`, `Gr`, `yu`, `zn`, `ua`, `Zb`, `Ks`, `Pg`, `mr`, `wc`, `Yx`, `Mc`, `s`, `sn`, `nc`, `Y`, `ny`, `Sr`, `Bh`, `Ct`, `ls`, `Ss`, `Tc`, `Sa`, `us`, `uc`, `rh`, `.constructor`, `tn`, `Io`, `CE`, `bl`, `Hn`, `ay`, `ws`, `fy`, `gs`, `Kv`, `mf`, `Na`, `eo`, `un`, `nl`, `Gy`, `d_`, `Rl`, `.setupScene`, `ya`, `cv`, `.dispatchEvent`, `i`, `Qr`, `ao`, `el`, `ap`, `ox`, `.getDependency`, `.add`, `Xa`, `hh`, `Rh`, `oc`, `_o`, `ll`, `vc`, `aa`, `.constructor`, `.constructor`, `.loadMesh`, `Ql`, `Ia`, `setValues`, `kn`, `Ki`, `Pv`, `hf`, `kl`, `sc`, `An`, `en`, `jd`, `yo`, `s_`, `._loadLight`, `tr`, `bg`, `bo`, `mh`, `Vv`, `qy`, `Hm`, `ul`, `oo`, `Zm`, `yg`, `fo`, `$i`, `Ja`, `Ln`, `vo`, `.[Qy]`, `il`, `jv`, `yy`, `extendMaterialParams`, `rA`, `Ep`, `lo`, `Np`, `Sl`, `Tl`, `getValue`, `fromJSON`, `_$AK`, `getTangent`, `getUpdateComplete`, `Qu`, `Zp`, `Lc`?**
  _High betweenness centrality (0.408) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `$` (e.g. with `An()` and `b()`) actually correct?**
  _`$` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DEBIAN_FRONTEND` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07685185185185185 - nodes in this community are weakly interconnected._
- **Why does `ix` connect `ix` to `yy`, `qy`, `fn`, `$`, `ox`, `.colorFromRgb`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `core/admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.052083333333333336 - nodes in this community are weakly interconnected._
- **Why does `E_` connect `E_` to `.constructor`, `fn`, `hf`, `.setupScene`, `Ct`, `$`, `Tv`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._