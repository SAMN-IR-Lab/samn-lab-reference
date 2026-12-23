# Cisco authenticity evidence — identifier comparison | اصالت‌سنجی سیسکو — تطبیق شناسه

**SAMN Engineering Laboratory · M15 (provisional) · reference 0.1.0 · 2026-12-23**

[Full online tool / ابزار کامل آنلاین](https://samn.ir/lab/cisco-authenticity/)

## Model / مدل

Compare PID, VID and SN strings from the physical label with the same fields manually extracted from the corresponding component's CLI inventory. Blank or absent fields are missing; surrounding whitespace and case are normalized. One pair of records only; categorical inputs have no physical units.

تطبیق PID، VID و SN برچسب فیزیکی با مقادیر استخراج‌شده دستی از خروجی CLI همان قطعه. فیلد خالی یا غایب ناقص است؛ فاصله ابتدا و انتها و بزرگی حروف نرمال می‌شوند. ورودی‌ها بدون واحد فیزیکی و محدود به یک جفت رکورد هستند.

- `identifier_match`: all three identifiers match / هر سه شناسه منطبق‌اند.
- `discrepancy`: at least one known mismatch / حداقل یک مغایرت مشخص.
- `incomplete`: no known mismatch but a field is missing / اطلاعات ناقص بدون مغایرت مشخص.

All results retain `authenticity: not_determined`. / هیچ نتیجه‌ای تأیید یا رد قطعی اصالت نیست.

## Run / اجرا

Python 3.10+ standard library / بدون وابستگی خارجی:

```sh
python cisco_authenticity.py
python -m unittest -v
```

Synthetic example: DEMO-SW, V01, DEMO0001 on both records → identifier_match; changing inventory VID to V02 → discrepancy. / نمونه ساختگی: همین سه شناسه در هر دو رکورد → انطباق؛ تغییر VID به V02 → مغایرت.

## Limits / محدودیت‌ها

No CLI parsing, automatic serial matching, vendor API, provenance, physical health, support, entitlement, or new/refurbished assessment. Manually associate the correct chassis/member/module before comparison. Identifiers can be copied or altered; a mismatch requires investigation, not an automatic counterfeit verdict. Do not submit customer CLI outputs or real serials to the public repository.

فاقد تجزیه خودکار CLI، استعلام رسمی، تطبیق خودکار سریال، بررسی منشأ، سلامت، پوشش خدمات، لایسنس و نو یا بازسازی‌شده بودن است. ابتدا تجهیز درست را تطبیق دهید؛ مغایرت نیازمند پیگیری است و انطباق اصالت را ثابت نمی‌کند. داده واقعی مشتری را منتشر نکنید.

Independent reference implementation, not the production WordPress code or full functional parity. / نمونه مرجع مستقل، نه سورس عملیاتی وردپرس یا معادل تمام قابلیت‌ها.

[Public SAMN tool and scope](https://samn.ir/lab/cisco-authenticity/) · [SAMN Lab](https://samn.ir/lab/)
