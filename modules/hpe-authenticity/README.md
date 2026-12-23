# HPE authenticity evidence — screening | اصالت‌سنجی تجهیزات HPE — غربالگری شواهد

**SAMN Engineering Laboratory · M14 (provisional) · reference 0.1.0 · 2026-12-23**

[Full online tool / ابزار کامل آنلاین](https://samn.ir/lab/hpe-authenticity/)

## Model / مدل

Manually record categorical observations for catalog/part lookup, warranty identity lookup, and physical inspection. For each of these three generic checks use match, discrepancy, unavailable or not_checked. A match means the observed identification evidence is consistent, not that warranty is active. No physical units.

ثبت دستی شواهد سه بررسی عمومی: کاتالوگ/قطعه، تطبیق شناسه در بررسی گارانتی و بررسی فیزیکی. وضعیت هر مورد: انطباق، مغایرت، عدم دسترسی یا بررسی‌نشده. انطباق به معنی هماهنگی شواهد شناسه است نه فعال بودن گارانتی. ورودی‌ها واحد فیزیکی ندارند.

- `requires_review`: at least one discrepancy / حداقل یک مغایرت نیازمند پیگیری.
- `incomplete`: no discrepancy but evidence pending / شواهد ناقص بدون مغایرت مشخص.
- `initial_consistency`: all three observations match / انطباق اولیه هر سه مشاهده.

Authenticity always remains not_determined. / اصالت در همه حالات تعیین‌نشده است.

## Run / اجرا

Python 3.10+ standard library / بدون وابستگی خارجی:

```sh
python hpe_authenticity.py
python -m unittest -v
```

Synthetic example: catalog match, warranty unavailable, physical not checked → incomplete; unavailable lookup does not indicate counterfeit. / نمونه فرضی: انطباق کاتالوگ، عدم دسترسی به گارانتی و بررسی فیزیکی انجام‌نشده → ناقص؛ عدم دسترسی نشانه تقلبی بودن نیست.

## Limits / محدودیت‌ها

No API or requests to HPE, no serials or part numbers needed, no vendor catalog, no official authentication, no scoring, no warranty eligibility or condition assessment. This reference uses three generic evidence categories; the live workflow supports equipment-specific checklists and reports. Manufacturer confirmation, if obtained, must be recorded and interpreted separately.

فاقد API یا ارسال درخواست، بدون نیاز به سریال یا پارت‌نامبر، بدون کاتالوگ سازنده، تأیید رسمی، امتیازدهی یا بررسی اعتبار گارانتی و وضعیت کالا. این نمونه سه دسته عمومی دارد؛ ابزار اصلی چک‌لیست‌های تخصصی و گزارش ارائه می‌دهد. پاسخ رسمی سازنده در صورت دریافت باید جداگانه ثبت و تحلیل شود.

Independent reference implementation, not the production WordPress code or full functional parity. / نمونه مرجع مستقل، نه سورس عملیاتی وردپرس یا معادل تمام قابلیت‌ها.

[Public SAMN tool and scope](https://samn.ir/lab/hpe-authenticity/) · [SAMN Lab](https://samn.ir/lab/)
