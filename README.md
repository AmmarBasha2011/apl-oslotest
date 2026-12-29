Last updated: 2026-12-06

# مكتبة oslotest للغة APL

مكتبة oslotest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslotest`.

## التثبيت

```
عمار مكتبة تحميل oslotest
```

أو من داخل مشروعك:

```apl
استورد oslotest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslotest`، فلازم تكون متسطبة:

```
pip install oslotest
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 20، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلوتيست_أساس_أساس_تيست_كاس` | `oslotest.base.BaseTestCase` | دالة |
| `وسلوتيست_أساس_أساس_تيست_كاس_أضف_كلينوب` | `oslotest.base.BaseTestCase.addCleanup` | دالة |
| `وسلوتيست_أساس_أساس_تيست_كاس_إنشاء_تيمبفيليس` | `oslotest.base.BaseTestCase.create_tempfiles` | دالة |
| `وسلوتيست_أساس_أساس_تيست_كاس_ضبط_وب` | `oslotest.base.BaseTestCase.setUp` | دالة |
| `وسلوتيست_اوتبوت_كابتور_اوتبوت` | `oslotest.output.CaptureOutput` | دالة |
| `وسلوتيست_اوتبوت_كابتور_اوتبوت_ضبط_وب` | `oslotest.output.CaptureOutput.setUp` | دالة |
| `وسلوتيست_تولس_إعداد_بارس_ارجومينتس` | `oslotest.tools.config.parse_arguments` | دالة |
| `وسلوتيست_تولس_إعداد_جلب_إعداد_بارسير` | `oslotest.tools.config.get_config_parser` | دالة |
| `وسلوتيست_سجل_كونفيجور_تسجيل` | `oslotest.log.ConfigureLogging` | دالة |
| `وسلوتيست_سجل_كونفيجور_تسجيل_ضبط_وب` | `oslotest.log.ConfigureLogging.setUp` | دالة |
| `وسلوتيست_كريتيفيل_إنشاء_ملف_ويث_كونتينت` | `oslotest.createfile.CreateFileWithContent` | دالة |
| `وسلوتيست_كريتيفيل_إنشاء_ملف_ويث_كونتينت_ضبط_وب` | `oslotest.createfile.CreateFileWithContent.setUp` | دالة |
| `وسلوتيست_مهلة_مهلة` | `oslotest.timeout.Timeout` | دالة |
| `وسلوتيست_مهلة_مهلة_ضبط_وب` | `oslotest.timeout.Timeout.setUp` | دالة |
| `وسلوتيست_مودوليس_ديسابل_مودول_فيكستور` | `oslotest.modules.DisableModuleFixture` | دالة |
| `وسلوتيست_مودوليس_ديسابل_مودول_فيكستور_ضبط_وب` | `oslotest.modules.DisableModuleFixture.setUp` | دالة |
| `وسلوتيست_موك_فيكستور_أساس` | `oslotest.mock_fixture.Base` | دالة |
| `وسلوتيست_موك_فيكستور_باتش_موك_مودول` | `oslotest.mock_fixture.patch_mock_module` | دالة |
| `وسلوتيست_موك_فيكستور_موك_اوتوسبيك_فيكستور` | `oslotest.mock_fixture.MockAutospecFixture` | دالة |
| `وسلوتيست_موك_فيكستور_موك_اوتوسبيك_فيكستور_ضبط_وب` | `oslotest.mock_fixture.MockAutospecFixture.setUp` | دالة |
| `وسلوتيست_أساس_أساس_تيست_كاس_افتراضي_مهلة` | `oslotest.base.BaseTestCase.DEFAULT_TIMEOUT` | ثابت |
| `وسلوتيست_أساس_أساس_تيست_كاس_مهلة_سكالينج_عامل` | `oslotest.base.BaseTestCase.TIMEOUT_SCALING_FACTOR` | ثابت |
| `وسلوتيست_سجل_كونفيجور_تسجيل_افتراضي_فورمات` | `oslotest.log.ConfigureLogging.DEFAULT_FORMAT` | ثابت |
| `وسلوتيست_موك_فيكستور_TYPE_تشيكينج` | `oslotest.mock_fixture.TYPE_CHECKING` | ثابت |
