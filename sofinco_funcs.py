"""مولّد تلقائياً — مكتبة sofinco لـ APL.

مكتبة sofinco للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sofinco، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOFINCO_FUNCS = {
    "سوفينكو_كور_است_إلى_قاموس": "sofinco.core.ast_to_dict",
    "سوفينكو_كور_بروفيل_سوفينكو_ملف": "sofinco.core.profile_sofinco_file",
    "سوفينكو_كور_بينتشمارك_سوفينكو_ملف": "sofinco.core.benchmark_sofinco_file",
    "سوفينكو_كور_ترانسبيل_إلى_جس": "sofinco.core.transpile_to_js",
    "سوفينكو_كور_تشيك_سينتاكس": "sofinco.core.check_syntax",
    "سوفينكو_كور_دوكس_كيورد": "sofinco.core.docs_keyword",
    "سوفينكو_كور_ديكومبيل_سوفينكو_ملف": "sofinco.core.decompile_sofinco_file",
    "سوفينكو_كور_ريبل_نمط": "sofinco.core.repl_mode",
    "سوفينكو_كور_شغّل_سوفينكو_ملف": "sofinco.core.run_sofinco_file",
    "سوفينكو_كور_شو_است": "sofinco.core.show_ast",
    "سوفينكو_كور_شو_فيرسيون": "sofinco.core.show_version",
    "سوفينكو_كور_فورمات_سوفينكو_كود": "sofinco.core.format_sofinco_code",
    "سوفينكو_كور_فورمات_سوفينكو_ملف": "sofinco.core.format_sofinco_file",
    "سوفينكو_كور_قائمة_باكاجيس": "sofinco.core.list_packages",
    "سوفينكو_كور_كونفيرت_إلى_سوفينكو_كلي": "sofinco.core.convert_to_sofinco_cli",
    "سوفينكو_كور_كونفيرت_بي_ملف_إلى_سوفينكو": "sofinco.core.convert_py_file_to_sofinco",
    "سوفينكو_كور_كونفيرت_بيثون_إلى_سوفينكو": "sofinco.core.convert_python_to_sofinco",
    "سوفينكو_كور_كونفيرت_ديريكتوري_إلى_سوفينكو": "sofinco.core.convert_directory_to_sofinco",
    "سوفينكو_كور_كونفيرت_سوفينكو_إلى_بيثون": "sofinco.core.convert_sofinco_to_python",
    "سوفينكو_كور_لينت_سوفينكو_ملف": "sofinco.core.lint_sofinco_file",
    "سوفينكو_كور_مين": "sofinco.core.main",
    "سوفينكو_كور_ينستال_باكاج": "sofinco.core.install_package",
}

SOFINCO_CONSTS = {
}

IMPORT_MODULES = ['sofinco', 'sofinco.core']
IMPORT_CHECK = r"(?<![\w.])(?:sofinco)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOFINCO_HELP = [
    "# sofinco - مكتبة sofinco للغة APL",
]

_SOFINCO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sofinco_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOFINCO_CONSTS:
        return SOFINCO_CONSTS[word]
    if word in SOFINCO_FUNCS:
        return SOFINCO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOFINCO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOFINCO_TOKEN.sub(_sofinco_replace, text)
