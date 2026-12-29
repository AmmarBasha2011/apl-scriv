Last updated: 2026-12-06

# مكتبة scriv للغة APL

مكتبة scriv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scriv`.

## التثبيت

```
عمار مكتبة تحميل scriv
```

أو من داخل مشروعك:

```apl
استورد scriv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scriv`، فلازم تكون متسطبة:

```
pip install scriv
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 78، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكريف_إعداد_إعداد` | `scriv.config.Config` | دالة |
| `سكريف_إعداد_إعداد_اقرأ` | `scriv.config.Config.read` | دالة |
| `سكريف_إعداد_إعداد_اقرأ_ملف_قيمة` | `scriv.config.Config.read_file_value` | دالة |
| `سكريف_إعداد_إعداد_اقرأ_واحد_إعداد` | `scriv.config.Config.read_one_config` | دالة |
| `سكريف_إعداد_إعداد_اقرأ_واحد_تومل` | `scriv.config.Config.read_one_toml` | دالة |
| `سكريف_إعداد_إعداد_جلب_ضبط_خيار` | `scriv.config.Config.get_set_option` | دالة |
| `سكريف_إعداد_إعداد_ريسولف_قيمة` | `scriv.config.Config.resolve_value` | دالة |
| `سكريف_إعداد_سوبسيت_فاليداتور` | `scriv.config.subset_validator` | دالة |
| `سكريف_إعداد_فاليداتور_يكسيبتيونس` | `scriv.config.validator_exceptions` | دالة |
| `سكريف_إعداد_كونفيرت_قائمة` | `scriv.config.convert_list` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج` | `scriv.changelog.Changelog` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_أضف_ينتري` | `scriv.changelog.Changelog.add_entry` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_اقرأ` | `scriv.changelog.Changelog.read` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_اكتب` | `scriv.changelog.Changelog.write` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_فورمات_تولس` | `scriv.changelog.Changelog.format_tools` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_ينتري_نص` | `scriv.changelog.Changelog.entry_text` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_ينتري_هيدير` | `scriv.changelog.Changelog.entry_header` | دالة |
| `سكريف_تشانجيلوج_تشانجيلوج_ينتريس` | `scriv.changelog.Changelog.entries` | دالة |
| `سكريف_تشانجيلوج_فراجمينت` | `scriv.changelog.Fragment` | دالة |
| `سكريف_تشانجيلوج_فراجمينت_اقرأ` | `scriv.changelog.Fragment.read` | دالة |
| `سكريف_تشانجيلوج_فراجمينت_اكتب` | `scriv.changelog.Fragment.write` | دالة |
| `سكريف_جيتينفو_جلب_جيثوب_ريبوس` | `scriv.gitinfo.get_github_repos` | دالة |
| `سكريف_جيتينفو_جيت_أضف` | `scriv.gitinfo.git_add` | دالة |
| `سكريف_جيتينفو_جيت_إعداد` | `scriv.gitinfo.git_config` | دالة |
| `سكريف_جيتينفو_جيت_إعداد_منطقي` | `scriv.gitinfo.git_config_bool` | دالة |
| `سكريف_جيتينفو_جيت_رم` | `scriv.gitinfo.git_rm` | دالة |
| `سكريف_جيتينفو_جيت_يديت` | `scriv.gitinfo.git_edit` | دالة |
| `سكريف_جيتينفو_كورينت_برانتش_اسم` | `scriv.gitinfo.current_branch_name` | دالة |
| `سكريف_جيتينفو_وسير_نيك` | `scriv.gitinfo.user_nick` | دالة |
| `سكريف_جيثوب_إنشاء_ريليس` | `scriv.github.create_release` | دالة |
| `سكريف_جيثوب_اوث_هيديرس` | `scriv.github.auth_headers` | دالة |
| `سكريف_جيثوب_تشيك_وك` | `scriv.github.check_ok` | دالة |
| `سكريف_جيثوب_جلب_ريليسيس` | `scriv.github.get_releases` | دالة |
| `سكريف_جيثوب_جيثوب_باجيناتيد` | `scriv.github.github_paginated` | دالة |
| `سكريف_جيثوب_حدّث_ريليس` | `scriv.github.update_release` | دالة |
| `سكريف_سكريف_سكريف` | `scriv.scriv.Scriv` | دالة |
| `سكريف_سكريف_سكريف_تشانجيلوج` | `scriv.scriv.Scriv.changelog` | دالة |
| `سكريف_سكريف_سكريف_جديد_فراجمينت` | `scriv.scriv.Scriv.new_fragment` | دالة |
| `سكريف_سكريف_سكريف_سيكتيونس_فروم_فراجمينت` | `scriv.scriv.Scriv.sections_from_fragment` | دالة |
| `سكريف_سكريف_سكريف_فراجمينتس_إلى_كومبين` | `scriv.scriv.Scriv.fragments_to_combine` | دالة |
| `سكريف_سكريف_سكريف_كومبين_فراجمينتس` | `scriv.scriv.Scriv.combine_fragments` | دالة |
| `سكريف_شيل_شغّل_سيمبل_كوماند` | `scriv.shell.run_simple_command` | دالة |
| `سكريف_شيل_شغّل_شيل_كوماند` | `scriv.shell.run_shell_command` | دالة |
| `سكريف_شيل_شغّل_كوماند` | `scriv.shell.run_command` | دالة |
| `سكريف_غريل_ريسولف_ريبو` | `scriv.ghrel.resolve_repo` | دالة |
| `سكريف_فورمات_جلب_فورمات_تولس` | `scriv.format.get_format_tools` | دالة |
| `سكريف_فورمات_رست_رست_تولس` | `scriv.format_rst.RstTools` | دالة |
| `سكريف_فورمات_رست_رست_تولس_بارس_نص` | `scriv.format_rst.RstTools.parse_text` | دالة |
| `سكريف_فورمات_رست_رست_تولس_فورمات_سيكتيونس` | `scriv.format_rst.RstTools.format_sections` | دالة |
| `سكريف_فورمات_رست_رست_تولس_فورمات_هيدير` | `scriv.format_rst.RstTools.format_header` | دالة |
| `سكريف_فورمات_رست_رست_تولس_كونفيرت_إلى_ماركدون` | `scriv.format_rst.RstTools.convert_to_markdown` | دالة |
| `سكريف_فورمات_فورمات_تولس` | `scriv.format.FormatTools` | دالة |
| `سكريف_فورمات_فورمات_تولس_بارس_نص` | `scriv.format.FormatTools.parse_text` | دالة |
| `سكريف_فورمات_فورمات_تولس_فورمات_سيكتيونس` | `scriv.format.FormatTools.format_sections` | دالة |
| `سكريف_فورمات_فورمات_تولس_فورمات_هيدير` | `scriv.format.FormatTools.format_header` | دالة |
| `سكريف_فورمات_فورمات_تولس_كونفيرت_إلى_ماركدون` | `scriv.format.FormatTools.convert_to_markdown` | دالة |
| `سكريف_فورمات_مد_مد_تولس` | `scriv.format_md.MdTools` | دالة |
| `سكريف_فورمات_مد_مد_تولس_بارس_نص` | `scriv.format_md.MdTools.parse_text` | دالة |
| `سكريف_فورمات_مد_مد_تولس_فورمات_سيكتيونس` | `scriv.format_md.MdTools.format_sections` | دالة |
| `سكريف_فورمات_مد_مد_تولس_فورمات_هيدير` | `scriv.format_md.MdTools.format_header` | دالة |
| `سكريف_فورمات_مد_مد_تولس_كونفيرت_إلى_ماركدون` | `scriv.format_md.MdTools.convert_to_markdown` | دالة |
| `سكريف_ليتيرالس_بيثون_ليتيرال_فيندير` | `scriv.literals.PythonLiteralFinder` | دالة |
| `سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_تشيك_قيمة` | `scriv.literals.PythonLiteralFinder.check_value` | دالة |
| `سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_جد` | `scriv.literals.PythonLiteralFinder.find` | دالة |
| `سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_فيسيت_اسيجن` | `scriv.literals.PythonLiteralFinder.visit_Assign` | دالة |
| `سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_فيسيت_ان_اسيجن` | `scriv.literals.PythonLiteralFinder.visit_AnnAssign` | دالة |
| `سكريف_ليتيرالس_جد_ليتيرال` | `scriv.literals.find_literal` | دالة |
| `سكريف_ليتيرالس_جد_نيستيد_قيمة` | `scriv.literals.find_nested_value` | دالة |
| `سكريف_لينكتشيك_تشيك_ماركدون_لينكس` | `scriv.linkcheck.check_markdown_links` | دالة |
| `سكريف_لينكتشيك_تشيك_واحد_لينك` | `scriv.linkcheck.check_one_link` | دالة |
| `سكريف_لينكتشيك_جد_لينكس` | `scriv.linkcheck.find_links` | دالة |
| `سكريف_وتيل_سكريف_كوماند` | `scriv.util.scriv_command` | دالة |
| `سكريف_وتيل_فيرسيون` | `scriv.util.Version` | دالة |
| `سكريف_وتيل_فيرسيون_فروم_نص` | `scriv.util.Version.from_text` | دالة |
| `سكريف_وتيل_فيرسيون_هل_بريريليس` | `scriv.util.Version.is_prerelease` | دالة |
| `سكريف_وتيل_قسّم_أسطر` | `scriv.util.partition_lines` | دالة |
| `سكريف_وتيل_وردير_قاموس` | `scriv.util.order_dict` | دالة |
| `سكريف_يكسيبتيونس_سكريف_استثناء` | `scriv.exceptions.ScrivException` | دالة |
| `سكريف_إعداد_افتراضي_تشانجيلوج` | `scriv.config.DEFAULT_CHANGELOG` | ثابت |
| `سكريف_إعداد_افتراضي_فورمات` | `scriv.config.DEFAULT_FORMAT` | ثابت |
| `سكريف_جيثوب_ريليسيس_URL` | `scriv.github.RELEASES_URL` | ثابت |
| `سكريف_جيثوب_مهلة` | `scriv.github.TIMEOUT` | ثابت |
| `سكريف_فورمات_رست_رست_تولس_هيدير_CHARS` | `scriv.format_rst.RstTools.HEADER_CHARS` | ثابت |
| `سكريف_وتيل_فيرسيون_REGEX` | `scriv.util.VERSION_REGEX` | ثابت |
