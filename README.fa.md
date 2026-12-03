<p align="center"><img src="assets/brand.png" width="80" alt="Devura"></p>
<h1 align="center">دوورا | Devura</h1>
<p align="center"><strong>محیط کدنویسی با هوش مصنوعی برای ویندوز، مک و لینوکس</strong></p>
<p align="center"><a href="https://devura.me/fa">وب‌سایت</a> · <a href="docs/README.md">مستندات</a> · <a href="https://github.com/parsico/devura/releases">نسخه‌ها</a> · <a href="https://github.com/parsico/devura/issues/new/choose">گزارش مشکل</a></p>
<p align="center"><a href="README.md">English</a> · <a href="README.fa.md">فارسی</a></p>
<p align="center"><img src="https://img.shields.io/github/v/release/parsico/devura?label=Release&amp;color=b6cdeb&amp;labelColor=111b29" alt="Latest release"> <img src="https://img.shields.io/github/downloads/parsico/devura/total?color=a8cf8e&amp;labelColor=111b29" alt="Release downloads"> <a href="https://github.com/parsico/devura/stargazers"><img src="https://img.shields.io/github/stars/parsico/devura?color=e8ca7b&amp;labelColor=111b29" alt="GitHub stars"></a></p>

دوورا یک محیط دسکتاپ کدنویسی با هوش مصنوعی است که مدل‌ها، حساب‌های کدنویسی، فایل‌های پروژه، ویرایشگر، ترمینال و مرورگر را در یک فضای کاری کنار هم قرار می‌دهد. مکالمه‌های فارسی و انگلیسی، صف کارها و انتخاب مستقل مدل در هر چت پشتیبانی می‌شوند.

![محیط کاری دوورا شامل پروژه، چت و ابزارهای توسعه](docs/images/workspace.png)

## تازه‌های ۴٫۰٫۳

- **پاسخ‌های بصری:** پالت واقعی و کپی رنگ، جدول، نمودار، ماتریس رنگی، جدول تناوبی، فلوچارت، درخت و وراثت.
- **فعالیت روان‌تر:** صفحه‌بندی خروجی‌های بزرگ و پردازش جزئیات فقط هنگام بازکردن.
- **حفظ پاسخ‌ها:** پاسخ‌های دریافت‌شده با پیام صف‌شده یا Steer حذف نمی‌شوند.
- **کار تکراری کمتر:** کاهش اسکن‌های آماده‌سازی پروژه و تخصیص حافظه برای خواندن فایل‌های کوچک.

[تغییرات نسخه](CHANGELOG.md) · [یادداشت انتشار و هش فایل‌ها](https://github.com/parsico/devura/releases/tag/v4.0.3)

## دانلود دوورا

| System | Processor | Downloads |
| --- | --- | --- |
| Windows | x64 | [Installer](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-Setup-4.0.3.exe) · [No-install ZIP](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-no-install-x64.zip) |
| macOS | Apple Silicon | [DMG](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-macos-arm64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-macos-arm64.zip) |
| macOS | Intel x64 | [DMG](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-macos-x64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-macos-x64.zip) |
| Linux | x64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-x64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-x64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-x64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-x64.tar.gz) |
| Linux | ARM64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-arm64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-arm64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-arm64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.3/Devura-4.0.3-linux-arm64.tar.gz) |

فایل را با SHA-256 موجود در `SHA256SUMS.txt` ریلیز مقایسه کنید. در خروجی بدون نصب، پوشهٔ همراه برنامه را کامل نگه دارید. [راهنمای نصب](docs/installation.md).

خروجی بومی Windows ARM64 در این انتشار نیست؛ تست اجرای ایجنت آن هنوز موفق نشده است.

## قابلیت‌ها

| بخش | کاربرد |
| --- | --- |
| پروژه و مکالمه | پوشه‌های محلی، چت‌های مستقل، صف پیام و مدل جدا برای هر چت |
| حساب و مدل | اتصال حساب‌های پشتیبانی‌شدهٔ Codex، Claude Code، Antigravity و Copilot یا ارائه‌دهندهٔ API |
| ویرایشگر و ابزارها | بررسی و ویرایش کد، اجرای فرمان و بررسی خروجی در مرورگر |
| چت بصری | نمایش پالت، نمودار، جدول، ماتریس و ارتباط بین گره‌ها |
| Activity | مشاهدهٔ فراخوانی ابزار، نتیجه، خطا و پیشرفت گزارش‌شدهٔ انتقال |
| صوت | تبدیل گفتار فارسی و انگلیسی به متن روی دستگاه؛ قطع‌و‌وصل شنیدن مستقل از ارسال |
| اسکیل و افزونه | راهنمای تخصصی پروژه و قابلیت‌های متصل متناسب با کار |

