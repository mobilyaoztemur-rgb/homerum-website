# Graph Report - homerum--website  (2026-12-08)

## Corpus Check
- 178 files · ~251,118 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 57 file(s) not represented in the graph (top: .csv 38, (none) 9, .woff2 4)
- WARNING: 57 of 282 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 4628 nodes · 8264 edges · 255 communities (118 shown, 137 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 401 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `94827a8d`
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
- format_preview_html
- DesignSystemGenerator
- RtlFilterTest
- core.py
- E_
- zl
- .constructor
- BM25
- search
- parse_decision_rules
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
- cloudflare_setup.py
- fn
- PublicPagesTests
- Es
- .multiplyMatrices
- ag
- .loadMesh
- t
- _stack_row_filter
- On
- bn
- Tv
- Gr
- .parse
- yu
- Frontend Design
- ponytail-audit/SKILL.md
- TestThresholdGate
- TestSearchCliOptions
- _row_identities
- zn
- Ponytail Gain
- Ki
- TokenCliTest
- django_db
- ponytail-review/SKILL.md
- TestCjkProductSearchAliases
- TestBm25CoreBehavior
- ua
- core/admin.py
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
- Ks
- _detect_page_type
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
- TestChineseTypographySelection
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
- ap
- ox
- K
- Vm
- Xa
- zf
- Rh
- CatalogSummaryLineEndingsTest
- _o
- ll
- vc
- DealerApplicationAdmin
- GiftRequestAdmin
- aa
- .constructor
- rA
- bl
- Ql
- Ia
- setValues
- kn
- qc
- Pv
- hf
- kl
- deploy.yml
- TestNativeDesktopStackFreshness
- adimlar
- ny
- An
- en
- seo.py
- env
- steps
- yo
- s_
- nc
- tr
- bg
- bo
- TestMetricMath
- Vv
- search_stack
- CouponBatchAdmin
- env
- IntegrationsForm
- qy
- .constructor
- TestFixtureValidation
- Hm
- SiteCSPMiddleware
- resolve_preview_locale
- build_mo.py
- TestFormErrorHandling
- TestMapGuidance
- md
- oo
- Zm
- Ha
- fo
- $i
- Ja
- jv
- Ln
- .setHSL
- vo
- TestAmbientMotionPresets
- .[Qy]
- il
- split_values
- hh
- .processBufferView
- _query_wants_app_shell
- extendMaterialParams
- TestStackFlagWithDesignSystem
- .setStyle
- workflow_run
- TestTextLayoutDataContracts
- onay
- _require_design_system
- lo
- Np
- TestImeGuidance
- Sl
- Tl
- TestTraditionalChineseAliases
- Lc
- TestDiagnosticsContracts
- TestTextLayoutRetrieval
- a
- _$AK
- getTangent
- render_env.sh
- getUpdateComplete
- .raycast
- Qu
- Zp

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
- `request_gift()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `_require_enabled()` --uses--> `SiteSettings`  [INFERRED]
  rewards/views.py → core/models.py
- `PrelaunchTests` --uses--> `SiteSettings`  [INFERRED]
  tests/test_site.py → core/models.py
- `SeededTestCase` --uses--> `SiteSettings`  [INFERRED]
  tests/test_site.py → core/models.py
- `RewardsTests` --uses--> `HomiCharacter`  [INFERRED]
  tests/test_site.py → core/models.py

## Import Cycles
- None detected.

## Communities (255 total, 137 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (41): m, Me(), a(), b(), c(), D(), O(), Ce() (+33 more)

### Community 2 - "core/admin.py"
Cohesion: 0.06
Nodes (12): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, HomiPoseAdmin, InfoCardAdmin, InstagramPostAdmin, IntegrationsAdmin, LaunchTaskAdmin (+4 more)

### Community 3 - "pathlib"
Cohesion: 0.08
Nodes (5): format_tokens_dtcg(), format_output(), _node_available(), read_rows(), read_rows()

### Community 4 - "validate_data.py"
Cohesion: 0.05
Nodes (48): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, TestLandingAndStackContract, resolve() (+40 more)

### Community 5 - "site_tags.py"
Cohesion: 0.18
Nodes (16): campaign_whatsapp(), directions_url(), field(), homi_src(), icon(), instagram_url(), map_embed_url(), og_image_url() (+8 more)

### Community 6 - "generate_design_system"
Cohesion: 0.07
Nodes (15): build_design_tokens(), _css_font_family(), _flatten_tokens(), format_tokens_css(), generate_design_system(), persist_design_system(), _resolve_token_reference(), _root_block() (+7 more)

### Community 7 - "os"
Cohesion: 0.12
Nodes (3): env_bool(), env_list(), main()

### Community 8 - "with"
Cohesion: 0.06
Nodes (35): env, DJANGO_ALLOWED_HOSTS, DJANGO_DEBUG, DJANGO_HSTS_SECONDS, DJANGO_SECRET_KEY, DJANGO_SERVE_MEDIA, DJANGO_SSL_REDIRECT, PYTHON_VERSION (+27 more)

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "core/models.py"
Cohesion: 0.04
Nodes (38): Campaign, Meta, CampaignQuerySet, Product, Meta, ProductGroup, Meta, ProductImage (+30 more)

### Community 11 - "format_ascii_box"
Cohesion: 0.10
Nodes (12): ansi_ljust(), _char_display_width(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), format_markdown(), _mode_support_labels() (+4 more)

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
Nodes (23): _$AE(), C(), connectedCallback(), constructor(), copy(), createRenderRoot(), ct(), _d (+15 more)

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "rewards/views.py"
Cohesion: 0.05
Nodes (22): Command, HomiCharacter, Meta, normalize_phone(), client_ip(), CouponForm, Coupon, Meta (+14 more)

### Community 20 - "format_preview_html"
Cohesion: 0.04
Nodes (28): _button_outline_text_color(), _contrast_ratio(), _derive_dark_palette(), format_master_md(), safe_slug(), _write_persisted_file(), _attr(), _css_color() (+20 more)

### Community 21 - "DesignSystemGenerator"
Cohesion: 0.05
Nodes (15): _collect_dial_conflicts(), DesignSystemGenerator, _light_mode_search_query(), _palette_is_dark(), _pattern_is_landing(), _relative_luminance(), _resolve_dial(), _style_is_blur_heavy() (+7 more)

### Community 22 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _passes_threshold(), _query_coverage(), _rtl_row_filter(), _search_csv(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 26 - ".constructor"
Cohesion: 0.04
Nodes (15): Bm, Cm, Dm, Em, Fm, Im, Lm, Mm (+7 more)

### Community 27 - "BM25"
Cohesion: 0.17
Nodes (3): BM25, _get_bm25(), _suggest_identities()

### Community 28 - "search"
Cohesion: 0.22
Nodes (8): _contains_phrase(), detect_domain(), _exact_match_diagnostic(), _normalize(), _normalize_rtl_level(), _rewrite_query_for_domain(), search(), _search_csv_detailed()

### Community 29 - "parse_decision_rules"
Cohesion: 0.27
Nodes (4): apply_decision_rules(), _object_without_duplicates(), parse_decision_rules(), _validate_action()

### Community 31 - "Ponytail Help"
Cohesion: 0.22
Nodes (8): Band (Claude Code), Configure Default Mode, Deactivate, Levels, More, Ponytail Help, Skills, Update

### Community 32 - "API anahtarları ve yayın: GitHub Secrets ile"
Cohesion: 0.06
Nodes (28): API anahtarları ve yayın: GitHub Secrets ile, Cloudflare, E-posta (SMTP), Google (Analytics ve Search Console), İş akışları (GitHub › Actions), Kurulum bitince, Meta: WhatsApp ve Instagram, Secret listesi (+20 more)

### Community 33 - "test_design_system_mode.py"
Cohesion: 0.06
Nodes (13): _derive_light_palette(), _filter_anti_patterns_for_mode(), hex_to_ansi(), _query_wants_dark(), _resolve_color_mode(), _select_palette_for_mode(), _style_is_dark_primary(), _style_suits_light_mode() (+5 more)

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
Cohesion: 0.16
Nodes (3): bm(), _m, xm()

### Community 41 - "cloudflare_setup.py"
Cohesion: 0.34
Nodes (10): cf(), do_cert(), do_dns(), do_gsc(), do_settings(), do_turnstile(), env_get(), env_set() (+2 more)

### Community 43 - "PublicPagesTests"
Cohesion: 0.04
Nodes (16): server_error(), DealerApplicationForm, Meta, BusinessType, Meta, DealerApplication, Meta, Region (+8 more)

### Community 46 - "ag"
Cohesion: 0.12
Nodes (5): $a, ag, eg, hg(), JA()

### Community 47 - ".loadMesh"
Cohesion: 0.27
Nodes (4): Jp(), $p(), Yp(), za

### Community 48 - "t"
Cohesion: 0.08
Nodes (20): al(), cd(), c(), dc, t(), hd(), i(), ld() (+12 more)

### Community 54 - ".parse"
Cohesion: 0.18
Nodes (4): Dp, Lp, Pp, Rp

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

### Community 63 - "Ki"
Cohesion: 0.22
Nodes (7): dh(), In(), Ji(), Ki(), nn(), Rn, wn()

### Community 65 - "django_db"
Cohesion: 0.06
Nodes (16): Migration, Migration, optimize_image_field(), Migration, Migration, Migration, Migration, move_poses_to_library() (+8 more)

### Community 66 - "ponytail-review/SKILL.md"
Cohesion: 0.40
Nodes (4): 1. Understand first, 2. Look for, 3. Check before you report, 4. Output

### Community 70 - "core/admin.py"
Cohesion: 0.06
Nodes (12): CampaignAdmin, ProductAdmin, ProductGroupAdmin, ProductImageInline, ProductInline, thumb(), GiftRequestInline, new_gift_badge() (+4 more)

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
Nodes (20): ApiError, _check_https(), download(), request_json(), refresh_token(), sync(), from_address(), send_site_mail() (+12 more)

### Community 94 - "Zb"
Cohesion: 0.06
Nodes (3): jd(), _n, Zb

### Community 95 - "Ks"
Cohesion: 0.11
Nodes (10): cl, createThumbnail(), hy, Ks, lc, Qn, sh(), vh() (+2 more)

### Community 96 - "_detect_page_type"
Cohesion: 0.28
Nodes (5): _detect_page_type(), format_page_override_md(), _generate_intelligent_overrides(), test_keywords_inside_other_words_do_not_match(), test_whole_words_and_plurals_still_match()

### Community 98 - "mr"
Cohesion: 0.07
Nodes (6): cc, fg, ks, mr, na, xa

### Community 99 - "wc"
Cohesion: 0.06
Nodes (4): bind(), getValue(), Su, wc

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
Cohesion: 0.11
Nodes (12): af, cb(), db(), Gc, hb, lb(), lf(), pb() (+4 more)

### Community 106 - "Y"
Cohesion: 0.11
Nodes (3): it, J, Y

### Community 107 - "ny"
Cohesion: 0.18
Nodes (4): ey(), Fl, iy, ry

### Community 109 - "Bh"
Cohesion: 0.08
Nodes (24): addInitializer(), Bh(), bu, createProperty(), _$Ei(), m(), _$Eu(), finalize() (+16 more)

### Community 110 - "Ct"
Cohesion: 0.07
Nodes (20): _$EM(), _$ET(), Gn, Ct(), jc(), mh(), S(), Nc() (+12 more)

### Community 111 - "ls"
Cohesion: 0.10
Nodes (3): cs, hs, ls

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
Cohesion: 0.12
Nodes (22): Bo(), Co(), Do(), Fo(), getPoint(), go(), Ho(), Io() (+14 more)

### Community 125 - "ay"
Cohesion: 0.12
Nodes (5): ay, oy, sy, zd(), Se()

### Community 127 - "launch.py"
Cohesion: 0.08
Nodes (19): _status_rows(), dashboard_callback(), smtp_configured(), _admin(), build_sections(), page_url(), _field_default(), is_placeholder() (+11 more)

### Community 128 - "fy"
Cohesion: 0.07
Nodes (4): fy, Pg, vg(), yg

### Community 130 - "Kv"
Cohesion: 0.10
Nodes (4): Id, Kv, la, Ee()

### Community 131 - "mf"
Cohesion: 0.10
Nodes (6): If, mf, sf, Sf, vf, xf

### Community 134 - "un"
Cohesion: 0.12
Nodes (3): pc, rs, un()

### Community 138 - "Rl"
Cohesion: 0.13
Nodes (6): Dl(), fl(), gl(), ml(), Rl, wl

### Community 140 - "ya"
Cohesion: 0.17
Nodes (3): createNodeMesh(), da, ya

### Community 142 - ".dispatchEvent"
Cohesion: 0.14
Nodes (5): dispose(), dt, fr, qm, vr

### Community 143 - "i"
Cohesion: 0.12
Nodes (13): Fv(), i, Jf(), rp(), sp(), ty(), Uc(), r() (+5 more)

### Community 146 - "el"
Cohesion: 0.11
Nodes (4): el, _l, xl, yl

### Community 147 - "ap"
Cohesion: 0.11
Nodes (5): ap, Cp, Ep, Sp, wp

### Community 148 - "ox"
Cohesion: 0.12
Nodes (4): gy, ox, Qy, yy

### Community 149 - "K"
Cohesion: 0.29
Nodes (4): et, j(), K(), R()

### Community 153 - "Rh"
Cohesion: 0.13
Nodes (14): au(), fh(), fu(), gu(), Hh(), jh(), kh(), mu() (+6 more)

### Community 157 - "ll"
Cohesion: 0.17
Nodes (5): ll, rl(), sl(), so, Vc()

### Community 159 - "DealerApplicationAdmin"
Cohesion: 0.20
Nodes (3): BusinessTypeAdmin, DealerApplicationAdmin, RegionAdmin

### Community 160 - "GiftRequestAdmin"
Cohesion: 0.11
Nodes (4): tel_href(), CouponAdmin, GiftRequestAdmin, StarCardAdmin

### Community 162 - ".constructor"
Cohesion: 0.22
Nodes (9): Bt(), Gt(), Ht(), kt(), Nt(), Ot(), Qt(), Rt() (+1 more)

### Community 163 - "rA"
Cohesion: 0.29
Nodes (3): eA(), r(), rA()

### Community 164 - "bl"
Cohesion: 0.13
Nodes (4): bl, Fp, np(), vl

### Community 165 - "Ql"
Cohesion: 0.10
Nodes (4): gc, n, op(), Ql

### Community 167 - "setValues"
Cohesion: 0.11
Nodes (6): dl, hl, Kp(), pl, setValues(), ul

### Community 169 - "qc"
Cohesion: 0.24
Nodes (6): qc(), d(), g(), m(), o(), u()

### Community 173 - "deploy.yml"
Cohesion: 0.20
Nodes (9): render(), ci_push_secrets.sh script, concurrency, cancel-in-progress, group, jobs, name, permissions (+1 more)

### Community 175 - "adimlar"
Cohesion: 0.20
Nodes (10): default, description, required, description, required, adimlar, gsc_dogrulama, on (+2 more)

### Community 178 - "en"
Cohesion: 0.31
Nodes (10): en(), fd(), G(), j(), Q(), V(), W(), gh() (+2 more)

### Community 179 - "seo.py"
Cohesion: 0.36
Nodes (7): _business(), canonical_url(), jsonld(), og_image_url(), origin(), _real(), canonical_url()

### Community 180 - "env"
Cohesion: 0.22
Nodes (9): CF_ACCOUNT_ID, CF_API_TOKEN, CF_ZONE_ID, GSC_VERIFICATION, HOST_KEY, SITE_DOMAIN, SSH_KEY, STEPS (+1 more)

### Community 181 - "steps"
Cohesion: 0.12
Nodes (16): env, environment, if, runs-on, steps, VPS_HOST, VPS_PORT, VPS_USER (+8 more)

### Community 182 - "yo"
Cohesion: 0.20
Nodes (3): Ao(), tl(), yo

### Community 183 - "s_"
Cohesion: 0.19
Nodes (5): Gg, c(), h(), l(), s_

### Community 184 - "nc"
Cohesion: 0.06
Nodes (7): ac, hc, hp, nc, oc, rc, sc

### Community 190 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 192 - "env"
Cohesion: 0.18
Nodes (11): DEFAULT_FROM_EMAIL, DJANGO_ADMIN_URL, EMAIL_HOST, EMAIL_HOST_PASSWORD, EMAIL_HOST_USER, EMAIL_PORT, HOST_KEY, SSH_KEY (+3 more)

### Community 198 - "Hm"
Cohesion: 0.43
Nodes (3): Gm(), Hm, zm()

### Community 201 - "resolve_preview_locale"
Cohesion: 0.22
Nodes (4): _chinese_script(), _infer_chinese_lang(), resolve_preview_locale(), TestChineseScriptInference

### Community 206 - "md"
Cohesion: 0.38
Nodes (7): d(), md(), b(), v(), x(), y(), p()

### Community 209 - "Zm"
Cohesion: 0.40
Nodes (5): ef, nf, rf(), tf, Zm

### Community 212 - "$i"
Cohesion: 0.40
Nodes (3): $i(), It(), Mt()

### Community 217 - ".setHSL"
Cohesion: 0.33
Nodes (3): dn(), Er(), pn()

### Community 220 - ".[Qy]"
Cohesion: 0.50
Nodes (3): Fy(), Ny(), Uy()

### Community 222 - "split_values"
Cohesion: 0.47
Nodes (3): split_values(), style_identities(), TestStyleIdentityContract

### Community 225 - "_query_wants_app_shell"
Cohesion: 0.40
Nodes (3): _matches_phrase(), _query_wants_app_shell(), _query_wants_dense_style()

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2090 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **137 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `$` connect `$` to `ix`, `constructor`, `vn`, `E_`, `zl`, `.constructor`, `_m`, `fn`, `Es`, `ag`, `.loadMesh`, `t`, `On`, `bn`, `Tv`, `Gr`, `.parse`, `yu`, `zn`, `Ki`, `ua`, `Zb`, `Ks`, `mr`, `wc`, `Yx`, `Mc`, `s`, `sn`, `zf`, `Y`, `ny`, `Sr`, `Bh`, `Ct`, `ls`, `Ss`, `Tc`, `Sa`, `us`, `uc`, `rh`, `.constructor`, `tn`, `Io`, `CE`, `jm`, `Hn`, `ay`, `ws`, `fy`, `gs`, `Kv`, `mf`, `Na`, `eo`, `un`, `nl`, `Gy`, `d_`, `Rl`, `.setupScene`, `ya`, `cv`, `.dispatchEvent`, `i`, `Qr`, `ao`, `el`, `ap`, `ox`, `K`, `Vm`, `Xa`, `zf`, `Rh`, `_o`, `ll`, `vc`, `aa`, `.constructor`, `rA`, `bl`, `Ql`, `Ia`, `setValues`, `kn`, `qc`, `Pv`, `hf`, `kl`, `ny`, `An`, `en`, `yo`, `s_`, `nc`, `tr`, `bg`, `bo`, `Vv`, `qy`, `.constructor`, `Hm`, `md`, `oo`, `Zm`, `Ha`, `fo`, `$i`, `Ja`, `jv`, `Ln`, `.setHSL`, `vo`, `.[Qy]`, `il`, `hh`, `.processBufferView`, `extendMaterialParams`, `lo`, `Np`, `Sl`, `Tl`, `Lc`, `a`, `_$AK`, `getTangent`, `getUpdateComplete`, `.raycast`, `Qu`, `Zp`?**
  _High betweenness centrality (0.387) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `$` (e.g. with `An()` and `b()`) actually correct?**
  _`$` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DEBIAN_FRONTEND` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07816455696202532 - nodes in this community are weakly interconnected._
- **Why does `ix` connect `ix` to `qy`, `s`, `fn`, `$`, `ox`, `.colorFromRgb`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Should `core/admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05878084179970972 - nodes in this community are weakly interconnected._
- **Why does `vn` connect `vn` to `Na`, `un`, `nl`, `d_`, `.setupScene`, `ya`, `cv`, `$`, `.dispatchEvent`, `ao`, `.constructor`, `.constructor`, `rA`, `_m`, `Es`, `t`, `ny`, `Tv`, `s_`, `tr`, `.setAttribute`, `.constructor`, `.angleTo`, `.normalize`, `md`, `.hitFromPoint`, `.constructor`, `s`, `zf`, `.updateSurfaceHotspot`, `us`, `rh`, `uc`, `jm`, `ay`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._