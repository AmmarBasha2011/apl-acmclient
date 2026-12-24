"""مولّد تلقائياً — مكتبة acmclient لـ APL.

مكتبة acmclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acmclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACMCLIENT_FUNCS = {
    "اي_سي_ام_كلاينت_اب_ACM_كلينت": "acmclient.app.ACMClient",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_ريكويست_ورل": "acmclient.app.ACMClient.get_request_url",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_سباس_سيجناتور": "acmclient.app.ACMClient.get_spas_signature",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_سوبسكريب_بوست_بيانات": "acmclient.app.ACMClient.get_subscribe_post_data",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_جيتكونفيج": "acmclient.app.ACMClient.getconfig",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_سوبسكريب": "acmclient.app.ACMClient.subscribe",
    "اي_سي_ام_كلاينت_اب_ACM_كلينت_ونسوبسكريب": "acmclient.app.ACMClient.unsubscribe",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير": "acmclient.app.ServerListManager",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_كورينت_سيرفير_يب": "acmclient.app.ServerListManager.get_current_server_ip",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_كورينت_ونيت": "acmclient.app.ServerListManager.get_current_unit",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_ونيت_ادريس": "acmclient.app.ServerListManager.get_unit_address",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_ريكويست_سيرفير_قائمة_ورل": "acmclient.app.ServerListManager.request_server_list_url",
    "اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_فيتش_سيرفير_قائمة": "acmclient.app.ServerListManager.fetch_server_list",
    "اي_سي_ام_كلاينت_وتيلس_تشيك_بارام_يسفاليد": "acmclient.utils.check_param_isvalid",
    "اي_سي_ام_كلاينت_وتيلس_تشيك_بيانات_يد": "acmclient.utils.check_data_id",
    "اي_سي_ام_كلاينت_وتيلس_تشيك_جمّع": "acmclient.utils.check_group",
    "اي_سي_ام_كلاينت_وتيلس_جلب_مد_5_نص": "acmclient.utils.get_md5_string",
    "اي_سي_ام_كلاينت_وتيلس_هماكشا_1_ينكريبت": "acmclient.utils.hmacsha1_encrypt",
}

ACMCLIENT_CONSTS = {
    "اي_سي_ام_كلاينت_اب_GET_إعداد_سوفيكس": "acmclient.app.GET_CONFIG_SUFFIX",
    "اي_سي_ام_كلاينت_اب_سوبسكريب_سوبفيكس": "acmclient.app.SUBSCRIBE_SUBFFIX",
    "اي_سي_ام_كلاينت_كونست_LINE_سيباراتور": "acmclient.const.LINE_SEPARATOR",
    "اي_سي_ام_كلاينت_كونست_WORD_سيباراتور": "acmclient.const.WORD_SEPARATOR",
    "اي_سي_ام_كلاينت_كونست_افتراضي_GROUP": "acmclient.const.DEFAULT_GROUP",
    "اي_سي_ام_كلاينت_كونست_داتيد_سيرفير_LIST": "acmclient.const.DATAID_SERVER_LIST",
    "اي_سي_ام_كلاينت_كونست_كورينت_UNIT": "acmclient.const.CURRENT_UNIT",
    "اي_سي_ام_كلاينت_وتيلس_REG_VALID_CHAR": "acmclient.utils.REG_VALID_CHAR",
}

IMPORT_MODULES = ['acmclient', 'acmclient.app', 'acmclient.const', 'acmclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:acmclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACMCLIENT_HELP = [
    "# acmclient - مكتبة acmclient للغة APL",
]

_ACMCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acmclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACMCLIENT_CONSTS:
        return ACMCLIENT_CONSTS[word]
    if word in ACMCLIENT_FUNCS:
        return ACMCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACMCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACMCLIENT_TOKEN.sub(_acmclient_replace, text)