قیمت، دسترس‌پذیری و محدودیت مصرف سرویس‌های متصل به حساب و ارائه‌دهندهٔ آن‌ها بستگی دارد. کد، نمودار و دادهٔ تولیدشده باید بررسی شوند.

## شروع کار

۱. خروجی مناسب سیستم‌عامل و معماری پردازنده را نصب کنید.
۲. در **Models & Providers** حساب یا مدل را متصل کنید.
۳. پوشهٔ پروژه، مدل و سطح دسترسی مناسب را انتخاب کنید و درخواست را بفرستید.
۴. پیش از انتشار تغییرات، نتیجه را در Activity، فایل‌ها و صفحهٔ اجراشده بررسی کنید.

## نمونهٔ پاسخ‌های بصری

این تصاویر از دادهٔ نمایشی و محیط آزمایش جدا گرفته شده‌اند.

![پاسخ بصری دوورا با خانه‌های رنگی جدول تناوبی و پالت](docs/images/visual-chat-4.0.3.png)

![فلوچارت دوورا با نمادهای استاندارد و اتصال گره‌ها](docs/images/flowchart-4.0.3.png)

## نگاهی به برنامه

تصاویر با یک پروژهٔ نمایشی محلی گرفته شده‌اند؛ وضعیت حساب‌ها و امکانات هر سرویس به تنظیمات شما بستگی دارد.

![دوورا روی مک اپل سیلیکون](docs/images/macos-apple-silicon.png)

| ویرایشگر کد و IntelliSense | اتصال حساب ایجنت‌ها |
| :---: | :---: |
| ![ویرایشگر کد دوورا با رنگ‌بندی TypeScript و ابزارهای پروژه](docs/images/code-editor.png) | ![اتصال Codex و Claude Code و Antigravity و GitHub Copilot در دوورا](docs/images/coding-accounts.png) |

| مارکت‌پلیس پلاگین‌ها | مارکت‌پلیس اسکیل‌ها |
| :---: | :---: |
| ![مارکت‌پلیس پلاگین‌های دوورا و ابزارهای MCP](docs/images/plugin-marketplace.png) | ![مرور و نصب اسکیل‌های skills.sh برای پروژه](docs/images/skills-marketplace.png) |

| تم‌ها و شخصی‌سازی | ارائه‌دهندگان و مدل‌ها |
| :---: | :---: |
| ![تنظیمات تم و شخصی‌سازی محیط دوورا](docs/images/appearance.png) | ![تنظیم ارائه‌دهندگان و مدل‌های هوش مصنوعی در دوورا](docs/images/model-providers.png) |

| شبکه و پروکسی | گفتگوی پروژه |
| :---: | :---: |
| ![مدیریت پروکسی و اشتراک‌های شبکهٔ دوورا](docs/images/network-profiles.png) | ![گفتگوی ایجنت با لینک فایل‌های پروژه و ورودی پیام](docs/images/chat.png) |

<p align="center"><a href="docs/SCREENSHOTS.fa.md">مشاهدهٔ گالری کامل تصاویر ↗</a></p>

## سازگاری و محدودیت‌ها

هدف‌های پشتیبانی‌شده Windows 10/11، macOS 13.5 و جدیدتر و لینوکس با glibc 2.35 یا جدیدتر هستند. خروجی ۳۲بیتی ارائه نمی‌شود. کنترل بومی کامپیوتر روی ویندوز و macOS 15 و جدیدتر در دسترس است؛ در مک مجوزهای Screen Recording و Accessibility لازم‌اند. لینوکس از ابزارهای مرورگر و فرمان‌های محلی استفاده می‌کند.

نسخه‌های مک ad-hoc امضا شده‌اند و notarization اپل ندارند. نصب‌کنندهٔ ویندوز امضای Authenticode ندارد. خروجی را از ریلیز رسمی بگیرید و هش آن را بررسی کنید.

این مخزن شامل خروجی‌ها، مستندات و پیش‌نمایش رابط است؛ **سورس کامل برنامهٔ دسکتاپ در این مخزن منتشر نشده است**. [مجوز](LICENSE) و اطلاعیه‌های اجزای داخل بسته را ببینید. دوورا وابسته به شرکت‌های ارائه‌دهندهٔ حساب و مدل نیست.

## مستندات و مشارکت

[نصب](docs/installation.md) · [قابلیت‌ها](docs/capabilities.md) · [رفع اشکال](docs/troubleshooting.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md)

برای گزارش باگ نسخه، سیستم‌عامل، معماری، مراحل تکرار و شواهد بدون اطلاعات خصوصی را بفرستید. اگر دوورا برایتان مفید است، [به مخزن ستاره بدهید](https://github.com/parsico/devura/stargazers) یا یک تجربهٔ بررسی‌شده را معرفی کنید. رمز، توکن و فایل خصوصی پروژه را در گزارش عمومی نگذارید.
