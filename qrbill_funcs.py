"""مولّد تلقائياً — مكتبة qrbill لـ APL.

مكتبة qrbill للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qrbill، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QRBILL_FUNCS = {
    "قربيل_بيل_QR_بيل": "qrbill.bill.QRBill",
    "قربيل_بيل_QR_بيل_اس_سفج": "qrbill.bill.QRBill.as_svg",
    "قربيل_بيل_QR_بيل_ترانسفورم_إلى_فول_باج": "qrbill.bill.QRBill.transform_to_full_page",
    "قربيل_بيل_QR_بيل_دراو_بلانك_ريكت": "qrbill.bill.QRBill.draw_blank_rect",
    "قربيل_بيل_QR_بيل_دراو_بيل": "qrbill.bill.QRBill.draw_bill",
    "قربيل_بيل_QR_بيل_دراو_سويس_كروس": "qrbill.bill.QRBill.draw_swiss_cross",
    "قربيل_بيل_QR_بيل_رأس_فونت_معلومات": "qrbill.bill.QRBill.head_font_info",
    "قربيل_بيل_QR_بيل_قر_بيانات": "qrbill.bill.QRBill.qr_data",
    "قربيل_بيل_QR_بيل_قر_يماج": "qrbill.bill.QRBill.qr_image",
    "قربيل_بيل_QR_بيل_لابيل": "qrbill.bill.QRBill.label",
    "قربيل_بيل_أضف_م": "qrbill.bill.add_mm",
    "قربيل_بيل_ادريس": "qrbill.bill.Address",
    "قربيل_بيل_ادريس_إنشاء": "qrbill.bill.Address.create",
    "قربيل_بيل_ادريس_بارس_كاونتري": "qrbill.bill.Address.parse_country",
    "قربيل_بيل_ريبلاك_لينيبريكس": "qrbill.bill.replace_linebreaks",
    "قربيل_بيل_ستروكتوريد_ادريس": "qrbill.bill.StructuredAddress",
    "قربيل_بيل_ستروكتوريد_ادريس_اس_باراجراف": "qrbill.bill.StructuredAddress.as_paragraph",
    "قربيل_بيل_ستروكتوريد_ادريس_بيانات_قائمة": "qrbill.bill.StructuredAddress.data_list",
    "قربيل_بيل_فورمات_اماونت": "qrbill.bill.format_amount",
    "قربيل_بيل_فورمات_ريف_رقم": "qrbill.bill.format_ref_number",
    "قربيل_بيل_كومبينيد_ادريس": "qrbill.bill.CombinedAddress",
    "قربيل_بيل_كومبينيد_ادريس_اس_باراجراف": "qrbill.bill.CombinedAddress.as_paragraph",
    "قربيل_بيل_كومبينيد_ادريس_بيانات_قائمة": "qrbill.bill.CombinedAddress.data_list",
    "قربيل_بيل_م": "qrbill.bill.mm",
    "قربيل_بيل_وراب_ينفوس": "qrbill.bill.wrap_infos",
    "قربيل_كلي_شغّل": "qrbill.cli.run",
    "قربيل_كلي_كلين_نل": "qrbill.cli.clean_nl",
}

QRBILL_CONSTS = {
    "قربيل_بيل_BILL_هيغت": "qrbill.bill.BILL_HEIGHT",
    "قربيل_بيل_MAX_CHARS_بيمينت_LINE": "qrbill.bill.MAX_CHARS_PAYMENT_LINE",
    "قربيل_بيل_MAX_CHARS_ريسيبت_LINE": "qrbill.bill.MAX_CHARS_RECEIPT_LINE",
    "قربيل_بيل_MM_TO_UU": "qrbill.bill.MM_TO_UU",
    "قربيل_بيل_اماونت_REGEX": "qrbill.bill.AMOUNT_REGEX",
    "قربيل_بيل_بيمينت_WIDTH": "qrbill.bill.PAYMENT_WIDTH",
    "قربيل_بيل_ريسيبت_WIDTH": "qrbill.bill.RECEIPT_WIDTH",
    "قربيل_بيل_سيسورس_SVG_PATH": "qrbill.bill.SCISSORS_SVG_PATH",
}

IMPORT_MODULES = ['qrbill', 'qrbill.bill', 'qrbill.cli']
IMPORT_CHECK = r"(?<![\w.])(?:qrbill)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QRBILL_HELP = [
    "# qrbill - مكتبة qrbill للغة APL",
]

_QRBILL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qrbill_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QRBILL_CONSTS:
        return QRBILL_CONSTS[word]
    if word in QRBILL_FUNCS:
        return QRBILL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QRBILL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QRBILL_TOKEN.sub(_qrbill_replace, text)
