Last updated: 2026-12-07

# مكتبة invisible_watermark للغة APL

مكتبة imwatermark للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imwatermark`.

## التثبيت

```
عمار مكتبة تحميل invisible_watermark
```

أو من داخل مشروعك:

```apl
استورد imwatermark
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `imwatermark`، فلازم تكون متسطبة:

```
pip install invisible-watermark
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت` | `imwatermark.maxDct.EmbedMaxDct` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديفوس_دكت_سفد` | `imwatermark.maxDct.EmbedMaxDct.diffuse_dct_svd` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديفوس_دكت_ماتريكس` | `imwatermark.maxDct.EmbedMaxDct.diffuse_dct_matrix` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديكود` | `imwatermark.maxDct.EmbedMaxDct.decode` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ديكود_فرام` | `imwatermark.maxDct.EmbedMaxDct.decode_frame` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينفير_دكت_سفد` | `imwatermark.maxDct.EmbedMaxDct.infer_dct_svd` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينفير_دكت_ماتريكس` | `imwatermark.maxDct.EmbedMaxDct.infer_dct_matrix` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينكود` | `imwatermark.maxDct.EmbedMaxDct.encode` | دالة |
| `يمواتيرمارك_أقصى_دكت_يمبيد_أقصى_دكت_ينكود_فرام` | `imwatermark.maxDct.EmbedMaxDct.encode_frame` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديفوس_دكت_سفد` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.diffuse_dct_svd` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديكود` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.decode` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ديكود_فرام` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.decode_frame` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينفير_دكت_سفد` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.infer_dct_svd` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينكود` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.encode` | دالة |
| `يمواتيرمارك_دوت_دكت_سفد_يمبيد_دوت_دكت_سفد_ينكود_فرام` | `imwatermark.dwtDctSvd.EmbedDwtDctSvd.encode_frame` | دالة |
| `يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك` | `imwatermark.rivaGan.RivaWatermark` | دالة |
| `يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_حمّل_موديل` | `imwatermark.rivaGan.RivaWatermark.loadModel` | دالة |
| `يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_ديكود` | `imwatermark.rivaGan.RivaWatermark.decode` | دالة |
| `يمواتيرمارك_ريفا_جان_ريفا_واتيرمارك_ينكود` | `imwatermark.rivaGan.RivaWatermark.encode` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير` | `imwatermark.watermark.WatermarkDecoder` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_حمّل_موديل` | `imwatermark.watermark.WatermarkDecoder.loadModel` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ديكود` | `imwatermark.watermark.WatermarkDecoder.decode` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت` | `imwatermark.watermark.WatermarkDecoder.reconstruct` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_ب_16` | `imwatermark.watermark.WatermarkDecoder.reconstruct_b16` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_بايتات` | `imwatermark.watermark.WatermarkDecoder.reconstruct_bytes` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_بيتس` | `imwatermark.watermark.WatermarkDecoder.reconstruct_bits` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_ويد` | `imwatermark.watermark.WatermarkDecoder.reconstruct_uuid` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ديكودير_ريكونستروكت_يبف_4` | `imwatermark.watermark.WatermarkDecoder.reconstruct_ipv4` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير` | `imwatermark.watermark.WatermarkEncoder` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_جلب_طول` | `imwatermark.watermark.WatermarkEncoder.get_length` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_حمّل_موديل` | `imwatermark.watermark.WatermarkEncoder.loadModel` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_ب_16` | `imwatermark.watermark.WatermarkEncoder.set_by_b16` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_بايتات` | `imwatermark.watermark.WatermarkEncoder.set_by_bytes` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_بيتس` | `imwatermark.watermark.WatermarkEncoder.set_by_bits` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_ويد` | `imwatermark.watermark.WatermarkEncoder.set_by_uuid` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_حسب_يبف_4` | `imwatermark.watermark.WatermarkEncoder.set_by_ipv4` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ضبط_واتيرمارك` | `imwatermark.watermark.WatermarkEncoder.set_watermark` | دالة |
| `يمواتيرمارك_واتيرمارك_واتيرمارك_ينكودير_ينكود` | `imwatermark.watermark.WatermarkEncoder.encode` | دالة |
