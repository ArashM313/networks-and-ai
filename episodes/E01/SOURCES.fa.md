# منابع قسمت ۰۱ و مبنای هر نمایش

## از نشانی تا صفحه

- [MDN — How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works) نقش کلاینت، سرور و درخواست صفحه. [اجزای URI طبق RFC 3986، بخش ۳](https://www.rfc-editor.org/rfc/rfc3986.html#section-3) برای تفکیک روش، میزبان و مسیر.
- [RFC 1034، بخش ۴٫۳ و ۵](https://www.rfc-editor.org/rfc/rfc1034.html#section-4.3) ارجاع، حل نام و استفاده از حافظهٔ نهان. [RFC 5737، بخش ۳](https://www.rfc-editor.org/rfc/rfc5737.html#section-3) بلوک نشانی‌های نمونه. [IANA](https://www.iana.org/help/example-domains) دامنهٔ نمونه. عدد 192.0.2.8 فقط نمایشی است و رکورد واقعی example.com محسوب نمی‌شود.
- [RFC 9293، بخش ۳٫۵](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.5) شروع اتصال TCP. بخش ۳٫۸ انتقال داده، ترتیب و بازیابی. [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html#section-2) نمای کلی TLS 1.3. [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) احراز هویت سرویس.
- [RFC 9110، بخش ۹٫۳٫۱](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.1) روش GET و بخش‌های [۱۵٫۳٫۱](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1) و [۱۵٫۵٫۵](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5) برای 200 و 404. سرور ممکن است مایل به افشای وجود منبع نباشد. پاسخ 404 به‌تنهایی مدرکی برای حذف فایل از سرور اصلی نیست.
- [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) حافظهٔ نهان HTTP، [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html#section-8) قالب HTTP/2، [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html) نسخهٔ سوم، [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) و [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html) نقش QUIC و TLS.
- [RFC 1812، بخش ۵٫۲٫۴٫۳](https://datatracker.ietf.org/doc/html/rfc1812#section-5.2.4.3) انتخاب پیشوند طولانی‌تر در مسیریابی IPv4. [MDN — How browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work) تجزیهٔ سند، منابع دیگر و رندر.

## تأخیر و آزمایش

- [RFC 2681](https://www.rfc-editor.org/rfc/rfc2681.html) تعریف زمان رفت و برگشت و [RFC 5136](https://www.rfc-editor.org/rfc/rfc5136.html) ظرفیت انتقال. ۸ مگابایت، ۸ و ۱۶ مگابیت بر ثانیه ورودی‌های فرضی مسئله‌اند و نتیجهٔ بنچمارک نیستند.
- [راهنمای ping در لینوکس](https://man7.org/linux/man-pages/man8/ping.8.html) و [راهنمای مایکروسافت](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping). محیط تولید ابزار اجرایی ping در دسترس نداشت و سوکت ICMP مجاز نبود. دستورهای ویدیو تمرین‌اند و هیچ خروجی پینگی ساخته نشده است.
- [RFC 1122، بخش ۳٫۲٫۱٫۳](https://www.rfc-editor.org/rfc/rfc1122.html#section-3.2.1.3) حلقهٔ بازگشت. [راهنمای رسمی پایتون](https://docs.python.org/3/library/http.server.html) نحوهٔ اتصال محلی، فایل پیش‌فرض، پاسخ خطا و محدودیت‌های امنیتی. درخواست‌های واقعی را با سرویس پایتون ۳٫۱۲٫۱۶ و کلاینت http.client بررسی کردیم. نتیجهٔ درخواست و پاسخ در lab/results.json و گزارش‌های متنی ذخیره شده. بدنهٔ ۸۹ بایتی مربوط به همین index.html است. پاسخ خطای ۳۳۵ بایتی هم به این نسخه مربوط است.
- در فیلم زمان‌ها و اندازهٔ بسته‌ها برای توضیح حرکت تغییر کرده‌اند. نمایش خط فرمان و مرورگر بازطراحی گرافیکی آزمایش است. هیچ بخش از این تصاویر ضبط بسته یا اندازه‌گیری سرعت اینترنت عمومی نیست.
