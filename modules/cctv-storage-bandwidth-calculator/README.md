# CCTV Storage and Bandwidth | محاسبه‌گر ظرفیت ذخیره‌سازی CCTV

**SAMN Engineering Laboratory · M5 · reference 0.1.0 · 2026-12-20**

[CCTV Storage and Bandwidth — full online tool / اجرای ابزار کامل](https://samn.ir/lab/cctv-storage-bandwidth-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=cctv_storage_bandwidth_calculator_readme)

## Model / مدل

Camera groups (count, average encoded Mbps, recorded hours/day); sum daily video bytes then multiply by retention. Free-capacity fraction f uses division by (1−f).

گروه دوربین با تعداد، بیت‌ریت میانگین ضبط و ساعات ضبط روزانه؛ جمع حجم روزانه، ضرب در روزهای نگهداری و تقسیم بر (۱−سهم آزاد).

## Worked example / مثال حل‌شده

32 cameras × 4 Mbps × 24h × 30d → 41.472 TB; 20% free → 51.84 TB. / ظرفیت لازم ۵۱٫۸۴ TB پس از RAID.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python cctv_storage_bandwidth_calculator.py
python -m unittest -v test_cctv_storage_bandwidth_calculator
```

## Limitations / محدودیت‌ها

Encoded bitrate is an input, not a result of resolution or codec alone. Excludes metadata and RAID. / سربار فایل سیستم و RAID جداست.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://help.axis.com/en-us/axis-site-designer (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
