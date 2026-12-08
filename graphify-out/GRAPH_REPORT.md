# Graph Report - homerum--website  (2026-12-08)

## Corpus Check
- 177 files · ~250,304 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 57 file(s) not represented in the graph (top: .csv 38, (none) 9, .woff2 4)
- WARNING: 57 of 281 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 4620 nodes · 8249 edges · 255 communities (117 shown, 138 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `434e14a7`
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
- .updateWorldMatrix
- with
- glightbox.min.js
- core/models.py
- format_ascii_box
- provision.yml
- provision
- $
- ix
- constructor
- vn
- UI/UX Pro Max - Design Intelligence
- rewards/views.py
- format_ascii_box
- DesignSystemGenerator
- format_preview_html
- core.py
- E_
- test_site.py
- .constructor
- BM25
- search
- test_data_contracts.py
- TestWebStackFreshness
- Ponytail Help
- API anahtarları ve yayın: GitHub Secrets ile
- test_design_system_mode.py
- TestSearchDomains
- django_apps
- Pre-Delivery Checklist (canonical — the only one)
- Quick Reference
- detect_domain
- _m
- TestDomainDetection
- RtlFilterTest
- fn
- PublicPagesTests
- Es
- _select_palette_for_mode
- ag
- core/views.py
- t
- _stack_row_filter
- On
- bn
- Tv
- Gr
- gc
- os
- Frontend Design
- ponytail-audit/SKILL.md
- TestThresholdGate
- TestSearchCliOptions
- _row_identities
- zn
- Ponytail Gain
- oc
- TokenCliTest
- django_db
- ponytail-review/SKILL.md
- TestCjkProductSearchAliases
- TestBm25CoreBehavior
- ua
- thumb
- RtlCliTest
- Ponytail
- steps
- ponytail-debt/SKILL.md
- env
- Integrations
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- cloudflare-ips.sh
- setup.sh
- update.sh
- Zb
- lc
- hh
- TestTokenizer
- mr
- wc
- Yx
- Mc
- s
- sn
- zf
- Y
- ny
- Sr
- Bh
- Ct
- ls
- Ss
- _n
- Tc
- Sa
- us
- uc
- rh
- .constructor
- tn
- Io
- CE
- jm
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
- Pg
- ox
- ap
- .add
- Xa
- ap
- Rh
- CatalogSummaryLineEndingsTest
- _o
- ll
- vc
- DealerApplicationAdmin
- display
- aa
- .constructor
- nc
- bl
- Ql
- Ia
- setValues
- kn
- qc
- Pv
- .constructor
- kl
- deploy.yml
- TestNativeDesktopStackFreshness
- adimlar
- ny
- An
- en
- md
- env
- steps
- yo
- s_
- ._loadLight
- tr
- bg
- bo
- TestMetricMath
- Vv
- search_stack
- CouponBatchAdmin
- env
- IntegrationsForm
- .setAttribute
- Fp
- a
- TestFixtureValidation
- Hm
- middleware.py
- Ln
- TestChineseTypographySelection
- build_mo.py
- TestStyleTaxonomy
- TestMapGuidance
- oo
- jd
- Zm
- GiftRequestAdmin
- fo
- $i
- Ja
- jv
- $a
- .setHSL
- rA
- Ki
- .[Qy]
- il
- TestFormErrorHandling
- TestAmbientMotionPresets
- Ha
- extendMaterialParams
- la
- .setStyle
- workflow_run
- _$AK
- onay
- getTangent
- mh
- lo
- Np
- TestTextLayoutDataContracts
- Sl
- Zp
- Tl
- getUpdateComplete
- Lc
- Qu
- TestImeGuidance
- Su
- TestTraditionalChineseAliases
- TestDiagnosticsContracts
- TestTextLayoutRetrieval
- render_env.sh
- Fg
- yy
- nd
- Xc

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
- `AdminTests` --uses--> `LaunchTask`  [INFERRED]
  tests/test_site.py → core/models.py
- `RewardsTests` --uses--> `HomiCharacter`  [INFERRED]
  tests/test_site.py → core/models.py
- `apply()` --uses--> `SiteSettings`  [INFERRED]
  dealers/views.py → core/models.py
- `request_gift()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `_require_enabled()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py

## Import Cycles
- None detected.

## Communities (255 total, 138 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (42): m, Me(), a(), b(), c(), D(), O(), Ce() (+34 more)

### Community 2 - "core/admin.py"
Cohesion: 0.06
Nodes (13): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, HomiPoseAdmin, InfoCardAdmin, InstagramPostAdmin, IntegrationsAdmin, PageAdmin (+5 more)

### Community 3 - "pathlib"
Cohesion: 0.08
Nodes (12): read_rows(), read_rows(), cf(), do_cert(), do_dns(), do_gsc(), do_settings(), do_turnstile() (+4 more)

### Community 4 - "validate_data.py"
Cohesion: 0.05
Nodes (48): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, TestLandingAndStackContract, resolve() (+40 more)

### Community 5 - "site_tags.py"
Cohesion: 0.15
Nodes (18): canonical_url(), campaign_whatsapp(), canonical_url(), directions_url(), field(), homi_src(), icon(), instagram_url() (+10 more)

### Community 6 - "generate_design_system"
Cohesion: 0.09
Nodes (12): build_design_tokens(), format_tokens_css(), format_tokens_dtcg(), generate_design_system(), persist_design_system(), TestPersistence, DarkModeTokenTest, GenerateTokensRoundTripTest (+4 more)

### Community 8 - "with"
Cohesion: 0.06
Nodes (35): env, DJANGO_ALLOWED_HOSTS, DJANGO_DEBUG, DJANGO_HSTS_SECONDS, DJANGO_SECRET_KEY, DJANGO_SERVE_MEDIA, DJANGO_SSL_REDIRECT, PYTHON_VERSION (+27 more)

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "core/models.py"
Cohesion: 0.05
Nodes (23): Product, Meta, site(), optimize_image_field(), OptimizedImagesMixin, Meta, Command, HomeSection (+15 more)

### Community 11 - "format_ascii_box"
Cohesion: 0.12
Nodes (10): ansi_ljust(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), format_markdown(), _mode_support_labels(), section_header() (+2 more)

### Community 12 - "provision.yml"
Cohesion: 0.12
Nodes (14): ci_ssh_setup.sh script, ci_sync.sh script, concurrency, cancel-in-progress, group, name, permissions, contents (+6 more)

### Community 13 - "provision"
Cohesion: 0.15
Nodes (13): VPS_HOST, VPS_PORT, VPS_USER, jobs, provision, env, environment, if (+5 more)

### Community 14 - "$"
Cohesion: 0.01
Nodes (328): $, __, _a, a_, Aa, Ac, Ad, aE (+320 more)

### Community 16 - "constructor"
Cohesion: 0.07
Nodes (23): _$AE(), C(), connectedCallback(), constructor(), createRenderRoot(), _$E_(), _$EM(), enableUpdating() (+15 more)

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "rewards/views.py"
Cohesion: 0.08
Nodes (17): HomiCharacter, Meta, is_enabled(), site_key(), verify(), apply(), client_ip(), thanks() (+9 more)

### Community 20 - "format_ascii_box"
Cohesion: 0.04
Nodes (27): _char_display_width(), _chinese_script(), _collect_dial_conflicts(), _css_font_family(), _detect_page_type(), _flatten_tokens(), format_page_override_md(), _generate_intelligent_overrides() (+19 more)

### Community 21 - "DesignSystemGenerator"
Cohesion: 0.06
Nodes (8): DesignSystemGenerator, _palette_is_dark(), _relative_luminance(), TestReasoningMatch, TestDensityAndAppShellCoherence, TestEndToEndCoherence, TestLuminance, TestMapProductTypes

### Community 22 - "format_preview_html"
Cohesion: 0.04
Nodes (27): _button_outline_text_color(), _contrast_ratio(), format_master_md(), safe_slug(), _write_persisted_file(), _attr(), _css_color(), _css_font() (+19 more)

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _passes_threshold(), _query_coverage(), _rtl_row_filter(), _search_csv(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 25 - "test_site.py"
Cohesion: 0.04
Nodes (28): ProductImageInline, ProductInline, ProductImage, Meta, dashboard_callback(), Command, normalize_phone(), DealerApplicationForm (+20 more)

### Community 26 - ".constructor"
Cohesion: 0.04
Nodes (15): Bm, Cm, Dm, Em, Fm, Im, Lm, Mm (+7 more)

### Community 27 - "BM25"
Cohesion: 0.17
Nodes (3): BM25, _get_bm25(), _suggest_identities()

### Community 28 - "search"
Cohesion: 0.22
Nodes (8): _contains_phrase(), detect_domain(), _exact_match_diagnostic(), _normalize(), _normalize_rtl_level(), _rewrite_query_for_domain(), search(), _search_csv_detailed()

### Community 29 - "test_data_contracts.py"
Cohesion: 0.10
Nodes (9): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action(), read_rows(), split_values(), style_identities(), TestReasoningContract (+1 more)

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "API anahtarları ve yayın: GitHub Secrets ile"
Cohesion: 0.07
Nodes (27): API anahtarları ve yayın: GitHub Secrets ile, Cloudflare, E-posta (SMTP), Google (Analytics ve Search Console), İş akışları (GitHub › Actions), Kurulum bitince, Meta: WhatsApp ve Instagram, Secret listesi (+19 more)

### Community 33 - "test_design_system_mode.py"
Cohesion: 0.11
Nodes (9): _filter_anti_patterns_for_mode(), hex_to_ansi(), _query_wants_dark(), _resolve_color_mode(), _style_is_dark_primary(), _style_suits_light_mode(), TestAntiPatternGating, TestHexToAnsi (+1 more)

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
Cohesion: 0.09
Nodes (7): bm(), dl, g_(), _m, vm(), xm(), ym()

### Community 41 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 43 - "PublicPagesTests"
Cohesion: 0.08
Nodes (6): AdminTests, DealerFormTests, PrivacyTests, PublicPagesTests, RewardsTests, SeededTestCase

### Community 45 - "_select_palette_for_mode"
Cohesion: 0.23
Nodes (4): _derive_dark_palette(), _derive_light_palette(), _select_palette_for_mode(), TestPaletteSelection

### Community 46 - "ag"
Cohesion: 0.21
Nodes (3): ag, hg(), JA()

### Community 47 - "core/views.py"
Cohesion: 0.06
Nodes (23): Campaign, Meta, CampaignQuerySet, ProductGroup, Meta, tr_slugify(), group_detail(), group_list() (+15 more)

### Community 48 - "t"
Cohesion: 0.06
Nodes (22): al(), dc, Dp, t(), i(), ld(), Lp, n (+14 more)

### Community 55 - "os"
Cohesion: 0.12
Nodes (3): env_bool(), env_list(), main()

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

### Community 65 - "django_db"
Cohesion: 0.08
Nodes (14): Migration, Migration, Migration, Migration, Migration, Migration, move_poses_to_library(), Migration (+6 more)

### Community 66 - "ponytail-review/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Understand first, 2. Look for, 3. Check before you report, 4. Output

### Community 69 - "ua"
Cohesion: 0.14
Nodes (3): r(), oa, ua

### Community 70 - "thumb"
Cohesion: 0.13
Nodes (5): CampaignAdmin, ProductAdmin, ProductGroupAdmin, thumb(), TeamMemberAdmin

### Community 72 - "Ponytail"
Cohesion: 0.40
Nodes (4): Before you write, Levels, Ponytail, The smallest complete change

### Community 73 - "steps"
Cohesion: 0.17
Nodes (12): env, environment, runs-on, steps, VPS_HOST, VPS_PORT, VPS_USER, jobs (+4 more)

### Community 74 - "ponytail-debt/SKILL.md"
Cohesion: 0.50
Nodes (3): Boundaries, Output, Scan

### Community 75 - "env"
Cohesion: 0.14
Nodes (14): ADMIN_EMAIL, ADMIN_PASSWORD, ADMIN_USERNAME, DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER (+6 more)

### Community 76 - "Integrations"
Cohesion: 0.06
Nodes (19): ApiError, _check_https(), download(), request_json(), refresh_token(), sync(), from_address(), send_site_mail() (+11 more)

### Community 95 - "lc"
Cohesion: 0.12
Nodes (9): cl, createThumbnail(), Ks, lc, Qn, sh(), vh(), wr (+1 more)

### Community 96 - "hh"
Cohesion: 0.20
Nodes (3): hh, uh(), Vm

### Community 98 - "mr"
Cohesion: 0.08
Nodes (5): fg, ks, mr, na, xa

### Community 99 - "wc"
Cohesion: 0.07
Nodes (3): bind(), getValue(), wc

### Community 101 - "Yx"
Cohesion: 0.08
Nodes (3): Bx, Jx, Yx

### Community 103 - "s"
Cohesion: 0.09
Nodes (20): clone(), DS, FS(), GS(), HS(), ip(), IS(), Js() (+12 more)

### Community 104 - "sn"
Cohesion: 0.20
Nodes (6): disconnectedCallback(), pg, sn, tc, xd, zb

### Community 105 - "zf"
Cohesion: 0.07
Nodes (15): af, cb(), ct(), db(), Gc, hb, ht(), lb() (+7 more)

### Community 106 - "Y"
Cohesion: 0.11
Nodes (6): et, it, j(), K(), R(), Y

### Community 107 - "ny"
Cohesion: 0.16
Nodes (4): Fl, iy, ry, sy

### Community 109 - "Bh"
Cohesion: 0.08
Nodes (23): addInitializer(), Bh(), bu, createProperty(), _$Ei(), _$Eu(), finalize(), finalizeStyles() (+15 more)

### Community 110 - "Ct"
Cohesion: 0.11
Nodes (12): cd(), c(), dh(), hd(), Ct(), jc(), Nc(), nn() (+4 more)

### Community 111 - "ls"
Cohesion: 0.10
Nodes (3): cs, hs, ls

### Community 116 - "us"
Cohesion: 0.10
Nodes (3): Ga, Ka(), us

### Community 117 - "uc"
Cohesion: 0.09
Nodes (3): $u, uc, yu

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
Cohesion: 0.13
Nodes (20): Bo(), Co(), Do(), Fo(), Ho(), Io(), jo(), ko() (+12 more)

### Community 125 - "ay"
Cohesion: 0.14
Nodes (4): ay, hy, oy, zd()

### Community 127 - "launch.py"
Cohesion: 0.15
Nodes (10): LaunchTaskAdmin, _admin(), build_sections(), page_url(), _field_default(), is_placeholder(), launch_badge(), summary() (+2 more)

### Community 131 - "mf"
Cohesion: 0.10
Nodes (6): If, mf, sf, Sf, vf, xf

### Community 132 - "Na"
Cohesion: 0.10
Nodes (7): ga, Jp(), Na, Oa(), $p(), Yp(), za

### Community 134 - "un"
Cohesion: 0.12
Nodes (3): pc, rs, un()

### Community 136 - "Gy"
Cohesion: 0.08
Nodes (3): Gy, qy, SE()

### Community 137 - "d_"
Cohesion: 0.15
Nodes (4): cf(), d_, hf, $m

### Community 138 - "Rl"
Cohesion: 0.13
Nodes (6): Dl(), fl(), gl(), ml(), Rl, wl

### Community 140 - "ya"
Cohesion: 0.16
Nodes (3): createNodeMesh(), da, ya

### Community 142 - ".dispatchEvent"
Cohesion: 0.16
Nodes (4): dispose(), dt, fr, vr

### Community 143 - "i"
Cohesion: 0.11
Nodes (14): ey(), Fv(), i, Jf(), rp(), sp(), ty(), Uc() (+6 more)

### Community 146 - "el"
Cohesion: 0.12
Nodes (4): el, _l, xl, yl

### Community 149 - "ap"
Cohesion: 0.17
Nodes (3): ap, vg(), yg

### Community 152 - "ap"
Cohesion: 0.14
Nodes (4): Cp, Ep, Sp, wp

### Community 153 - "Rh"
Cohesion: 0.13
Nodes (14): au(), fh(), fu(), gu(), Hh(), jh(), kh(), mu() (+6 more)

### Community 157 - "ll"
Cohesion: 0.13
Nodes (6): fc, ll, rl(), sl(), so, Vc()

### Community 159 - "DealerApplicationAdmin"
Cohesion: 0.21
Nodes (3): BusinessTypeAdmin, DealerApplicationAdmin, RegionAdmin

### Community 162 - ".constructor"
Cohesion: 0.16
Nodes (10): Id, Bt(), Gt(), Ht(), kt(), Nt(), Ot(), Qt() (+2 more)

### Community 167 - "setValues"
Cohesion: 0.15
Nodes (4): hl, Kp(), setValues(), ul

### Community 169 - "qc"
Cohesion: 0.24
Nodes (6): qc(), d(), g(), m(), o(), u()

### Community 171 - ".constructor"
Cohesion: 0.20
Nodes (4): Gg, c(), h(), l()

### Community 173 - "deploy.yml"
Cohesion: 0.20
Nodes (9): render(), ci_push_secrets.sh script, concurrency, cancel-in-progress, group, jobs, name, permissions (+1 more)

### Community 175 - "adimlar"
Cohesion: 0.20
Nodes (10): default, description, required, description, required, adimlar, gsc_dogrulama, on (+2 more)

### Community 178 - "en"
Cohesion: 0.31
Nodes (10): en(), fd(), G(), j(), Q(), V(), W(), gh() (+2 more)

### Community 179 - "md"
Cohesion: 0.38
Nodes (5): md(), v(), x(), y(), pl

### Community 180 - "env"
Cohesion: 0.22
Nodes (9): CF_ACCOUNT_ID, CF_API_TOKEN, CF_ZONE_ID, GSC_VERIFICATION, HOST_KEY, SITE_DOMAIN, SSH_KEY, STEPS (+1 more)

### Community 181 - "steps"
Cohesion: 0.12
Nodes (16): env, environment, if, runs-on, steps, VPS_HOST, VPS_PORT, VPS_USER (+8 more)

### Community 190 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 192 - "env"
Cohesion: 0.18
Nodes (11): DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER, EMAIL_PORT, HOST_KEY, SSH_KEY (+3 more)

### Community 196 - "a"
Cohesion: 0.22
Nodes (4): a(), d(), J, b()

### Community 198 - "Hm"
Cohesion: 0.43
Nodes (3): Gm(), Hm, zm()

### Community 209 - "Zm"
Cohesion: 0.40
Nodes (5): ef, nf, rf(), tf, Zm

### Community 211 - "fo"
Cohesion: 0.13
Nodes (5): fo, getPoint(), go(), mo(), vo

### Community 212 - "$i"
Cohesion: 0.40
Nodes (3): $i(), It(), Mt()

### Community 217 - ".setHSL"
Cohesion: 0.33
Nodes (3): dn(), Er(), pn()

### Community 218 - "rA"
Cohesion: 0.29
Nodes (3): eA(), r(), rA()

### Community 219 - "Ki"
Cohesion: 0.33
Nodes (5): In(), Ji(), Ki(), Rn, wn()

### Community 220 - ".[Qy]"
Cohesion: 0.50
Nodes (3): Fy(), Ny(), Uy()

### Community 226 - "extendMaterialParams"
Cohesion: 0.67
Nodes (3): extendMaterialParams(), getMaterialType(), lp()

### Community 229 - "workflow_run"
Cohesion: 0.33
Nodes (6): on, workflow_dispatch, workflow_run, branches, types, workflows

### Community 231 - "onay"
Cohesion: 0.33
Nodes (6): onay, on, workflow_dispatch, description, required, inputs

### Community 233 - "mh"
Cohesion: 0.33
Nodes (3): Gn, mh(), S()

### Community 251 - "Fg"
Cohesion: 0.50
Nodes (3): copy(), _d, Fg

### Community 252 - "yy"
Cohesion: 0.50
Nodes (3): gy, Qy, yy

### Community 253 - "nd"
Cohesion: 0.67
Nodes (4): nd(), a(), s(), rd()

## Knowledge Gaps
- **1 isolated node(s):** `DEBIAN_FRONTEND`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2085 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `$` connect `$` to `.updateWorldMatrix`, `ix`, `constructor`, `vn`, `E_`, `.constructor`, `_m`, `fn`, `Es`, `ag`, `t`, `On`, `bn`, `Tv`, `Gr`, `gc`, `zn`, `oc`, `ua`, `Zb`, `lc`, `hh`, `mr`, `wc`, `Yx`, `Mc`, `s`, `sn`, `zf`, `Y`, `ny`, `Sr`, `Bh`, `Ct`, `ls`, `Ss`, `_n`, `Tc`, `Sa`, `us`, `uc`, `rh`, `.constructor`, `tn`, `Io`, `CE`, `jm`, `Hn`, `ay`, `ws`, `fy`, `gs`, `Kv`, `mf`, `Na`, `eo`, `un`, `nl`, `Gy`, `d_`, `Rl`, `.setupScene`, `ya`, `cv`, `.dispatchEvent`, `i`, `Qr`, `ao`, `el`, `Pg`, `ox`, `ap`, `.add`, `Xa`, `ap`, `Rh`, `_o`, `ll`, `vc`, `aa`, `.constructor`, `nc`, `bl`, `Ql`, `Ia`, `setValues`, `kn`, `qc`, `Pv`, `.constructor`, `kl`, `ny`, `An`, `en`, `md`, `yo`, `s_`, `._loadLight`, `tr`, `bg`, `bo`, `Vv`, `Fp`, `a`, `Hm`, `Ln`, `oo`, `jd`, `Zm`, `fo`, `$i`, `Ja`, `jv`, `$a`, `.setHSL`, `rA`, `Ki`, `.[Qy]`, `il`, `Ha`, `extendMaterialParams`, `la`, `_$AK`, `getTangent`, `mh`, `lo`, `Np`, `Sl`, `Zp`, `Tl`, `getUpdateComplete`, `Lc`, `Qu`, `Su`, `Fg`, `yy`, `nd`, `Xc`?**
  _High betweenness centrality (0.426) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `$` (e.g. with `An()` and `b()`) actually correct?**
  _`$` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DEBIAN_FRONTEND` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07685185185185185 - nodes in this community are weakly interconnected._
- **Why does `ix` connect `ix` to `s`, `Gy`, `fn`, `$`, `ox`, `.colorFromRgb`, `yy`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `core/admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05706214689265537 - nodes in this community are weakly interconnected._
- **Why does `On` connect `On` to `aa`, `.constructor`, `un`, `kn`, `mh`, `Ln`, `kl`, `$`, `.clampLength`, `Qr`, `en`, `md`, `.constructor`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._