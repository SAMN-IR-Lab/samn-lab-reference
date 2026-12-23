# LTO tape cartridge and backup-window estimate | محاسبه تعداد نوار LTO و زمان بکاپ

**SAMN Engineering Laboratory · M16 (provisional) · reference 0.1.0 · 2026-12-23**

[Full online tool / ابزار کامل آنلاین](https://samn.ir/lab/lto-tape-drive-calculator/)

## Model / مدل

- Capacity: enter logical full-copy data and native cartridge capacity in decimal TB (1 TB = 10¹² bytes), assumed compression ratio r >= 1 (default 1), reserved fraction f (0 <= f < 1), and independent copy count. Effective logical capacity per tape = native × (1 − f) × r. Round up per copy separately; never share residual tape space between independent copies. Total physical native capacity = total tapes × native TB.
- Time: for one copy, specify logical source throughput and per-drive **native physical** throughput in decimal MB/s, parallel drive count, compression ratio, efficiency (0 < e <= 1), and explicit overhead seconds. Effective logical rate = min(source, native drive rate × drives × r) × e. Time = logical TB × 1,000,000 / effective rate + overhead. Assumes ideal load balancing; do not apply efficiency twice to already effective measurements.
- Exact rational numbers are returned; convert to float only for display. No external dependencies.

- ظرفیت: حجم منطقی هر نسخه و ظرفیت Native نوار برحسب TB ده‌دهی، نسبت فشرده‌سازی فرضی (پیش‌فرض ۱)، درصد رزرو به صورت کسر و تعداد نسخه مستقل. ظرفیت مفید منطقی هر نوار = Native × (۱ − رزرو) × نسبت فشرده‌سازی. گرد کردن تعداد برای هر نسخه جداگانه؛ ظرفیت فیزیکی کل = تعداد کل × Native.
- زمان: برای یک نسخه، سرعت منطقی منبع و سرعت Native فیزیکی هر درایو برحسب MB/s ده‌دهی، تعداد درایو موازی، نسبت فشرده‌سازی، بهره‌وری (بین صفر و یک، غیرصفر) و سربار ثابت ثانیه. سرعت مؤثر، کمینه سرعت منبع و ظرفیت منطقی مجموع درایوها ضربدر بهره‌وری است؛ زمان = حجم منطقی تقسیم بر سرعت مؤثر + سربار. توزیع بار ایده‌آل فرض می‌شود؛ سربار را دوبار اعمال نکنید.
- مقادیر دقیق کسری برمی‌گردند؛ تبدیل به اعشاری صرفاً برای نمایش است.

## Worked example / مثال حل‌شده

100 TB, 18 TB native LTO-9 input, 1:1, 10% reserve, 2 independent copies → 16.2 TB usable per tape, 7 per copy, 14 total, 252 TB native physical capacity. For 1 TB, 500 MB/s source, 400 MB/s drive, 80% efficiency and zero extra overhead: 3,125 seconds (52m 5s).
 
۱۰۰ TB، نوار ۱۸ TB، فشرده‌سازی ۱:۱، رزرو ۱۰٪ و دو نسخه مستقل → ظرفیت مفید ۱۶٫۲ TB، هفت نوار برای هر نسخه و ۱۴ نوار در مجموع (۲۵۲ TB فیزیکی). مثال زمان مستقل: ۱ TB، سرعت منبع ۵۰۰ و درایو ۴۰۰ MB/s، بهره‌وری ۸۰٪، بدون سربار اضافه → ۳۱۲۵ ثانیه.

## Run / اجرا

Python 3.10+ standard library / بدون وابستگی خارجی:

```sh
python lto_tape_drive_calculator.py
python -m unittest -v
```

## Limitations / محدودیت‌ها

Not a compatibility matrix, SKU catalog, library slot planner, backup-chain/rotation model, restore SLA, or drive/media purchase recommendation. No automatic cartridge loading, shoe-shining, initialization, retries, or media swaps; include estimates as explicit overhead if known. Native is the conservative baseline; use 1:1 if compression is unknown or data is already compressed/encrypted. Validate actual model specifications, tape handling and restoration separately. Independent reference, not production WordPress code or full feature parity.

فاقد ماتریس سازگاری و کاتالوگ پارت‌نامبر، برنامه Slot کتابخانه، زنجیره/چرخش بکاپ، تضمین RTO یا پیشنهاد خرید است. آماده‌سازی رسانه، تعویض نوار، وقفه‌ها و تکرار عملیات فقط در صورت ورود سربار مشخص لحاظ می‌شوند. برای داده نامعلوم، فشرده یا رمزنگاری‌شده نسبت ۱:۱ را مبنا قرار دهید. مشخصات مدل، مدیریت نوار و بازیابی واقعی را مستقل بررسی کنید. نمونه مرجع مستقل است نه سورس کامل وردپرس.

## References / منابع

- [SAMN LTO Lab](https://samn.ir/lab/lto-tape-drive-calculator/) — worked example and scope inspected 2026-12-23.
- [LTO Program, LTO-9 technology](https://www.lto.org/lto-9-2/) — native capacity and nominal throughput reference, accessed 2026-12-23. Values are example inputs, not hardcoded vendor defaults.
