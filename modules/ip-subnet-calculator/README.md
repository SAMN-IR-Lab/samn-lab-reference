# IP Subnet Calculator | محاسبه‌گر IP و زیرشبکه

**SAMN Engineering Laboratory · M0 · reference 0.1.0 · 2026-12-20**

[IP Subnet Calculator — full online tool / اجرای ابزار کامل](https://samn.ir/lab/ip-subnet-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=ip_subnet_calculator_readme)

## Model / مدل

Analyze IPv4/IPv6 CIDR; return network, total addresses, IPv4 usable hosts and broadcast, wildcard. Split lazily with a 32-result display limit; aggregate exact prefixes and smallest covering prefix.

تحلیل IPv4/IPv6، تعداد آدرس، Network، میزبان متعارف و Broadcast/Wildcard برای IPv4؛ تقسیم هم‌اندازه با نمایش حداکثر ۳۲ مورد و تجمیع دقیق و پوشاننده.

## Worked example / مثال حل‌شده

192.0.2.70/26 → 192.0.2.64/26, 64 addresses, 62 hosts. / نمونه: ۶۴ آدرس و ۶۲ میزبان.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python ip_subnet_calculator.py
python -m unittest -v test_ip_subnet_calculator
```

## Limitations / محدودیت‌ها

/31 assumes point-to-point; IPv6 total is not an allocation recommendation. / پیشوند /31 برای لینک نقطه‌به‌نقطه؛ تعداد آدرس IPv6 الزاماً قابل تخصیص نیست.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

RFC 4632 (CIDR), RFC 3021, RFC 6164; https://www.rfc-editor.org/rfc/rfc4632 and https://docs.python.org/3/library/ipaddress.html (CIDR page reopened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
