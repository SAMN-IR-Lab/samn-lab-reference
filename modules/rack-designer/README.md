# Rack U-space Check | شبیه‌ساز رک — کنترل فضای U

**SAMN Engineering Laboratory · M11 (provisional) · reference 0.1.0 · 2026-12-20**

[Rack U-space Check — full online tool / اجرای ابزار کامل](https://samn.ir/lab/rack-designer/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=rack_designer_readme)

## Model / مدل

Validate a synthetic rack height and equipment placements (start U, height U), numbered bottom-up; find overlaps/out-of-range placements and unused rack units.

کنترل چیدمان فرضی رک: شماره یونیت از پایین، موقعیت شروع و ارتفاع؛ تشخیص هم‌پوشانی و خارج از محدوده و تعداد U آزاد.

## Worked example / مثال حل‌شده

42U rack, 2U at U1 and 4U at U10 → 36 free U. / ۳۶ یونیت آزاد.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python rack_designer.py
python -m unittest -v test_rack_designer
```

## Limitations / محدودیت‌ها

Geometry only; not the visual simulator. No depth, rail, load, cooling, clearances or power verification. / ابعاد عمق، بار مکانیکی، سرمایش و توان جداگانه بررسی شوند.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

Public SAMN Rack Designer URL confirmed in WordPress 2026-12-20; static formula documentation unavailable. This is a new bounded geometry reference, not a claim of production parity.

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
