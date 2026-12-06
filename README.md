# مكتبة qrbill للغة APL

مكتبة qrbill للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qrbill`.

## التثبيت

```
عمار مكتبة تحميل qrbill
```

أو من داخل مشروعك:

```apl
استورد qrbill
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qrbill`، فلازم تكون متسطبة:

```
pip install qrbill
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 27، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `قربيل_بيل_QR_بيل` | `qrbill.bill.QRBill` | دالة |
| `قربيل_بيل_QR_بيل_اس_سفج` | `qrbill.bill.QRBill.as_svg` | دالة |
| `قربيل_بيل_QR_بيل_ترانسفورم_إلى_فول_باج` | `qrbill.bill.QRBill.transform_to_full_page` | دالة |
| `قربيل_بيل_QR_بيل_دراو_بلانك_ريكت` | `qrbill.bill.QRBill.draw_blank_rect` | دالة |
| `قربيل_بيل_QR_بيل_دراو_بيل` | `qrbill.bill.QRBill.draw_bill` | دالة |
| `قربيل_بيل_QR_بيل_دراو_سويس_كروس` | `qrbill.bill.QRBill.draw_swiss_cross` | دالة |
| `قربيل_بيل_QR_بيل_رأس_فونت_معلومات` | `qrbill.bill.QRBill.head_font_info` | دالة |
| `قربيل_بيل_QR_بيل_قر_بيانات` | `qrbill.bill.QRBill.qr_data` | دالة |
| `قربيل_بيل_QR_بيل_قر_يماج` | `qrbill.bill.QRBill.qr_image` | دالة |
| `قربيل_بيل_QR_بيل_لابيل` | `qrbill.bill.QRBill.label` | دالة |
| `قربيل_بيل_أضف_م` | `qrbill.bill.add_mm` | دالة |
| `قربيل_بيل_ادريس` | `qrbill.bill.Address` | دالة |
| `قربيل_بيل_ادريس_إنشاء` | `qrbill.bill.Address.create` | دالة |
| `قربيل_بيل_ادريس_بارس_كاونتري` | `qrbill.bill.Address.parse_country` | دالة |
| `قربيل_بيل_ريبلاك_لينيبريكس` | `qrbill.bill.replace_linebreaks` | دالة |
| `قربيل_بيل_ستروكتوريد_ادريس` | `qrbill.bill.StructuredAddress` | دالة |
| `قربيل_بيل_ستروكتوريد_ادريس_اس_باراجراف` | `qrbill.bill.StructuredAddress.as_paragraph` | دالة |
| `قربيل_بيل_ستروكتوريد_ادريس_بيانات_قائمة` | `qrbill.bill.StructuredAddress.data_list` | دالة |
| `قربيل_بيل_فورمات_اماونت` | `qrbill.bill.format_amount` | دالة |
| `قربيل_بيل_فورمات_ريف_رقم` | `qrbill.bill.format_ref_number` | دالة |
| `قربيل_بيل_كومبينيد_ادريس` | `qrbill.bill.CombinedAddress` | دالة |
| `قربيل_بيل_كومبينيد_ادريس_اس_باراجراف` | `qrbill.bill.CombinedAddress.as_paragraph` | دالة |
| `قربيل_بيل_كومبينيد_ادريس_بيانات_قائمة` | `qrbill.bill.CombinedAddress.data_list` | دالة |
| `قربيل_بيل_م` | `qrbill.bill.mm` | دالة |
| `قربيل_بيل_وراب_ينفوس` | `qrbill.bill.wrap_infos` | دالة |
| `قربيل_كلي_شغّل` | `qrbill.cli.run` | دالة |
| `قربيل_كلي_كلين_نل` | `qrbill.cli.clean_nl` | دالة |
| `قربيل_بيل_BILL_هيغت` | `qrbill.bill.BILL_HEIGHT` | ثابت |
| `قربيل_بيل_MAX_CHARS_بيمينت_LINE` | `qrbill.bill.MAX_CHARS_PAYMENT_LINE` | ثابت |
| `قربيل_بيل_MAX_CHARS_ريسيبت_LINE` | `qrbill.bill.MAX_CHARS_RECEIPT_LINE` | ثابت |
| `قربيل_بيل_MM_TO_UU` | `qrbill.bill.MM_TO_UU` | ثابت |
| `قربيل_بيل_اماونت_REGEX` | `qrbill.bill.AMOUNT_REGEX` | ثابت |
| `قربيل_بيل_بيمينت_WIDTH` | `qrbill.bill.PAYMENT_WIDTH` | ثابت |
| `قربيل_بيل_ريسيبت_WIDTH` | `qrbill.bill.RECEIPT_WIDTH` | ثابت |
| `قربيل_بيل_سيسورس_SVG_PATH` | `qrbill.bill.SCISSORS_SVG_PATH` | ثابت |
