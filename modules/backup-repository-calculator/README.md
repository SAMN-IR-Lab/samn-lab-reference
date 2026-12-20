# Backup Repository | محاسبه‌گر مخزن پشتیبان‌گیری

**SAMN Engineering Laboratory · M6 · reference 0.1.0 · 2026-12-20**

[Backup Repository — full online tool / اجرای ابزار کامل](https://samn.ir/lab/backup-repository-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=backup_repository_calculator_readme)

## Model / مدل

One full plus N−1 increments, or idealized periodic full every F restore points. Uniform reduction ratio; explicit extra full count; capacity = modeled peak/(1−free).

یک Full و N−1 Incremental یا Full دوره‌ای فرضی؛ نسبت کاهش یکسان؛ Full موقت اضافه صریح؛ ظرفیت = Peak/(۱−سهم آزاد).

## Worked example / مثال حل‌شده

10 TB source, 14 points, 5% change, 2:1 reduction: 8.25 TB steady; 20% free → 10.3125 TB. / ظرفیت مفید حداقل ۱۰٫۳۱۲۵ TB.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python backup_repository_calculator.py
python -m unittest -v test_backup_repository_calculator
```

## Limitations / محدودیت‌ها

Not a Veeam sizing algorithm or restore guarantee. No chain aging, fast clone, GFS, merge or immutability model; add extra capacity explicitly. / مدل ساده و نه الگوریتم رسمی Veeam؛ بازیابی و کارایی جداگانه آزمایش شود.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://bp.veeam.com/vbr/2_Design_Structures/D_Veeam_Components/D_backup_repositories/repositories_storage.html (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
