"""مولّد تلقائياً — مكتبة scriv لـ APL.

مكتبة scriv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scriv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRIV_FUNCS = {
    "سكريف_إعداد_إعداد": "scriv.config.Config",
    "سكريف_إعداد_إعداد_اقرأ": "scriv.config.Config.read",
    "سكريف_إعداد_إعداد_اقرأ_ملف_قيمة": "scriv.config.Config.read_file_value",
    "سكريف_إعداد_إعداد_اقرأ_واحد_إعداد": "scriv.config.Config.read_one_config",
    "سكريف_إعداد_إعداد_اقرأ_واحد_تومل": "scriv.config.Config.read_one_toml",
    "سكريف_إعداد_إعداد_جلب_ضبط_خيار": "scriv.config.Config.get_set_option",
    "سكريف_إعداد_إعداد_ريسولف_قيمة": "scriv.config.Config.resolve_value",
    "سكريف_إعداد_سوبسيت_فاليداتور": "scriv.config.subset_validator",
    "سكريف_إعداد_فاليداتور_يكسيبتيونس": "scriv.config.validator_exceptions",
    "سكريف_إعداد_كونفيرت_قائمة": "scriv.config.convert_list",
    "سكريف_تشانجيلوج_تشانجيلوج": "scriv.changelog.Changelog",
    "سكريف_تشانجيلوج_تشانجيلوج_أضف_ينتري": "scriv.changelog.Changelog.add_entry",
    "سكريف_تشانجيلوج_تشانجيلوج_اقرأ": "scriv.changelog.Changelog.read",
    "سكريف_تشانجيلوج_تشانجيلوج_اكتب": "scriv.changelog.Changelog.write",
    "سكريف_تشانجيلوج_تشانجيلوج_فورمات_تولس": "scriv.changelog.Changelog.format_tools",
    "سكريف_تشانجيلوج_تشانجيلوج_ينتري_نص": "scriv.changelog.Changelog.entry_text",
    "سكريف_تشانجيلوج_تشانجيلوج_ينتري_هيدير": "scriv.changelog.Changelog.entry_header",
    "سكريف_تشانجيلوج_تشانجيلوج_ينتريس": "scriv.changelog.Changelog.entries",
    "سكريف_تشانجيلوج_فراجمينت": "scriv.changelog.Fragment",
    "سكريف_تشانجيلوج_فراجمينت_اقرأ": "scriv.changelog.Fragment.read",
    "سكريف_تشانجيلوج_فراجمينت_اكتب": "scriv.changelog.Fragment.write",
    "سكريف_جيتينفو_جلب_جيثوب_ريبوس": "scriv.gitinfo.get_github_repos",
    "سكريف_جيتينفو_جيت_أضف": "scriv.gitinfo.git_add",
    "سكريف_جيتينفو_جيت_إعداد": "scriv.gitinfo.git_config",
    "سكريف_جيتينفو_جيت_إعداد_منطقي": "scriv.gitinfo.git_config_bool",
    "سكريف_جيتينفو_جيت_رم": "scriv.gitinfo.git_rm",
    "سكريف_جيتينفو_جيت_يديت": "scriv.gitinfo.git_edit",
    "سكريف_جيتينفو_كورينت_برانتش_اسم": "scriv.gitinfo.current_branch_name",
    "سكريف_جيتينفو_وسير_نيك": "scriv.gitinfo.user_nick",
    "سكريف_جيثوب_إنشاء_ريليس": "scriv.github.create_release",
    "سكريف_جيثوب_اوث_هيديرس": "scriv.github.auth_headers",
    "سكريف_جيثوب_تشيك_وك": "scriv.github.check_ok",
    "سكريف_جيثوب_جلب_ريليسيس": "scriv.github.get_releases",
    "سكريف_جيثوب_جيثوب_باجيناتيد": "scriv.github.github_paginated",
    "سكريف_جيثوب_حدّث_ريليس": "scriv.github.update_release",
    "سكريف_سكريف_سكريف": "scriv.scriv.Scriv",
    "سكريف_سكريف_سكريف_تشانجيلوج": "scriv.scriv.Scriv.changelog",
    "سكريف_سكريف_سكريف_جديد_فراجمينت": "scriv.scriv.Scriv.new_fragment",
    "سكريف_سكريف_سكريف_سيكتيونس_فروم_فراجمينت": "scriv.scriv.Scriv.sections_from_fragment",
    "سكريف_سكريف_سكريف_فراجمينتس_إلى_كومبين": "scriv.scriv.Scriv.fragments_to_combine",
    "سكريف_سكريف_سكريف_كومبين_فراجمينتس": "scriv.scriv.Scriv.combine_fragments",
    "سكريف_شيل_شغّل_سيمبل_كوماند": "scriv.shell.run_simple_command",
    "سكريف_شيل_شغّل_شيل_كوماند": "scriv.shell.run_shell_command",
    "سكريف_شيل_شغّل_كوماند": "scriv.shell.run_command",
    "سكريف_غريل_ريسولف_ريبو": "scriv.ghrel.resolve_repo",
    "سكريف_فورمات_جلب_فورمات_تولس": "scriv.format.get_format_tools",
    "سكريف_فورمات_رست_رست_تولس": "scriv.format_rst.RstTools",
    "سكريف_فورمات_رست_رست_تولس_بارس_نص": "scriv.format_rst.RstTools.parse_text",
    "سكريف_فورمات_رست_رست_تولس_فورمات_سيكتيونس": "scriv.format_rst.RstTools.format_sections",
    "سكريف_فورمات_رست_رست_تولس_فورمات_هيدير": "scriv.format_rst.RstTools.format_header",
    "سكريف_فورمات_رست_رست_تولس_كونفيرت_إلى_ماركدون": "scriv.format_rst.RstTools.convert_to_markdown",
    "سكريف_فورمات_فورمات_تولس": "scriv.format.FormatTools",
    "سكريف_فورمات_فورمات_تولس_بارس_نص": "scriv.format.FormatTools.parse_text",
    "سكريف_فورمات_فورمات_تولس_فورمات_سيكتيونس": "scriv.format.FormatTools.format_sections",
    "سكريف_فورمات_فورمات_تولس_فورمات_هيدير": "scriv.format.FormatTools.format_header",
    "سكريف_فورمات_فورمات_تولس_كونفيرت_إلى_ماركدون": "scriv.format.FormatTools.convert_to_markdown",
    "سكريف_فورمات_مد_مد_تولس": "scriv.format_md.MdTools",
    "سكريف_فورمات_مد_مد_تولس_بارس_نص": "scriv.format_md.MdTools.parse_text",
    "سكريف_فورمات_مد_مد_تولس_فورمات_سيكتيونس": "scriv.format_md.MdTools.format_sections",
    "سكريف_فورمات_مد_مد_تولس_فورمات_هيدير": "scriv.format_md.MdTools.format_header",
    "سكريف_فورمات_مد_مد_تولس_كونفيرت_إلى_ماركدون": "scriv.format_md.MdTools.convert_to_markdown",
    "سكريف_ليتيرالس_بيثون_ليتيرال_فيندير": "scriv.literals.PythonLiteralFinder",
    "سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_تشيك_قيمة": "scriv.literals.PythonLiteralFinder.check_value",
    "سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_جد": "scriv.literals.PythonLiteralFinder.find",
    "سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_فيسيت_اسيجن": "scriv.literals.PythonLiteralFinder.visit_Assign",
    "سكريف_ليتيرالس_بيثون_ليتيرال_فيندير_فيسيت_ان_اسيجن": "scriv.literals.PythonLiteralFinder.visit_AnnAssign",
    "سكريف_ليتيرالس_جد_ليتيرال": "scriv.literals.find_literal",
    "سكريف_ليتيرالس_جد_نيستيد_قيمة": "scriv.literals.find_nested_value",
    "سكريف_لينكتشيك_تشيك_ماركدون_لينكس": "scriv.linkcheck.check_markdown_links",
    "سكريف_لينكتشيك_تشيك_واحد_لينك": "scriv.linkcheck.check_one_link",
    "سكريف_لينكتشيك_جد_لينكس": "scriv.linkcheck.find_links",
    "سكريف_وتيل_سكريف_كوماند": "scriv.util.scriv_command",
    "سكريف_وتيل_فيرسيون": "scriv.util.Version",
    "سكريف_وتيل_فيرسيون_فروم_نص": "scriv.util.Version.from_text",
    "سكريف_وتيل_فيرسيون_هل_بريريليس": "scriv.util.Version.is_prerelease",
    "سكريف_وتيل_قسّم_أسطر": "scriv.util.partition_lines",
    "سكريف_وتيل_وردير_قاموس": "scriv.util.order_dict",
    "سكريف_يكسيبتيونس_سكريف_استثناء": "scriv.exceptions.ScrivException",
}

SCRIV_CONSTS = {
    "سكريف_إعداد_افتراضي_تشانجيلوج": "scriv.config.DEFAULT_CHANGELOG",
    "سكريف_إعداد_افتراضي_فورمات": "scriv.config.DEFAULT_FORMAT",
    "سكريف_جيثوب_ريليسيس_URL": "scriv.github.RELEASES_URL",
    "سكريف_جيثوب_مهلة": "scriv.github.TIMEOUT",
    "سكريف_فورمات_رست_رست_تولس_هيدير_CHARS": "scriv.format_rst.RstTools.HEADER_CHARS",
    "سكريف_وتيل_فيرسيون_REGEX": "scriv.util.VERSION_REGEX",
}

IMPORT_MODULES = ['scriv', 'scriv.changelog', 'scriv.config', 'scriv.exceptions', 'scriv.format', 'scriv.format_md', 'scriv.format_rst', 'scriv.ghrel', 'scriv.github', 'scriv.gitinfo', 'scriv.linkcheck', 'scriv.literals', 'scriv.scriv', 'scriv.shell', 'scriv.util']
IMPORT_CHECK = r"(?<![\w.])(?:scriv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRIV_HELP = [
    "# scriv - مكتبة scriv للغة APL",
]

_SCRIV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scriv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRIV_CONSTS:
        return SCRIV_CONSTS[word]
    if word in SCRIV_FUNCS:
        return SCRIV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRIV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRIV_TOKEN.sub(_scriv_replace, text)
