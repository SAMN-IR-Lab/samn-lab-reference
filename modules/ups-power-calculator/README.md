# UPS Power | محاسبه‌گر توان UPS

**SAMN Engineering Laboratory · M7 · reference 0.1.0 · 2026-12-20**

[UPS Power — full online tool / اجرای ابزار کامل](https://samn.ir/lab/ups-power-cooling-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=ups_power_calculator_readme)

## Model / مدل

Load W, load power factor, and max loading fraction independently determine required W and VA; round up. This sample intentionally excludes battery and electrical design.

مصرف حقیقی W، ضریب توان و سقف بارگذاری برای حداقل W و VA؛ گردکردن رو به بالا. باتری و طراحی برق خارج از دامنه.

## Worked example / مثال حل‌شده

1000W, PF .9, loading .8 → 1250W and 1389VA; 1500VA/900W fails. / ظرفیت ۹۰۰ وات کافی نیست.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python ups_power_calculator.py
python -m unittest -v test_ups_power_calculator
```

## Limitations / محدودیت‌ها

Use measured and peak load, not PSU nameplate sum. Runtime requires exact UPS battery curves; never choose wiring or batteries from this example. / زمان پشتیبانی و نصب فقط با اطلاعات سازنده.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.eaton.com/us/en-us/products/backup-power-ups-surge-it-power-distribution/backup-power-ups/ups-sizing-guide.html (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
