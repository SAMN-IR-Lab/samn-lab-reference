# RAID Capacity | محاسبه‌گر ظرفیت RAID

**SAMN Engineering Laboratory · M2 · reference 0.1.0 · 2026-12-20**

[RAID Capacity — full online tool / اجرای ابزار کامل](https://samn.ir/lab/raid-capacity-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=raid_capacity_calculator_readme)

## Model / مدل

Equal-sized disks, count includes dedicated spares. Nominal RAID0/1/5/6/10/50/60 data capacity in decimal TB; parity groups must be equal. Exclude controller overhead.

دیسک هم‌اندازه، تعداد کل شامل Spare؛ ظرفیت اسمی RAID0/1/5/6/10/50/60 بر حسب TB با گروه‌های مساوی؛ سربار کنترلر کسر نشده است.

## Worked example / مثال حل‌شده

12×7.68 TB RAID6 → 76.8 TB; one spare → 69.12 TB. / یک دیسک رزرو ظرفیت را به ۶۹٫۱۲ TB می‌رساند.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python raid_capacity_calculator.py
python -m unittest -v test_raid_capacity_calculator
```

## Limitations / محدودیت‌ها

No performance/rebuild/availability guarantee; RAID is not backup. RAID1 exactly two drives. / RAID جایگزین بکاپ نیست؛ RAID1 فقط دو دیسک.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.dell.com/support/kbdoc/en-us/000128635/dell-servers-what-are-the-raid-levels-and-their-specifications (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
