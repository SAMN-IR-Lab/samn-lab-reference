# VLSM/VLAN Planner | برنامه‌ریز VLSM و VLAN

**SAMN Engineering Laboratory · M3 · reference 0.1.0 · 2026-12-20**

[VLSM/VLAN Planner — full online tool / اجرای ابزار کامل](https://samn.ir/lab/vlsm-vlan-planner/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=vlsm_vlan_planner_readme)

## Model / مدل

Allocate conventional IPv4 subnets largest-first from an aligned parent; each demand is (VLAN ID, host count). No existing reservations in this bounded sample.

تخصیص بزرگ به کوچک زیرشبکه‌های متعارف IPv4 در شبکه مبنای هم‌تراز؛ هر ورودی شناسه VLAN و تعداد میزبان است. نمونه بدون شبکه‌های رزروشده.

## Worked example / مثال حل‌شده

192.0.2.0/24, 100/50/20 hosts → /25, /26, /27; 32 addresses remain. / مثال: ۳۲ آدرس تخصیص‌نیافته.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python vlsm_vlan_planner.py
python -m unittest -v test_vlsm_vlan_planner
```

## Limitations / محدودیت‌ها

No IPv6, /31 allocations, gateway provisioning, growth or existing reservations; VLAN IDs do not imply vendor support. / تخصیص /31، IPv6، رشد، رزرو قبلی و پیکربندی Gateway خارج از مدل است.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.rfc-editor.org/rfc/rfc4632 (reopened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
