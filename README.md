# مكتبة subprocess32 للغة APL

مكتبة subprocess32 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `subprocess32`.

## التثبيت

```
عمار مكتبة تحميل subprocess32
```

أو من داخل مشروعك:

```apl
استورد subprocess32
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `subprocess32`، فلازم تكون متسطبة:

```
pip install subprocess32
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 19، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبروسيس_32_استدعاء` | `subprocess.call` | دالة |
| `سوبروسيس_32_بوبين` | `subprocess.Popen` | دالة |
| `سوبروسيس_32_بوبين_انتظار` | `subprocess.Popen.wait` | دالة |
| `سوبروسيس_32_بوبين_بول` | `subprocess.Popen.poll` | دالة |
| `سوبروسيس_32_بوبين_تيرمينات` | `subprocess.Popen.terminate` | دالة |
| `سوبروسيس_32_بوبين_سيند_سيجنال` | `subprocess.Popen.send_signal` | دالة |
| `سوبروسيس_32_بوبين_كومونيكات` | `subprocess.Popen.communicate` | دالة |
| `سوبروسيس_32_بوبين_كيل` | `subprocess.Popen.kill` | دالة |
| `سوبروسيس_32_تشيك_استدعاء` | `subprocess.check_call` | دالة |
| `سوبروسيس_32_تشيك_اوتبوت` | `subprocess.check_output` | دالة |
| `سوبروسيس_32_جيتاوتبوت` | `subprocess.getoutput` | دالة |
| `سوبروسيس_32_جيتستاتوساوتبوت` | `subprocess.getstatusoutput` | دالة |
| `سوبروسيس_32_سوبروسيس_خطأ` | `subprocess.SubprocessError` | دالة |
| `سوبروسيس_32_شغّل` | `subprocess.run` | دالة |
| `سوبروسيس_32_قائمة_2_كمدلين` | `subprocess.list2cmdline` | دالة |
| `سوبروسيس_32_كاليد_بروسيس_خطأ` | `subprocess.CalledProcessError` | دالة |
| `سوبروسيس_32_كومبليتيد_بروسيس` | `subprocess.CompletedProcess` | دالة |
| `سوبروسيس_32_كومبليتيد_بروسيس_تشيك_ريتورنكود` | `subprocess.CompletedProcess.check_returncode` | دالة |
| `سوبروسيس_32_مهلة_منتهي` | `subprocess.TimeoutExpired` | دالة |
| `سوبروسيس_32_PIPE` | `subprocess.PIPE` | ثابت |
| `سوبروسيس_32_ديفنول` | `subprocess.DEVNULL` | ثابت |
| `سوبروسيس_32_ستداوت` | `subprocess.STDOUT` | ثابت |
