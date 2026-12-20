# Server DIMM Capacity Check | شبیه‌ساز RAM و CPU سرور — کنترل ظرفیت

**SAMN Engineering Laboratory · M12 (provisional) · reference 0.1.0 · 2026-12-20**

[Server DIMM Capacity Check — full online tool / اجرای ابزار کامل](https://samn.ir/lab/hpe-ram-cpu-simulator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=hpe_ram_cpu_simulator_readme)

## Model / مدل

Generic, synthetic arithmetic only: active populated CPU sockets, memory channels per CPU, slots per channel, selected DIMM count and capacity GiB. Maximum physical slot count is input-dependent.

صرفاً محاسبه عمومی ساختگی: سوکت CPU نصب‌شده، کانال هر CPU، اسلات هر کانال، تعداد و ظرفیت DIMM بر حسب GiB؛ تعداد اسلات بر اساس ورودی.

## Worked example / مثال حل‌شده

2 populated sockets × 8 channels × 2 slots = 32 slots; 16 × 64 GiB = 1024 GiB. / ۱٬۰۲۴ GiB ظرفیت فرضی.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python hpe_ram_cpu_simulator.py
python -m unittest -v test_hpe_ram_cpu_simulator
```

## Limitations / محدودیت‌ها

Not HPE model-specific compatibility. No CPU generation, DIMM mix/rank/speed, firmware, channel balancing or population rules. Verify exact HPE QuickSpecs and memory population guide. / هیچ ترکیب قابل خرید یا سازگاری نسل سرور تأیید نمی‌شود.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

Public SAMN HPE simulator URL confirmed in WordPress 2026-12-20; no static formula documentation. Generic synthetic arithmetic only; no HPE specification data included.

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
