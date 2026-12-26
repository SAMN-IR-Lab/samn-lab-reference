# SAMN Lab — engineering reference examples | نمونه‌های مرجع لابراتوار SAMN

Independent, reproducible Python reference calculations, not production WordPress code. / نمونه‌های مستقل و بازتولیدپذیر پایتون؛ نه کد عملیاتی وردپرس.

[Open the full SAMN Lab / اجرای همه ابزارهای آنلاین](https://samn.ir/lab/?utm_source=github&utm_medium=referral&utm_campaign=samn_lab&utm_content=portfolio_readme)

Reference version 0.1.0 · Python 3.10+ · Standard library only.

| Tool / ابزار | Reference | Full online tool / اجرای آنلاین |
|---|---|---|
| M0 — IP Subnet Calculator / محاسبه‌گر IP و زیرشبکه | [README](modules/ip-subnet-calculator/README.md) | [SAMN](https://samn.ir/lab/ip-subnet-calculator/) |
| M3 — VLSM/VLAN Planner / برنامه‌ریز VLSM و VLAN | [README](modules/vlsm-vlan-planner/README.md) | [SAMN](https://samn.ir/lab/vlsm-vlan-planner/) |
| M1 — PoE and Port Budget / محاسبه‌گر PoE و ظرفیت پورت | [README](modules/poe-port-calculator/README.md) | [SAMN](https://samn.ir/lab/poe-port-calculator/) |
| M2 — RAID Capacity / محاسبه‌گر ظرفیت RAID | [README](modules/raid-capacity-calculator/README.md) | [SAMN](https://samn.ir/lab/raid-capacity-calculator/) |
| M4 — Transfer Time / محاسبه‌گر زمان انتقال اطلاعات | [README](modules/transfer-time-calculator/README.md) | [SAMN](https://samn.ir/lab/transfer-time-calculator/) |
| M5 — CCTV Storage and Bandwidth / محاسبه‌گر ظرفیت ذخیره‌سازی CCTV | [README](modules/cctv-storage-bandwidth-calculator/README.md) | [SAMN](https://samn.ir/lab/cctv-storage-bandwidth-calculator/) |
| M6 — Backup Repository / محاسبه‌گر مخزن پشتیبان‌گیری | [README](modules/backup-repository-calculator/README.md) | [SAMN](https://samn.ir/lab/backup-repository-calculator/) |
| M7 — UPS Power / محاسبه‌گر توان UPS | [README](modules/ups-power-calculator/README.md) | [SAMN](https://samn.ir/lab/ups-power-cooling-calculator/) |
| M8 — Cluster N+1 / محاسبه‌گر ظرفیت کلاستر N+1 | [README](modules/cluster-n-plus-one-calculator/README.md) | [SAMN](https://samn.ir/lab/cluster-n-plus-one-calculator/) |
| M9 — Fiber Optical Link Budget / محاسبه‌گر افت لینک فیبر نوری | [README](modules/fiber-optical-link-budget-calculator/README.md) | [SAMN](https://samn.ir/lab/fiber-optical-link-budget-calculator/) |
| M10 — Fiber Transceiver Profile Check / بررسی سازگاری ماژول فیبر نوری | [README](modules/fiber-transceiver-compatibility/README.md) | [SAMN](https://samn.ir/lab/fiber-transceiver-compatibility/) |
| M11 (provisional) — Rack U-space Check / شبیه‌ساز رک — کنترل فضای U | [README](modules/rack-designer/README.md) | [SAMN](https://samn.ir/lab/rack-designer/) |
| M12 (provisional) — Server DIMM Capacity Check / شبیه‌ساز RAM و CPU سرور — کنترل ظرفیت | [README](modules/hpe-ram-cpu-simulator/README.md) | [SAMN](https://samn.ir/lab/hpe-ram-cpu-simulator/) |
| M13 (provisional) — Storage-path and Hardware RAID Screening / انتخاب مسیر ذخیره‌سازی و RAID سرورهای HPE | [README](modules/hpe-storage/README.md) | [SAMN](https://samn.ir/lab/hpe-storage/) |
| M14 (provisional) — HPE Authenticity Evidence Screening / غربالگری شواهد اصالت تجهیزات HPE | [README](modules/hpe-authenticity/README.md) | [SAMN](https://samn.ir/lab/hpe-authenticity/) |
| M15 (provisional) — Cisco Authenticity Identifier Comparison / تطبیق شناسه‌های اصالت تجهیزات Cisco | [README](modules/cisco-authenticity/README.md) | [SAMN](https://samn.ir/lab/cisco-authenticity/) |
| M16 (provisional) — LTO Tape Cartridge and Backup Window Estimate / محاسبه تعداد نوار LTO و زمان بکاپ | [README](modules/lto-tape-drive-calculator/README.md) | [SAMN](https://samn.ir/lab/lto-tape-drive-calculator/) |

| M17 (provisional) — Cisco Compatibility Evidence and PoE Screening / غربالگری سازگاری تجهیزات Cisco | [README](modules/cisco-compatibility-checker/README.md) | [SAMN](https://samn.ir/lab/cisco-compatibility-checker/) |
| M18 (provisional) — Wi-Fi Indoor Link Estimate / تخمین پوشش Wi-Fi | [README](modules/wifi-planner/README.md) | [SAMN](https://samn.ir/lab/wifi-planner/) |

## Run the tests / اجرای تست‌ها

Each directory is standalone. From the project root:
```sh
python run_tests.py
```
For an individual example, read its bilingual README. Synthetic test inputs only; no customer configuration, private data, or vendor compatibility database. / صرفاً داده ساختگی؛ بدون تنظیمات مشتری و داده داخلی.

The examples deliberately implement bounded subsets of the live tools; production UI, complete numerical parity, exact equipment compatibility, and performance are not certified. / پوشش کد محدود و مستقل است؛ برابری کامل، سازگاری تجهیزات و کارکرد زنده سایت تأیید نشده است.

## Reporting / گزارش خطا

Provide a synthetic, minimal input and expected versus actual output. Never include a real customer's IP assignments, credentials, topology or equipment serials. / فقط ورودی نمونه ساختگی و خروجی مورد انتظار و واقعی؛ از درج داده مشتری یا اطلاعات محرمانه پرهیز کنید.

