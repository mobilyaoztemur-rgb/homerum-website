# Graph Report - homerum--website  (2026-12-08)

## Corpus Check
- 159 files · ~242,933 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 56 file(s) not represented in the graph (top: .csv 38, (none) 9, .woff2 4)
- WARNING: 56 of 261 files seen (21%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 4358 nodes · 7876 edges · 242 communities (107 shown, 135 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 399 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8596fd11`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- swiper-bundle.min.js
- CatalogRefreshTest
- core/admin.py
- design_system.py
- validate_data.py
- site_tags.py
- OptimizedImagesMixin
- core/views.py
- os
- glightbox.min.js
- core/models.py
- format_tokens_css
- rewards/models.py
- core/admin.py
- $
- ix
- _detect_page_type
- vn
- UI/UX Pro Max - Design Intelligence
- rewards/views.py
- format_ascii_box
- DesignSystemGenerator
- format_preview_html
- core.py
- E_
- seed_site.py
- .constructor
- BM25
- search
- parse_decision_rules
- TestWebStackFreshness
- Ponytail Help
- Homerum web sitesi: eksikler ve yapılacaklar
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
- TestDiagnosticsContracts
- Es
- TestTraditionalChineseAliases
- zn
- TestTextLayoutDataContracts
- t
- _stack_row_filter
- On
- bn
- Tv
- Gr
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
- Integrations
- CLAUDE.md
- .claude/CLAUDE.md
- backup.sh
- cloudflare-ips.sh
- setup.sh
- update.sh
- Zb
- Ks
- test_skill_script_paths.py
- TestTokenizer
- mr
- wc
- Yx
- Mc
- s
- constructor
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
- Ql
- ox
- ua
- .getDependency
- Pg
- ap
- Rh
- zl
- _o
- ll
- vc
- DealerApplicationAdmin
- display
- aa
- .constructor
- nc
- bl
- ._loadLight
- Ia
- setValues
- kn
- Pv
- .constructor
- kl
- Xa
- TestNativeDesktopStackFreshness
- GiftRequestAdmin
- oc
- An
- en
- hh
- ul
- qc
- yo
- sn
- Ki
- sc
- bg
- bo
- Fp
- Vv
- search_stack
- CouponBatchAdmin
- TestFormErrorHandling
- IntegrationsForm
- .add
- md
- .setHSL
- .loadMesh
- Hm
- qy
- Ln
- .setStyle
- build_mo.py
- TestAmbientMotionPresets
- TestMapGuidance
- oo
- _query_wants_app_shell
- Zm
- yl
- fo
- $i
- Ja
- jv
- yg
- vo
- TestImeGuidance
- BusinessTypeAdmin
- .[Qy]
- Ml
- rA
- TestTextLayoutRetrieval
- Cp
- Ep
- extendMaterialParams
- .writeNode
- a
- _$AK
- getValue
- getTangent
- getUpdateComplete
- lo
- Np
- Qu
- Sl
- Zp
- Tl
- Xc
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
- `dashboard_callback()` --uses--> `Coupon`  [INFERRED]
  core/dashboard.py → rewards/models.py
- `dashboard_callback()` --uses--> `GiftRequest`  [INFERRED]
  core/dashboard.py → rewards/models.py
- `dashboard_callback()` --uses--> `StarCard`  [INFERRED]
  core/dashboard.py → rewards/models.py
- `build_sections()` --uses--> `CouponBatch`  [INFERRED]
  core/launch.py → rewards/models.py
- `apply()` --uses--> `SiteSettings`  [INFERRED]
  dealers/views.py → core/models.py

## Import Cycles
- None detected.

## Communities (242 total, 135 thin omitted)

### Community 0 - "swiper-bundle.min.js"
Cohesion: 0.08
Nodes (42): m, Me(), a(), b(), c(), D(), O(), Ce() (+34 more)

### Community 2 - "core/admin.py"
Cohesion: 0.05
Nodes (14): GroupAdmin, HomeSectionAdmin, HomiCharacterAdmin, HomiPoseAdmin, InfoCardAdmin, InstagramPostAdmin, IntegrationsAdmin, PageAdmin (+6 more)

### Community 3 - "design_system.py"
Cohesion: 0.06
Nodes (11): _char_display_width(), _chinese_script(), _infer_chinese_lang(), resolve_preview_locale(), _split_word_to_width(), format_output(), _require_design_system(), validate_args() (+3 more)

### Community 4 - "validate_data.py"
Cohesion: 0.06
Nodes (44): read_rows(), TestAccessibilityGuidance, TestChartsTypographyAndIcons, TestCurrentReactGuidance, TestSemanticColors, TestGeneratedCatalogContract, _catalog_date(), _check_app_interface_contract() (+36 more)

### Community 5 - "site_tags.py"
Cohesion: 0.20
Nodes (14): campaign_whatsapp(), directions_url(), field(), homi_src(), icon(), instagram_url(), map_embed_url(), place_url() (+6 more)

### Community 6 - "OptimizedImagesMixin"
Cohesion: 0.09
Nodes (10): Product, Meta, ProductImage, Meta, optimize_image_field(), OptimizedImagesMixin, Meta, TeamMember (+2 more)

### Community 7 - "core/views.py"
Cohesion: 0.05
Nodes (24): Campaign, Meta, CampaignQuerySet, ProductGroup, Meta, tr_slugify(), group_detail(), group_list() (+16 more)

### Community 8 - "os"
Cohesion: 0.12
Nodes (3): env_bool(), env_list(), main()

### Community 9 - "glightbox.min.js"
Cohesion: 0.22
Nodes (23): a(), b(), c(), d(), e(), f(), g(), h() (+15 more)

### Community 10 - "core/models.py"
Cohesion: 0.10
Nodes (9): site(), Command, MaintenanceModeMiddleware, Page, Meta, SingletonModel, Meta, SiteSettings (+1 more)

### Community 11 - "format_tokens_css"
Cohesion: 0.08
Nodes (15): build_design_tokens(), _css_font_family(), format_tokens_css(), format_tokens_dtcg(), generate_design_system(), persist_design_system(), _root_block(), _token_color_entries() (+7 more)

### Community 12 - "rewards/models.py"
Cohesion: 0.10
Nodes (9): normalize_phone(), Coupon, Meta, CouponBatch, Meta, new_code(), normalize_code(), StarCard (+1 more)

### Community 13 - "core/admin.py"
Cohesion: 0.07
Nodes (12): CampaignAdmin, ProductAdmin, ProductGroupAdmin, ProductImageInline, ProductInline, thumb(), GiftRequestInline, new_gift_badge() (+4 more)

### Community 14 - "$"
Cohesion: 0.01
Nodes (328): $, __, _a, a_, Aa, Ac, Ad, aE (+320 more)

### Community 16 - "_detect_page_type"
Cohesion: 0.28
Nodes (5): _detect_page_type(), format_page_override_md(), _generate_intelligent_overrides(), test_keywords_inside_other_words_do_not_match(), test_whole_words_and_plurals_still_match()

### Community 18 - "UI/UX Pro Max - Design Intelligence"
Cohesion: 0.11
Nodes (18): Before Delivering App UI, Example Workflow, If a search returns 0 results, Output Formats, Query Contract, Rule Categories by Priority, Running the search tool, Step 1: Analyze User Requirements (+10 more)

### Community 19 - "rewards/views.py"
Cohesion: 0.07
Nodes (20): from_address(), send_site_mail(), HomiCharacter, Meta, notify_new_application(), is_enabled(), site_key(), verify() (+12 more)

### Community 20 - "format_ascii_box"
Cohesion: 0.13
Nodes (10): ansi_ljust(), display_width(), format_ascii_box(), add_wrapped(), wrap_text(), format_markdown(), _mode_support_labels(), section_header() (+2 more)

### Community 21 - "DesignSystemGenerator"
Cohesion: 0.05
Nodes (13): _collect_dial_conflicts(), DesignSystemGenerator, _light_mode_search_query(), _pattern_is_landing(), _resolve_dial(), _style_is_blur_heavy(), TestReasoningMatch, read_rows() (+5 more)

### Community 22 - "format_preview_html"
Cohesion: 0.04
Nodes (30): _button_outline_text_color(), _contrast_ratio(), format_master_md(), _palette_is_dark(), _relative_luminance(), safe_slug(), _write_persisted_file(), _attr() (+22 more)

### Community 23 - "core.py"
Cohesion: 0.13
Nodes (7): _passes_threshold(), _query_coverage(), _rtl_row_filter(), _search_csv(), _style_search_destination(), _suggest_terms(), _synonym_rule()

### Community 25 - "seed_site.py"
Cohesion: 0.05
Nodes (20): Migration, Migration, Migration, Migration, Migration, move_poses_to_library(), Migration, Migration (+12 more)

### Community 26 - ".constructor"
Cohesion: 0.04
Nodes (14): Bm, Cm, Dm, Em, Fm, Im, Lm, Mm (+6 more)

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

### Community 32 - "Homerum web sitesi: eksikler ve yapılacaklar"
Cohesion: 0.20
Nodes (9): 1. Sitede görünen yer tutucular (yayından önce düzelmeli), 2. Homerum'dan gelecek bilgi ve görseller, 3. Dış kurulumlar (hesaplar), 4. Geliştirme, 5. Yol haritası (dokümanın 7. bölümü), Homerum web sitesi: eksikler ve yapılacaklar, Kararlar, Kodu hazır, bilgi/hesap bekleyenler (+1 more)

### Community 33 - "test_design_system_mode.py"
Cohesion: 0.06
Nodes (14): _derive_dark_palette(), _derive_light_palette(), _filter_anti_patterns_for_mode(), hex_to_ansi(), _query_wants_dark(), _resolve_color_mode(), _select_palette_for_mode(), _style_is_dark_primary() (+6 more)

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

### Community 41 - "RtlFilterTest"
Cohesion: 0.17
Nodes (3): read_rows(), RtlDataContractTest, RtlFilterTest

### Community 44 - "Es"
Cohesion: 0.08
Nodes (3): Es, il, p()

### Community 46 - "zn"
Cohesion: 0.07
Nodes (6): $a, ag, eg, hg(), JA(), zn

### Community 48 - "t"
Cohesion: 0.06
Nodes (24): al(), cd(), c(), dc, Dp, t(), hd(), i() (+16 more)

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

### Community 76 - "Integrations"
Cohesion: 0.11
Nodes (13): ApiError, _check_https(), download(), request_json(), refresh_token(), sync(), _clean(), send_notification() (+5 more)

### Community 95 - "Ks"
Cohesion: 0.08
Nodes (11): cl, createThumbnail(), dl, Ks, lc, Ns, Qn, sh() (+3 more)

### Community 96 - "test_skill_script_paths.py"
Cohesion: 0.38
Nodes (3): resolve(), shipped_invocations(), SkillScriptPathsTest

### Community 98 - "mr"
Cohesion: 0.08
Nodes (5): fg, ks, mr, na, xa

### Community 101 - "Yx"
Cohesion: 0.08
Nodes (3): Bx, Jx, Yx

### Community 103 - "s"
Cohesion: 0.08
Nodes (21): clone(), DS, FS(), GS(), HS(), ip(), IS(), Js() (+13 more)

### Community 104 - "constructor"
Cohesion: 0.07
Nodes (21): _$AE(), C(), connectedCallback(), constructor(), copy(), createRenderRoot(), _d, _$E_() (+13 more)

### Community 105 - "zf"
Cohesion: 0.07
Nodes (15): af, cb(), ct(), db(), Gc, hb, ht(), lb() (+7 more)

### Community 106 - "Y"
Cohesion: 0.09
Nodes (7): et, it, j(), J, K(), R(), Y

### Community 107 - "ny"
Cohesion: 0.08
Nodes (6): ey(), Fl, iy, ny, ry, sy

### Community 109 - "Bh"
Cohesion: 0.08
Nodes (24): addInitializer(), Bh(), bu, createProperty(), _$Ei(), m(), _$Eu(), finalize() (+16 more)

### Community 110 - "Ct"
Cohesion: 0.08
Nodes (19): _$EM(), _$ET(), Gn, Ct(), jc(), mh(), S(), Nc() (+11 more)

### Community 111 - "ls"
Cohesion: 0.09
Nodes (3): cs, hs, ls

### Community 112 - "Ss"
Cohesion: 0.08
Nodes (3): hn(), Ss, tr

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
Cohesion: 0.12
Nodes (22): Bo(), Co(), Do(), Fo(), getPoint(), go(), Ho(), Io() (+14 more)

### Community 125 - "ay"
Cohesion: 0.14
Nodes (3): ay, oy, zd()

### Community 127 - "launch.py"
Cohesion: 0.13
Nodes (12): LaunchTaskAdmin, dashboard_callback(), smtp_configured(), _admin(), build_sections(), page_url(), _field_default(), is_placeholder() (+4 more)

### Community 130 - "Kv"
Cohesion: 0.10
Nodes (4): Id, Kv, la, Ee()

### Community 131 - "mf"
Cohesion: 0.10
Nodes (6): If, mf, sf, Sf, vf, xf

### Community 132 - "Na"
Cohesion: 0.12
Nodes (4): eA(), ga, Na, Oa()

### Community 134 - "un"
Cohesion: 0.12
Nodes (3): pc, rs, un()

### Community 135 - "nl"
Cohesion: 0.11
Nodes (3): fromJSON(), nl, s_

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
Nodes (5): dispose(), dt, fr, qm, vr

### Community 143 - "i"
Cohesion: 0.12
Nodes (13): Fv(), i, Jf(), rp(), sp(), ty(), Uc(), r() (+5 more)

### Community 147 - "Ql"
Cohesion: 0.13
Nodes (3): gc, op(), Ql

### Community 148 - "ox"
Cohesion: 0.12
Nodes (4): gy, ox, Qy, yy

### Community 149 - "ua"
Cohesion: 0.14
Nodes (3): r(), oa, ua

### Community 152 - "ap"
Cohesion: 0.14
Nodes (3): ap, Sp, wp

### Community 153 - "Rh"
Cohesion: 0.13
Nodes (14): au(), fh(), fu(), gu(), Hh(), jh(), kh(), mu() (+6 more)

### Community 157 - "ll"
Cohesion: 0.17
Nodes (5): ll, rl(), sl(), so, Vc()

### Community 162 - ".constructor"
Cohesion: 0.22
Nodes (9): Bt(), Gt(), Ht(), kt(), Nt(), Ot(), Qt(), Rt() (+1 more)

### Community 165 - "._loadLight"
Cohesion: 0.18
Nodes (3): cc, hc, hp

### Community 167 - "setValues"
Cohesion: 0.17
Nodes (4): Ha, pl, setValues(), Ta

### Community 171 - ".constructor"
Cohesion: 0.20
Nodes (4): Gg, c(), h(), l()

### Community 176 - "oc"
Cohesion: 0.20
Nodes (3): ac, hy, oc

### Community 178 - "en"
Cohesion: 0.31
Nodes (10): en(), fd(), G(), j(), Q(), V(), W(), gh() (+2 more)

### Community 179 - "hh"
Cohesion: 0.20
Nodes (3): hh, uh(), Vm

### Community 180 - "ul"
Cohesion: 0.18
Nodes (3): hl, Kp(), ul

### Community 181 - "qc"
Cohesion: 0.24
Nodes (6): qc(), d(), g(), m(), o(), u()

### Community 182 - "yo"
Cohesion: 0.20
Nodes (3): Ao(), tl(), yo

### Community 183 - "sn"
Cohesion: 0.20
Nodes (6): disconnectedCallback(), pg, sn, tc, xd, zb

### Community 184 - "Ki"
Cohesion: 0.22
Nodes (7): dh(), In(), Ji(), Ki(), nn(), Rn, wn()

### Community 188 - "Fp"
Cohesion: 0.22
Nodes (3): Fp, np(), xl

### Community 190 - "search_stack"
Cohesion: 0.25
Nodes (5): _exact_stack_identifier(), _legacy_successor_guidance(), _project_row(), search_stack(), _valid_max_results()

### Community 195 - "md"
Cohesion: 0.38
Nodes (6): d(), md(), b(), v(), x(), y()

### Community 196 - ".setHSL"
Cohesion: 0.33
Nodes (3): dn(), Er(), pn()

### Community 197 - ".loadMesh"
Cohesion: 0.29
Nodes (3): Ga, $p(), za

### Community 198 - "Hm"
Cohesion: 0.43
Nodes (3): Gm(), Hm, zm()

### Community 208 - "_query_wants_app_shell"
Cohesion: 0.40
Nodes (3): _matches_phrase(), _query_wants_app_shell(), _query_wants_dense_style()

### Community 209 - "Zm"
Cohesion: 0.40
Nodes (5): ef, nf, rf(), tf, Zm

### Community 212 - "$i"
Cohesion: 0.40
Nodes (3): $i(), It(), Mt()

### Community 220 - ".[Qy]"
Cohesion: 0.50
Nodes (3): Fy(), Ny(), Uy()

### Community 226 - "extendMaterialParams"
Cohesion: 0.67
Nodes (3): extendMaterialParams(), getMaterialType(), lp()

## Knowledge Gaps
- **135 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `$` connect `$` to `ix`, `vn`, `E_`, `.constructor`, `_m`, `fn`, `Es`, `zn`, `t`, `On`, `bn`, `Tv`, `Gr`, `Zb`, `Ks`, `mr`, `wc`, `Yx`, `Mc`, `s`, `constructor`, `zf`, `Y`, `ny`, `Sr`, `Bh`, `Ct`, `ls`, `Ss`, `_n`, `Tc`, `Sa`, `us`, `uc`, `rh`, `.constructor`, `tn`, `Io`, `CE`, `jm`, `Hn`, `ay`, `ws`, `fy`, `gs`, `Kv`, `mf`, `Na`, `eo`, `un`, `nl`, `Gy`, `d_`, `Rl`, `.setupScene`, `ya`, `cv`, `.dispatchEvent`, `i`, `Qr`, `ao`, `el`, `Ql`, `ox`, `ua`, `.getDependency`, `Pg`, `ap`, `Rh`, `zl`, `_o`, `ll`, `vc`, `aa`, `.constructor`, `nc`, `bl`, `._loadLight`, `Ia`, `setValues`, `kn`, `Pv`, `.constructor`, `kl`, `Xa`, `oc`, `An`, `en`, `hh`, `ul`, `qc`, `yo`, `sn`, `Ki`, `sc`, `bg`, `bo`, `Fp`, `Vv`, `.add`, `md`, `.setHSL`, `.loadMesh`, `Hm`, `qy`, `Ln`, `oo`, `Zm`, `yl`, `fo`, `$i`, `Ja`, `jv`, `yg`, `vo`, `.[Qy]`, `Ml`, `rA`, `Cp`, `Ep`, `extendMaterialParams`, `.writeNode`, `a`, `_$AK`, `getValue`, `getTangent`, `getUpdateComplete`, `lo`, `Np`, `Qu`, `Sl`, `Zp`, `Tl`, `Xc`, `Lc`?**
  _High betweenness centrality (0.489) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `$` (e.g. with `An()` and `b()`) actually correct?**
  _`$` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `swiper-bundle.min.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07685185185185185 - nodes in this community are weakly interconnected._
- **Why does `E_` connect `E_` to `d_`, `fn`, `.setupScene`, `.constructor`, `Ct`, `$`, `.present`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `core/admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05325140809011777 - nodes in this community are weakly interconnected._
- **Why does `vn` connect `vn` to `Na`, `un`, `nl`, `d_`, `.setupScene`, `ya`, `cv`, `$`, `.dispatchEvent`, `ao`, `E_`, `.constructor`, `_m`, `.constructor`, `Es`, `t`, `bn`, `Tv`, `.normalize`, `rA`, `Ks`, `.writeNode`, `s`, `zf`, `ny`, `Ss`, `us`, `uc`, `rh`, `.constructor`, `jm`, `ay`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Should `design_system.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05593803786574871 - nodes in this community are weakly interconnected._