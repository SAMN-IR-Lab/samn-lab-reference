# Transfer Time | محاسبه‌گر زمان انتقال اطلاعات

**SAMN Engineering Laboratory · M4 · reference 0.1.0 · 2026-12-20**

[Transfer Time — full online tool / اجرای ابزار کامل](https://samn.ir/lab/transfer-time-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=transfer_time_calculator_readme)

## Model / مدل

Effective rate is min(nominal bit/s × efficiency, optional source/destination bit/s limits). Time = bytes × 8 / effective bit/s; inverse volume and rate helpers.

نرخ مؤثر کمینه نرخ شبکه در بازده، سقف مبدأ و مقصد است. زمان = بایت × ۸ / بیت‌برثانیه؛ محاسبه معکوس نرخ و حجم.

## Worked example / مثال حل‌شده

1 TB at 1 Gbps × 0.8 → 10000 s (2h 46m 40s). / ۱۰ هزار ثانیه.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python transfer_time_calculator.py
python -m unittest -v test_transfer_time_calculator
```

## Limitations / محدودیت‌ها

Steady throughput only; use efficiency=1 for measured goodput. / برای Goodput اندازه‌گیری‌شده بازده را دوباره کسر نکنید.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.rfc-editor.org/rfc/rfc6349 (reopened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
