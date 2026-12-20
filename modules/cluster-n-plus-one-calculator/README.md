# Cluster N+1 | محاسبه‌گر ظرفیت کلاستر N+1

**SAMN Engineering Laboratory · M8 · reference 0.1.0 · 2026-12-20**

[Cluster N+1 — full online tool / اجرای ابزار کامل](https://samn.ir/lab/cluster-n-plus-one-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=cluster_n_plus_one_calculator_readme)

## Model / مدل

Hosts are (comparable normalized CPU, usable GiB after overhead). Evaluate loss of every host; each surviving physical resource must meet workload after specified headroom.

ورودی هر هاست ظرفیت CPU نرمال‌شده و RAM مفید GiB پس از سربار؛ حذف تک‌تک هاست‌ها، کنترل مستقل منابع و حاشیه ظرفیت.

## Worked example / مثال حل‌شده

Hosts (40,256),(40,256),(80,512), 20% headroom; 450 GiB demand fails by 40.4 GiB after the largest host loss. / کسری RAM برابر ۴۰٫۴ GiB.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python cluster_n_plus_one_calculator.py
python -m unittest -v test_cluster_n_plus_one_calculator
```

## Limitations / محدودیت‌ها

No admission-control, VM placement, storage, network, overcommit or availability guarantee. / مدل جایگذاری VM، Storage یا HA واقعی نیست.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

Public SAMN M8 description, reviewed 2026-12-20; vendor-specific admission control must be consulted separately.

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
