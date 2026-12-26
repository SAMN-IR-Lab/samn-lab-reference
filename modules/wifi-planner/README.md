# Wi-Fi indoor link estimate | تخمین پوشش لینک وای‌فای داخل ساختمان

**SAMN Engineering Laboratory · M18 (provisional) · reference 0.1.0 · 2026-12-26**

[Full online Wi-Fi Planner / ابزار کامل آنلاین](https://samn.ir/lab/wifi-planner/)

## Model / مدل

For a single link, use frequency GHz (model domain 2.4–7.125), distance m ≥ 1, EIRP dBm, receiver gain dBi, positive path exponent n, summed wall and floor loss dB (nonnegative), and user-defined RSSI threshold dBm (example default −67).
FSPL at 1 m = 20 log10(4πf/c), frequency in Hz, c = 299792458 m/s. PL = FSPL(1 m) + 10n log10(d/1 m) + wall loss + floor loss. RSSI = EIRP + receiver gain − PL. Margin = RSSI − threshold. The threshold is inclusive. Reject sub-meter distances; no hidden clamping. Not a regulatory channel list.

برای یک لینک: فرکانس GHz (دامنه نمونه ۲٫۴ تا ۷٫۱۲۵)، فاصله حداقل یک متر، EIRP برحسب dBm، بهره گیرنده dBi، ضریب محیط مثبت، مجموع افت دیوار و طبقه dB غیرمنفی و آستانه RSSI قابل تغییر (پیش‌فرض نمونه ۶۷− dBm). افت مسیر = افت فضای آزاد در یک متر + ۱۰n log10(d/1m) + افت دیوار و طبقه. RSSI = EIRP + بهره گیرنده − افت مسیر؛ حاشیه نسبت به آستانه محاسبه می‌شود. فاصله کمتر از یک متر پذیرفته نمی‌شود. این دامنه مجوز فرکانسی نیست.

## Worked example / مثال حل‌شده

5 GHz, 10 m, EIRP 20 dBm, gain 0 dBi, n=2 and no obstacles: approximately 66.43 dB loss and −46.43 dBm RSSI. Add 8 dB wall and 15 dB floor loss: −69.43 dBm, below −67 dBm. Example losses and threshold are illustrative, not material defaults.

۵ GHz، فاصله ۱۰ متر، EIRP ۲۰ dBm، بهره صفر، n=2، بدون مانع: افت حدود ۶۶٫۴۳ dB و RSSI حدود ۴۶٫۴۳− dBm. با ۸ dB افت دیوار و ۱۵ dB افت طبقه: RSSI حدود ۶۹٫۴۳− و پایین‌تر از آستانه ۶۷−. اعداد فرضی هستند نه مقادیر قطعی مصالح.

## Run / اجرا

Python 3.10+ standard library / بدون وابستگی خارجی:

```sh
python wifi_planner.py
python -m unittest -v
```

## Limitations / محدودیت‌ها

Simplified log-distance model, not full ITU-R P.1238, ray tracing, heatmap coverage percentage, capacity, roaming, client uplink, interference, channel plan, regulatory advice or floor-plan import. Actual walls, devices, antennas and environment require calibration and on-site surveys. EIRP is already inclusive of transmit antenna gain; do not add it again. No private floor plans or site source included.

مدل ساده است، نه پیاده‌سازی کامل ITU-R، نقشه حرارتی، درصد پوشش، ظرفیت، رومینگ، لینک برگشت، تداخل، کانال‌بندی، مقررات یا ورود نقشه ساختمان. کالیبراسیون و برداشت میدانی ضروری است. بهره آنتن فرستنده در EIRP لحاظ شده و دوباره اضافه نشود. سورس عملیاتی و نقشه خصوصی منتشر نشده است.

## References / منابع

- [ITU-R P.1238-13 (09/2025)](https://www.itu.int/rec/R-REC-P.1238/en) — indoor propagation context, inspected 2026-12-26; not implemented in full.
- [SAMN Wi-Fi Planner](https://samn.ir/lab/wifi-planner/) — simplified model and worked example inspected 2026-12-26.
- [SAMN Lab](https://samn.ir/lab/).

