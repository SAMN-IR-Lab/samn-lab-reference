# Storage-path and hardware RAID screening | بررسی مسیر ذخیره‌سازی و RAID سخت‌افزاری HPE

**SAMN Engineering Laboratory · M13 (provisional) · reference 0.1.0 · 2026-12-21**

[HPE Storage Lab — full online tool / اجرای ابزار کامل انتخاب کنترلر و RAID سرورهای HPE](https://samn.ir/lab/hpe-storage/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=hpe_storage_readme)

## Model / مدل

This standalone Python example screens a **single drive** against a user-described bay and connection path. Inputs are form factor (SFF, LFF, E3.S, M.2), drive protocol (SAS, SATA, NVME), protocols available on the selected path, connection type (hardware RAID, HBA, direct, software, unknown), documentation flags, and outstanding installation conditions. These categorical inputs have no physical units.

این نمونه مستقل، **یک دیسک** را با محفظه و مسیر اتصال تعریف‌شده توسط کاربر مقایسه می‌کند. ورودی‌ها فرم‌فکتور، پروتکل دیسک، پروتکل‌های مسیر، نوع اتصال، وضعیت مستند بودن مسیر و قطعه و شرایط باقی‌مانده نصب‌اند. این ورودی‌ها دسته‌ای و بدون واحد فیزیکی هستند.

| Output / خروجی | Meaning / مفهوم |
|---|---|
| `screen_pass` | Provided inputs match / انطباق اولیه ورودی‌های ارائه‌شده |
| `incompatible` | Known form/protocol mismatch / مغایرت مشخص فرم یا پروتکل |
| `unknown` | Missing evidence / اطلاعات ناکافی |
| `conditional` | More checks required / نیازمند بررسی بیشتر |
| `not_hardware_raid` | Defined path is not a hardware RAID path / مسیر تعریف‌شده RAID سخت‌افزاری نیست |

A matching single drive on a hardware RAID path remains conditional for actual array membership: controller mode, supported RAID level and other drives are outside this model. Documentation flags are inputs, not evidence that the program independently verified.

انطباق اولیه دیسک در مسیر RAID سخت‌افزاری همچنان مشروط است، چون حالت کنترلر، سطح RAID و سایر دیسک‌ها بررسی نشده‌اند. اطلاعات مستند بودن از ورودی کاربر دریافت می‌شوند و توسط برنامه تأیید مستقل نشده‌اند.

## Worked example / مثال حل‌شده

Synthetic example, no HPE SKU implied: SFF SAS drive in an SFF bay, SAS/SATA path, hardware RAID route, both documentation flags assumed true, no outstanding condition → installation `screen_pass`, hardware RAID `conditional`. Change the drive protocol to NVME and the installation result is `incompatible`.

نمونه فرضی و بدون پارت‌نامبر HPE: دیسک SFF SAS در محفظه SFF با مسیر SAS/SATA و کنترلر RAID سخت‌افزاری، با فرض مستند بودن مسیر و قطعه و نبود شرط باز → انطباق اولیه نصب، اما عضویت RAID مشروط. با تغییر پروتکل دیسک به NVME، نتیجه نصب ناسازگار است.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:

```sh
python hpe_storage.py
python -m unittest -v test_hpe_storage
```

## Limitations / محدودیت‌ها

Not HPE model-specific compatibility, not a procurement or array-creation recommendation. No actual controller, backplane, cable, firmware, drive part numbers, catalog data, carrier/slot rules, RAID levels, capacity or performance modeling. Verify the exact server QuickSpecs, controller and storage documentation before purchase or installation. Direct/HBA/software connections here mean no hardware RAID **on the specified path**; software RAID is outside scope.

این نمونه سازگاری واقعی تجهیزات HPE یا پیشنهاد خرید و ساخت آرایه نیست. کاتالوگ، شماره‌قطعه، بک‌پلین، کابل، فریم‌ور، حامل، تعداد جایگاه، سطوح RAID، ظرفیت و کارایی بررسی نمی‌شوند. قبل از خرید یا نصب، QuickSpecs و مدارک رسمی مدل دقیق را بررسی کنید. RAID نرم‌افزاری خارج از دامنه این مثال است.

This is independent reference code, not the production WordPress implementation. Site interaction and complete production parity have not been verified. / این کد مرجع مستقل است؛ برابری کامل با ابزار تولیدی تایید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

[SAMN HPE Storage Lab](https://samn.ir/lab/hpe-storage/) — public WordPress page and installation/RAID screening scope inspected 2026-12-21; no vendor compatibility data copied into this repository.

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/) · [RAID capacity / ظرفیت RAID](../raid-capacity-calculator/README.md)
