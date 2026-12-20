# Fiber Optical Link Budget | محاسبه‌گر افت لینک فیبر نوری

**SAMN Engineering Laboratory · M9 · reference 0.1.0 · 2026-12-20**

[Fiber Optical Link Budget — full online tool / اجرای ابزار کامل](https://samn.ir/lab/fiber-optical-link-budget-calculator/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=fiber_optical_link_budget_calculator_readme)

## Model / مدل

One directional optical budget: weak Rx = Tx_min − L_max; strong Rx = Tx_max − L_min. Check sensitivity plus reserve and overload independently; return theoretical extra-loss window.

بودجه یک جهت: کمترین Rx = Tx_min − L_max و بیشترین Rx = Tx_max − L_min؛ کنترل حساسیت همراه رزرو و overload جداگانه.

## Worked example / مثال حل‌شده

Tx_min −3, Tx_max 0, Rx sensitivity −20, max Rx −1 dBm; L_min=3, L_max=5.7, reserve=3 dB → net margin 8.3 dB, overload headroom 2 dB. / حاشیه پس از رزرو ۸٫۳ dB.

## Run / اجرا

Python 3.10+; standard library only / بدون وابستگی خارجی:
```sh
python fiber_optical_link_budget_calculator.py
python -m unittest -v test_fiber_optical_link_budget_calculator
```

## Limitations / محدودیت‌ها

Inputs must come from exact datasheets/measurement. Not an attenuation purchase recommendation or link certification. / تأیید Link Up، FEC و فاصله واقعی نیست.

This standalone model is not the WordPress implementation. Site interaction and complete production parity have not been verified. / این نمونه مستقل است و برابری کامل با اجرای سایت تأیید نشده است. Report reproducible errors with synthetic inputs only / گزارش خطا با داده ساختگی.

## Reference / مرجع

https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/data_sheet_c78-455693.html (opened 2026-12-20).

[All SAMN Lab tools / تمام ابزارهای لابراتوار](https://samn.ir/lab/)
