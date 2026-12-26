# Cisco compatibility evidence and PoE screening | غربالگری سازگاری Cisco و بودجه PoE

**SAMN Engineering Laboratory · M17 (provisional) · reference 0.1.0 · 2026-12-26**

[Full online tool / ابزار کامل آنلاین](https://samn.ir/lab/cisco-compatibility-checker/)

## Model / مدل

Exact device PID and part PID, case-insensitive, trimming only outer whitespace; preserve the equals suffix. Return documented supported/not_supported/unknown and source. Only two public Catalyst 3850 relations are included. Unknown does not mean incompatible.
For homogeneous devices, PSE allocation W × integer count = demand; design budget = available W × (1 − reserve fraction). Remaining = design budget − demand; zero remaining passes aggregate screening. Exact fractional arithmetic.

شناسه دقیق دستگاه و قطعه (بدون حساسیت به بزرگی حروف و با حفظ پسوند مساوی) بررسی می‌شود؛ نتیجه پشتیبانی‌شده، پشتیبانی‌نشده یا نامشخص است. فقط دو رابطه مستند عمومی Catalyst 3850 در نمونه وجود دارد. نامشخص به معنی ناسازگار نیست.
توان تخصیصی PSE برحسب وات ضربدر تعداد صحیح تجهیزات = تقاضا؛ بودجه طراحی = بودجه قابل استفاده × (۱ − کسر رزرو). اختلاف بودجه و تقاضا، ظرفیت باقی‌مانده است؛ صفر قابل قبول است. محاسبه کسری دقیق.

## Worked example / مثال حل‌شده

WS-C3850-48P with C3850-NM-4-10G: documented support; WS-C3850-24P with the same module: not supported. 24 × 30 W = 720 W; 740 W budget leaves 20 W. With 10% reserve, 666 W design budget, 54 W deficit.

ماژول نمونه روی WS-C3850-48P پشتیبانی مستند دارد ولی روی WS-C3850-24P ندارد. ۲۴ تجهیز × ۳۰ وات = ۷۲۰ وات؛ بودجه ۷۴۰ وات، ۲۰ وات باقی می‌گذارد. با رزرو ۱۰٪، بودجه طراحی ۶۶۶ وات و کسری ۵۴ وات است.

## Run / اجرا

Python 3.10+ standard library / بدون وابستگی خارجی:

```sh
python cisco_compatibility_checker.py
python -m unittest -v
```

## Limitations / محدودیت‌ها

Not full vendor catalog, production WordPress source, licensing validation, exact IOS XE release verification, port allocation, cooling, or redundant-PSU failure modeling. A documented relation is not proof of installed configuration suitability. Verify version, slots and per-port constraints independently. Synthetic numeric inputs; no customer data.

این نمونه کاتالوگ کامل، سورس وردپرس، تأیید لایسنس یا نسخه نرم‌افزار، تخصیص پورت، خنک‌سازی و خرابی پاور را پوشش نمی‌دهد. سازگاری نهایی، نسخه و محدودیت هر اسلات/پورت را مستقل بررسی کنید. داده پروژه منتشر نشده است.

## References / منابع

- [Cisco Catalyst 3850 Hardware Installation Guide — Product Overview](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3850/hardware/installation/guide/b_c3850_hig/m_prod_over.html), inspected 2026-12-26.
- [Cisco Catalyst 3850 data sheet](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/datasheet_c78-720918.html), network module matrix, inspected 2026-12-26.
- [SAMN Lab](https://samn.ir/lab/) — online calculators.

