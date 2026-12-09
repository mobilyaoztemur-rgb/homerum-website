# Graph Report - homerum--website  (2026-12-09)

## Corpus Check
- 183 files · ~255,304 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: .csv 38, (none) 9, .woff2 4)

## Summary
- 4714 nodes · 8377 edges · 257 communities (118 shown, 139 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 380 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68c70255`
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
- mail.py
- with
- glightbox.min.js
- django_db
- format_ascii_box
- deploy.yml
- provision
- $
- ix
- zf
- vn
- UI/UX Pro Max - Design Intelligence
- test_site.py
- format_preview_html
- DesignSystemGenerator
- RtlFilterTest
- core.py
- E_
- backup.yml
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
- ProductGroup
- fn
- PublicPagesTests
- Es
- jm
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
- TokenCliTest
- core/models.py
- ponytail-review/SKILL.md
- TestCjkProductSearchAliases
- Y
- ua
- thumb
- RtlCliTest
- Ponytail
- split_values
- ponytail-debt/SKILL.md
- env
- Integrations
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- steps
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
- K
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
- design_system.py
- ox
- ny
- resources.py
- Xa
- zf
- test_skill_script_paths.py
- .parse
- qc
- _o
- ll
- vc
- DealerApplicationAdmin
- GiftRequestAdmin
- aa
- .constructor
- .constructor
- sn
- Ql
- Ia
- .setHSL
- kn
- Rh
- Pv
- homi_src
- kl
- _TagCollector
- TestNativeDesktopStackFreshness
- parse_decision_rules
- An
- en
- seo.py
- qy
- deploy
- yo
- .setStyle
- ap
- tr
- bg
- bo
- Vv
- search_stack
- GiftRequestAdmin
- env
- IntegrationsForm
- ._loadLight
- pc
- n
- TestFixtureValidation
- Hm
- ul
- Fp
- TestTextLayoutRetrieval
- oc
- build_mo.py
- TestFormErrorHandling
- TestMapGuidance
- steps
- oo
- CatalogSummaryLineEndingsTest
- Ln
- backup_stream.sh
- fo
- $i
- Ja
- hh
- fromJSON
- $a
- vo
- s_
- .[Qy]
- Ml
- jv
- tls.sh
- yy
- extendMaterialParams
- TestStackFlagWithDesignSystem
- workflow_run
- TestBm25CoreBehavior
- onay
- yl
- yg
- lo
- Np
- TestImeGuidance
- Sl
- sc
- Tl
- eg
- Cp
- Ep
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
- `DealerApplicationForm` --uses--> `ProductGroup`  [INFERRED]
  dealers/forms.py → catalog/models.py
- `request_gift()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `_require_enabled()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `thanks()` --calls--> `get_page()`  [EXTRACTED]
  dealers/views.py → core/views.py
- `DealerFormTests` --uses--> `ErrorEmailHandler`  [INFERRED]
  tests/test_site.py → core/integrations/mail.py

## Import Cycles
- None detected.

## Communities (257 total, 139 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (41): m, Me(), a(), b(), c(), D(), O(), Ce() (+33 more)

### Community 2 - "core/admin.py"
Cohesion: 0.06
Nodes (12): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, HomiPoseAdmin, InfoCardAdmin, InstagramPostAdmin, IntegrationsAdmin, LaunchTaskAdmin (+4 more)

### Community 3 - "pathlib"
Cohesion: 0.05
Nodes (10): _write_persisted_file(), write_preview_html(), read_ambient_rows(), TestAmbientMotionPresets, TestDiagnosticsContracts, TestMetricMath, read_rows(), read_rows() (+2 more)

### Community 4 - "validate_data.py"
Cohesion: 0.06
Nodes (44): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, _catalog_date(), _check_app_interface_contract() (+36 more)

### Community 5 - "site_tags.py"
Cohesion: 0.18
Nodes (15): campaign_whatsapp(), directions_url(), field(), icon(), instagram_url(), map_embed_url(), og_image_url(), place_url() (+7 more)

### Community 6 - "generate_design_system"
Cohesion: 0.06
Nodes (17): build_design_tokens(), _css_font_family(), format_tokens_css(), format_tokens_dtcg(), generate_design_system(), persist_design_system(), _token_color_entries(), TestPersistence (+9 more)

### Community 7 - "mail.py"
Cohesion: 0.07
Nodes (14): _status_rows(), from_address(), send_site_mail(), smtp_configured(), smtp_options(), notify_new_application(), send_applicant_confirmation(), is_enabled() (+6 more)

### Community 8 - "with"
Cohesion: 0.06
Nodes (35): env, DJANGO_ALLOWED_HOSTS, DJANGO_DEBUG, DJANGO_HSTS_SECONDS, DJANGO_SECRET_KEY, DJANGO_SERVE_MEDIA, DJANGO_SSL_REDIRECT, PYTHON_VERSION (+27 more)

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "django_db"
Cohesion: 0.05
Nodes (17): Migration, Migration, Migration, Command, Migration, Migration, Migration, Migration (+9 more)

### Community 11 - "format_ascii_box"
Cohesion: 0.08
Nodes (13): ansi_ljust(), _char_display_width(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), format_markdown(), _mode_support_labels() (+5 more)

### Community 12 - "deploy.yml"
Cohesion: 0.11
Nodes (16): render(), ci_push_secrets.sh script, ci_ssh_setup.sh script, ci_sync.sh script, concurrency, cancel-in-progress, group, name (+8 more)

### Community 13 - "provision"
Cohesion: 0.15
Nodes (13): VPS_HOST, VPS_PORT, VPS_USER, jobs, provision, env, environment, if (+5 more)

### Community 14 - "$"
Cohesion: 0.01
Nodes (328): $, __, _a, a_, Aa, Ac, Ad, aE (+320 more)

### Community 16 - "zf"
Cohesion: 0.08
Nodes (22): C(), cb(), cf(), constructor(), ct(), db(), _$E_(), _$Ev() (+14 more)

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "test_site.py"
Cohesion: 0.08
Nodes (10): server_error(), DealerApplicationForm, Meta, BusinessType, Meta, DealerApplication, Meta, Region (+2 more)

### Community 20 - "format_preview_html"
Cohesion: 0.07
Nodes (18): _button_outline_text_color(), _contrast_ratio(), format_master_md(), safe_slug(), _attr(), _css_color(), _css_font(), format_preview_html() (+10 more)

### Community 21 - "DesignSystemGenerator"
Cohesion: 0.06
Nodes (10): _collect_dial_conflicts(), DesignSystemGenerator, _style_is_blur_heavy(), TestReasoningMatch, read_rows(), TestLandingAndStackContract, TestReasoningContract, TestDensityAndAppShellCoherence (+2 more)

### Community 22 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _passes_threshold(), _query_coverage(), _rtl_row_filter(), _search_csv(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 25 - "backup.yml"
Cohesion: 0.10
Nodes (19): env, environment, runs-on, concurrency, cancel-in-progress, group, BACKUP_PASSPHRASE, VPS_HOST (+11 more)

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
Cohesion: 0.05
Nodes (24): Command, HomiCharacter, Meta, normalize_phone(), client_ip(), CouponForm, Coupon, Meta (+16 more)

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "API anahtarları ve yayın: GitHub Secrets ile"
Cohesion: 0.06
Nodes (30): Alan adı (Güzel Hosting DNS), API anahtarları ve yayın: GitHub Secrets ile, E-posta (SMTP), Google (Analytics ve Search Console), İş akışları (GitHub › Actions), Kurulum bitince, Meta: WhatsApp ve Instagram, Secret listesi (+22 more)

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

### Community 41 - "ProductGroup"
Cohesion: 0.06
Nodes (20): Campaign, Meta, CampaignQuerySet, Product, Meta, ProductGroup, Meta, tr_slugify() (+12 more)

### Community 43 - "PublicPagesTests"
Cohesion: 0.05
Nodes (9): ErrorEmailHandler, AdminTests, CatalogTests, DealerFormTests, PrelaunchTests, PrivacyTests, PublicPagesTests, RewardsTests (+1 more)

### Community 46 - "ag"
Cohesion: 0.21
Nodes (3): ag, hg(), JA()

### Community 48 - "t"
Cohesion: 0.08
Nodes (20): al(), cd(), c(), dc, t(), hd(), i(), ld() (+12 more)

### Community 54 - "test_design_system_mode.py"
Cohesion: 0.07
Nodes (12): _derive_dark_palette(), _derive_light_palette(), _filter_anti_patterns_for_mode(), hex_to_ansi(), _palette_is_dark(), _relative_luminance(), _select_palette_for_mode(), TestAntiPatternGating (+4 more)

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

### Community 65 - "core/models.py"
Cohesion: 0.04
Nodes (31): site(), optimize_image_field(), OptimizedImagesMixin, Meta, MaintenanceModeMiddleware, SiteCSPMiddleware, HomeSection, Meta (+23 more)

### Community 66 - "ponytail-review/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Understand first, 2. Look for, 3. Check before you report, 4. Output

### Community 68 - "Y"
Cohesion: 0.10
Nodes (6): d(), it, J, b(), p(), Y

### Community 69 - "ua"
Cohesion: 0.14
Nodes (3): r(), oa, ua

### Community 70 - "thumb"
Cohesion: 0.06
Nodes (12): CampaignAdmin, ExcelMixin, ProductAdmin, ProductGroupAdmin, ProductImageInline, ProductInline, ProductImage, Meta (+4 more)

### Community 72 - "Ponytail"
Cohesion: 0.40
Nodes (4): Before you write, Levels, Ponytail, The smallest complete change

### Community 73 - "split_values"
Cohesion: 0.47
Nodes (3): split_values(), style_identities(), TestStyleIdentityContract

### Community 74 - "ponytail-debt/SKILL.md"
Cohesion: 0.50
Nodes (3): Boundaries, Output, Scan

### Community 75 - "env"
Cohesion: 0.14
Nodes (14): ADMIN_EMAIL, ADMIN_PASSWORD, ADMIN_USERNAME, DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER (+6 more)

### Community 76 - "Integrations"
Cohesion: 0.12
Nodes (11): ApiError, _check_https(), download(), request_json(), refresh_token(), sync(), _clean(), send_notification() (+3 more)

### Community 80 - "steps"
Cohesion: 0.17
Nodes (12): steps, HOST_KEY, SSH_KEY, env, name, run, uses, with (+4 more)

### Community 95 - "Ks"
Cohesion: 0.13
Nodes (8): cl, createThumbnail(), lc, Qn, sh(), vh(), wr, Wv()

### Community 98 - "mr"
Cohesion: 0.05
Nodes (7): cc, fg, ks, mr, na, rc, xa

### Community 99 - "wc"
Cohesion: 0.06
Nodes (4): bind(), getValue(), Su, wc

### Community 101 - "Yx"
Cohesion: 0.08
Nodes (3): Bx, Jx, Yx

### Community 103 - "s"
Cohesion: 0.11
Nodes (18): clone(), DS, FS(), GS(), HS(), IS(), Js(), r() (+10 more)

### Community 104 - "sn"
Cohesion: 0.14
Nodes (12): _$AE(), _$EM(), _$EP(), _$ET(), firstUpdated(), performUpdate(), qd(), rt() (+4 more)

### Community 106 - "K"
Cohesion: 0.29
Nodes (4): et, j(), K(), R()

### Community 107 - "ny"
Cohesion: 0.15
Nodes (5): ey(), Fl, iy, ry, sy

### Community 109 - "Bh"
Cohesion: 0.08
Nodes (24): addInitializer(), Bh(), bu, createProperty(), _$Ei(), m(), _$Eu(), finalize() (+16 more)

### Community 110 - "Ct"
Cohesion: 0.06
Nodes (22): dh(), Gn, Ct(), In(), jc(), Ji(), Ki(), mh() (+14 more)

### Community 111 - "ls"
Cohesion: 0.10
Nodes (3): cs, hs, ls

### Community 112 - "Ss"
Cohesion: 0.15
Nodes (3): a(), hn(), Ss

### Community 113 - "quote.js"
Cohesion: 0.44
Nodes (9): add(), clampQty(), count(), load(), render(), renderPage(), save(), toast() (+1 more)

### Community 116 - "us"
Cohesion: 0.10
Nodes (3): Ga, Ka(), us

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
Cohesion: 0.10
Nodes (23): Bo(), Co(), Do(), Fo(), getPoint(), go(), Ho(), Io() (+15 more)

### Community 125 - "ay"
Cohesion: 0.13
Nodes (5): ay, fc, oy, zd(), Se()

### Community 127 - "launch.py"
Cohesion: 0.17
Nodes (10): dashboard_callback(), _admin(), build_sections(), page_url(), _field_default(), is_placeholder(), launch_badge(), summary() (+2 more)

### Community 130 - "Kv"
Cohesion: 0.10
Nodes (4): Id, Kv, la, Ee()

### Community 131 - "mf"
Cohesion: 0.08
Nodes (11): ef, If, mf, nf, rf(), sf, Sf, tf (+3 more)

### Community 132 - "Na"
Cohesion: 0.08
Nodes (10): eA(), ga, Jp(), Na, r(), Oa(), $p(), rA() (+2 more)

### Community 135 - "nl"
Cohesion: 0.12
Nodes (3): ip(), nl, s()

### Community 138 - "Rl"
Cohesion: 0.13
Nodes (6): Dl(), fl(), gl(), ml(), Rl, wl

### Community 140 - "ya"
Cohesion: 0.16
Nodes (3): createNodeMesh(), da, ya

### Community 141 - "cv"
Cohesion: 0.11
Nodes (3): cv, hy, Ns

### Community 142 - ".dispatchEvent"
Cohesion: 0.15
Nodes (5): dispose(), dt, fr, qm, vr

### Community 143 - "i"
Cohesion: 0.12
Nodes (13): Fv(), i, Jf(), rp(), sp(), ty(), Uc(), r() (+5 more)

### Community 147 - "design_system.py"
Cohesion: 0.05
Nodes (22): _chinese_script(), _detect_page_type(), _flatten_tokens(), format_page_override_md(), _generate_intelligent_overrides(), _infer_chinese_lang(), _light_mode_search_query(), _matches_phrase() (+14 more)

### Community 150 - "resources.py"
Cohesion: 0.10
Nodes (6): GroupByNameWidget, ProductGroupResource, Meta, ProductResource, Meta, TrBooleanWidget

### Community 152 - "zf"
Cohesion: 0.13
Nodes (3): af, Wf, zf

### Community 153 - "test_skill_script_paths.py"
Cohesion: 0.38
Nodes (3): resolve(), shipped_invocations(), SkillScriptPathsTest

### Community 154 - ".parse"
Cohesion: 0.18
Nodes (4): Dp, Lp, Pp, Rp

### Community 155 - "qc"
Cohesion: 0.24
Nodes (6): qc(), d(), g(), m(), o(), u()

### Community 157 - "ll"
Cohesion: 0.10
Nodes (11): dl, Ks, ll, md(), v(), x(), y(), rl() (+3 more)

### Community 159 - "DealerApplicationAdmin"
Cohesion: 0.20
Nodes (3): BusinessTypeAdmin, DealerApplicationAdmin, RegionAdmin

### Community 162 - ".constructor"
Cohesion: 0.22
Nodes (9): Bt(), Gt(), Ht(), kt(), Nt(), Ot(), Qt(), Rt() (+1 more)

### Community 163 - ".constructor"
Cohesion: 0.38
Nodes (4): Gg, c(), h(), l()

### Community 164 - "sn"
Cohesion: 0.09
Nodes (12): connectedCallback(), copy(), createRenderRoot(), _d, disconnectedCallback(), enableUpdating(), Fg, pg (+4 more)

### Community 167 - ".setHSL"
Cohesion: 0.33
Nodes (3): dn(), Er(), pn()

### Community 169 - "Rh"
Cohesion: 0.13
Nodes (14): au(), fh(), fu(), gu(), Hh(), jh(), kh(), mu() (+6 more)

### Community 171 - "homi_src"
Cohesion: 0.28
Nodes (4): _builtin_name(), homi_src(), _restore_builtin(), HomiImageTests

### Community 173 - "_TagCollector"
Cohesion: 0.17
Nodes (3): _parse(), _TagCollector, TestPreviewStructure

### Community 175 - "parse_decision_rules"
Cohesion: 0.27
Nodes (4): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action()

### Community 178 - "en"
Cohesion: 0.31
Nodes (10): en(), fd(), G(), j(), Q(), V(), W(), gh() (+2 more)

### Community 179 - "seo.py"
Cohesion: 0.36
Nodes (7): _business(), canonical_url(), jsonld(), og_image_url(), origin(), _real(), canonical_url()

### Community 181 - "deploy"
Cohesion: 0.22
Nodes (9): env, environment, if, runs-on, VPS_HOST, VPS_PORT, VPS_USER, jobs (+1 more)

### Community 184 - "ap"
Cohesion: 0.15
Nodes (3): ap, Sp, wp

### Community 190 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 191 - "GiftRequestAdmin"
Cohesion: 0.14
Nodes (3): CouponAdmin, CouponBatchAdmin, GiftRequestAdmin

### Community 192 - "env"
Cohesion: 0.18
Nodes (11): DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER, EMAIL_PORT, HOST_KEY, SSH_KEY (+3 more)

### Community 198 - "Hm"
Cohesion: 0.43
Nodes (3): Gm(), Hm, zm()

### Community 199 - "ul"
Cohesion: 0.09
Nodes (7): Ha, hl, Kp(), pl, setValues(), Ta, ul

### Community 200 - "Fp"
Cohesion: 0.22
Nodes (3): Fp, np(), xl

### Community 206 - "steps"
Cohesion: 0.25
Nodes (8): steps, id, if, name, run, uses, with, ref

### Community 212 - "$i"
Cohesion: 0.40
Nodes (3): $i(), It(), Mt()

### Community 215 - "hh"
Cohesion: 0.20
Nodes (3): hh, uh(), Vm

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2138 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **139 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `$` connect `$` to `ix`, `zf`, `vn`, `E_`, `.constructor`, `_m`, `fn`, `Es`, `jm`, `ag`, `_n`, `t`, `On`, `bn`, `Tv`, `Gr`, `yu`, `zn`, `Y`, `ua`, `Zb`, `Ks`, `Pg`, `mr`, `wc`, `Yx`, `Mc`, `s`, `sn`, `nc`, `K`, `ny`, `Sr`, `Bh`, `Ct`, `ls`, `Ss`, `Tc`, `Sa`, `us`, `uc`, `rh`, `.constructor`, `tn`, `Io`, `CE`, `bl`, `Hn`, `ay`, `ws`, `fy`, `gs`, `Kv`, `mf`, `Na`, `eo`, `un`, `nl`, `Gy`, `d_`, `Rl`, `.setupScene`, `ya`, `cv`, `.dispatchEvent`, `i`, `Qr`, `ao`, `el`, `ox`, `ny`, `Xa`, `zf`, `.parse`, `qc`, `_o`, `ll`, `vc`, `aa`, `.constructor`, `.constructor`, `sn`, `Ql`, `Ia`, `.setHSL`, `kn`, `Rh`, `Pv`, `kl`, `An`, `en`, `qy`, `yo`, `ap`, `tr`, `bg`, `bo`, `Vv`, `._loadLight`, `pc`, `n`, `Hm`, `ul`, `Fp`, `oc`, `oo`, `Ln`, `fo`, `$i`, `Ja`, `hh`, `fromJSON`, `$a`, `vo`, `s_`, `.[Qy]`, `Ml`, `jv`, `yy`, `extendMaterialParams`, `yl`, `yg`, `lo`, `Np`, `Sl`, `sc`, `Tl`, `eg`, `Cp`, `Ep`, `_$AK`, `getTangent`, `getUpdateComplete`, `Qu`, `Zp`, `Lc`?**
  _High betweenness centrality (0.389) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `$` (e.g. with `An()` and `b()`) actually correct?**
  _`$` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DEBIAN_FRONTEND` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07816455696202532 - nodes in this community are weakly interconnected._
- **Why does `ix` connect `ix` to `yy`, `fn`, `$`, `qy`, `ox`, `.colorFromRgb`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Should `core/admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05957767722473605 - nodes in this community are weakly interconnected._
- **Why does `fn` connect `fn` to `fy`, `Na`, `eo`, `un`, `Gy`, `$`, `zf`, `ao`, `ll`, `sn`, `Ia`, `Es`, `kl`, `t`, `qy`, `yo`, `ul`, `extendMaterialParams`, `s`, `Ct`, `.applyMatrix3`, `.constructor`, `tn`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._