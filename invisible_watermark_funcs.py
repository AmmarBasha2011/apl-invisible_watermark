"""مولّد تلقائياً — مكتبة invisible_watermark لـ APL.

مكتبة imwatermark للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imwatermark، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INVISIBLE_WATERMARK_FUNCS = {
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت": "imwatermark.maxDct.EmbedMaxDct",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديفوس_دكت_سفد": "imwatermark.maxDct.EmbedMaxDct.diffuse_dct_svd",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديفوس_دكت_ماتريكس": "imwatermark.maxDct.EmbedMaxDct.diffuse_dct_matrix",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديكود": "imwatermark.maxDct.EmbedMaxDct.decode",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديكود_فرام": "imwatermark.maxDct.EmbedMaxDct.decode_frame",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينفير_دكت_سفد": "imwatermark.maxDct.EmbedMaxDct.infer_dct_svd",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينفير_دكت_ماتريكس": "imwatermark.maxDct.EmbedMaxDct.infer_dct_matrix",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينكود": "imwatermark.maxDct.EmbedMaxDct.encode",
    "يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينكود_فرام": "imwatermark.maxDct.EmbedMaxDct.encode_frame",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد": "imwatermark.dwtDctSvd.EmbedDwtDctSvd",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديفوس_دكت_سفد": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.diffuse_dct_svd",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديكود": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.decode",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديكود_فرام": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.decode_frame",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينفير_دكت_سفد": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.infer_dct_svd",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينكود": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.encode",
    "يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينكود_فرام": "imwatermark.dwtDctSvd.EmbedDwtDctSvd.encode_frame",
    "يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك": "imwatermark.rivaGan.RivaWatermark",
    "يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_حمّل_موديل": "imwatermark.rivaGan.RivaWatermark.loadModel",
    "يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_ديكود": "imwatermark.rivaGan.RivaWatermark.decode",
    "يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_ينكود": "imwatermark.rivaGan.RivaWatermark.encode",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير": "imwatermark.watermark.WatermarkDecoder",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_حمّل_موديل": "imwatermark.watermark.WatermarkDecoder.loadModel",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ديكود": "imwatermark.watermark.WatermarkDecoder.decode",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت": "imwatermark.watermark.WatermarkDecoder.reconstruct",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_ب_16": "imwatermark.watermark.WatermarkDecoder.reconstruct_b16",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_بايتات": "imwatermark.watermark.WatermarkDecoder.reconstruct_bytes",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_بيتس": "imwatermark.watermark.WatermarkDecoder.reconstruct_bits",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_ويد": "imwatermark.watermark.WatermarkDecoder.reconstruct_uuid",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_يبف_4": "imwatermark.watermark.WatermarkDecoder.reconstruct_ipv4",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير": "imwatermark.watermark.WatermarkEncoder",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_جلب_طول": "imwatermark.watermark.WatermarkEncoder.get_length",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_حمّل_موديل": "imwatermark.watermark.WatermarkEncoder.loadModel",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_ب_16": "imwatermark.watermark.WatermarkEncoder.set_by_b16",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_بايتات": "imwatermark.watermark.WatermarkEncoder.set_by_bytes",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_بيتس": "imwatermark.watermark.WatermarkEncoder.set_by_bits",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_ويد": "imwatermark.watermark.WatermarkEncoder.set_by_uuid",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_يبف_4": "imwatermark.watermark.WatermarkEncoder.set_by_ipv4",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_واتيرمارك": "imwatermark.watermark.WatermarkEncoder.set_watermark",
    "يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ينكود": "imwatermark.watermark.WatermarkEncoder.encode",
}

INVISIBLE_WATERMARK_CONSTS = {
}

IMPORT_MODULES = ['imwatermark', 'imwatermark.dwtDctSvd', 'imwatermark.maxDct', 'imwatermark.rivaGan', 'imwatermark.watermark']
IMPORT_CHECK = r"(?<![\w.])(?:imwatermark)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INVISIBLE_WATERMARK_HELP = [
    "# invisible_watermark - مكتبة imwatermark للغة APL",
]

_INVISIBLE_WATERMARK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _invisible_watermark_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INVISIBLE_WATERMARK_CONSTS:
        return INVISIBLE_WATERMARK_CONSTS[word]
    if word in INVISIBLE_WATERMARK_FUNCS:
        return INVISIBLE_WATERMARK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INVISIBLE_WATERMARK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INVISIBLE_WATERMARK_TOKEN.sub(_invisible_watermark_replace, text)
