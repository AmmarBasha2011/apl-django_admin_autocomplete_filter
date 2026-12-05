"""مولّد تلقائياً — مكتبة django_admin_autocomplete_filter لـ APL.

مكتبة admin_auto_filters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية admin_auto_filters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ADMIN_AUTOCOMPLETE_FILTER_FUNCS = {
    "ادمين_اوتو_فيلتيرس_ابس_ادمين_اوتو_فيلتيرس_إعداد": "admin_auto_filters.apps.AdminAutoFiltersConfig",
    "ادمين_اوتو_فيلتيرس_عروض_اوتوكومبليت_جسون_عرض": "admin_auto_filters.views.AutocompleteJsonView",
    "ادمين_اوتو_فيلتيرس_عروض_اوتوكومبليت_جسون_عرض_جلب": "admin_auto_filters.views.AutocompleteJsonView.get",
    "ادمين_اوتو_فيلتيرس_عروض_اوتوكومبليت_جسون_عرض_ديسبلي_نص": "admin_auto_filters.views.AutocompleteJsonView.display_text",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_سيليكت": "admin_auto_filters.filters.AutocompleteSelect",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_سيليكت_جلب_ورل": "admin_auto_filters.filters.AutocompleteSelect.get_url",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي": "admin_auto_filters.filters.AutocompleteFilter",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_جلب_اوتوكومبليت_ورل": "admin_auto_filters.filters.AutocompleteFilter.get_autocomplete_url",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_جلب_فورم_فيلد": "admin_auto_filters.filters.AutocompleteFilter.get_form_field",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_جلب_كويريسيت_فور_فيلد": "admin_auto_filters.filters.AutocompleteFilter.get_queryset_for_field",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_فاكتوري": "admin_auto_filters.filters.AutocompleteFilterFactory",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_كويريسيت": "admin_auto_filters.filters.AutocompleteFilter.queryset",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_لوكوبس": "admin_auto_filters.filters.AutocompleteFilter.lookups",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_اوتوكومبليت_صفّي_يملك_اوتبوت": "admin_auto_filters.filters.AutocompleteFilter.has_output",
    "ادمين_اوتو_فيلتيرس_فيلتيرس_جينيرات_تشويك_فيلد": "admin_auto_filters.filters.generate_choice_field",
}

DJANGO_ADMIN_AUTOCOMPLETE_FILTER_CONSTS = {
    "ادمين_اوتو_فيلتيرس_فيلتيرس_لوكوب_SEP": "admin_auto_filters.filters.LOOKUP_SEP",
}

IMPORT_MODULES = ['admin_auto_filters', 'admin_auto_filters.apps', 'admin_auto_filters.filters', 'admin_auto_filters.views']
IMPORT_CHECK = r"(?<![\w.])(?:admin_auto_filters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ADMIN_AUTOCOMPLETE_FILTER_HELP = [
    "# django_admin_autocomplete_filter - مكتبة admin_auto_filters للغة APL",
]

_DJANGO_ADMIN_AUTOCOMPLETE_FILTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_admin_autocomplete_filter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ADMIN_AUTOCOMPLETE_FILTER_CONSTS:
        return DJANGO_ADMIN_AUTOCOMPLETE_FILTER_CONSTS[word]
    if word in DJANGO_ADMIN_AUTOCOMPLETE_FILTER_FUNCS:
        return DJANGO_ADMIN_AUTOCOMPLETE_FILTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ADMIN_AUTOCOMPLETE_FILTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ADMIN_AUTOCOMPLETE_FILTER_TOKEN.sub(_django_admin_autocomplete_filter_replace, text)
