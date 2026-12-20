# PoE and Port Budget | محاسبه‌گر PoE و ظرفیت پورت

**SAMN Engineering Laboratory · M1 · reference 0.1.0 · 2026-12-20**

[PoE and Port Budget — full online tool / اجرای ابزار کامل](https://samn.ir/lab/poe-port-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=poe_port_calculator_readme)

## Model / مدل

Per-switch groups of (count, allocated PSE W/device); check port count, per-port ceiling and PSE total budget separately; capacity to preserve free fraction f is load/(1−f).

گروه‌های تعداد دستگاه و توان تخصیص PSE، کنترل مستقل تعداد پورت، سقف پورت و توان سوئیچ؛ ظرفیت لازم برای سهم آزاد f برابر بار/(۱−f).

## Worked example / مثال حل‌شده

30×7 + 16×12 + 6×25 = 552 W, 52 ports; 20% free power → 690 W. / یک سوئیچ ۴۸ پورتی کافی نیست.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python poe_port_calculator.py
python -m unittest -v test_poe_port_calculator
```

## Limitations / محدودیت‌ها

Input allocation is PSE output, not measured PD draw. Homogeneous ports; no discovery, LLDP, passive PoE or cable thermal modeling. / توان PSE نه PD؛ لینک و نوع پورت واقعی را جداگانه بررسی کنید.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/infra/poe/poe-configuration-guide/g-poe/r-guidelines-for-poe.html (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
