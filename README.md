Last updated: 2026-12-24

# مكتبة acmclient للغة APL

مكتبة acmclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `acmclient`.

## التثبيت

```
عمار مكتبة تحميل acmclient
```

أو من داخل مشروعك:

```apl
استورد acmclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `acmclient`، فلازم تكون متسطبة:

```
pip install acmclient
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 18، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اي_سي_ام_كلاينت_اب_ACM_كلينت` | `acmclient.app.ACMClient` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_ريكويست_ورل` | `acmclient.app.ACMClient.get_request_url` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_سباس_سيجناتور` | `acmclient.app.ACMClient.get_spas_signature` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_جلب_سوبسكريب_بوست_بيانات` | `acmclient.app.ACMClient.get_subscribe_post_data` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_جيتكونفيج` | `acmclient.app.ACMClient.getconfig` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_سوبسكريب` | `acmclient.app.ACMClient.subscribe` | دالة |
| `اي_سي_ام_كلاينت_اب_ACM_كلينت_ونسوبسكريب` | `acmclient.app.ACMClient.unsubscribe` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير` | `acmclient.app.ServerListManager` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_كورينت_سيرفير_يب` | `acmclient.app.ServerListManager.get_current_server_ip` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_كورينت_ونيت` | `acmclient.app.ServerListManager.get_current_unit` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_جلب_ونيت_ادريس` | `acmclient.app.ServerListManager.get_unit_address` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_ريكويست_سيرفير_قائمة_ورل` | `acmclient.app.ServerListManager.request_server_list_url` | دالة |
| `اي_سي_ام_كلاينت_اب_سيرفير_قائمة_ماناجير_فيتش_سيرفير_قائمة` | `acmclient.app.ServerListManager.fetch_server_list` | دالة |
| `اي_سي_ام_كلاينت_وتيلس_تشيك_بارام_يسفاليد` | `acmclient.utils.check_param_isvalid` | دالة |
| `اي_سي_ام_كلاينت_وتيلس_تشيك_بيانات_يد` | `acmclient.utils.check_data_id` | دالة |
| `اي_سي_ام_كلاينت_وتيلس_تشيك_جمّع` | `acmclient.utils.check_group` | دالة |
| `اي_سي_ام_كلاينت_وتيلس_جلب_مد_5_نص` | `acmclient.utils.get_md5_string` | دالة |
| `اي_سي_ام_كلاينت_وتيلس_هماكشا_1_ينكريبت` | `acmclient.utils.hmacsha1_encrypt` | دالة |
| `اي_سي_ام_كلاينت_اب_GET_إعداد_سوفيكس` | `acmclient.app.GET_CONFIG_SUFFIX` | ثابت |
| `اي_سي_ام_كلاينت_اب_سوبسكريب_سوبفيكس` | `acmclient.app.SUBSCRIBE_SUBFFIX` | ثابت |
| `اي_سي_ام_كلاينت_كونست_LINE_سيباراتور` | `acmclient.const.LINE_SEPARATOR` | ثابت |
| `اي_سي_ام_كلاينت_كونست_WORD_سيباراتور` | `acmclient.const.WORD_SEPARATOR` | ثابت |
| `اي_سي_ام_كلاينت_كونست_افتراضي_GROUP` | `acmclient.const.DEFAULT_GROUP` | ثابت |
| `اي_سي_ام_كلاينت_كونست_داتيد_سيرفير_LIST` | `acmclient.const.DATAID_SERVER_LIST` | ثابت |
| `اي_سي_ام_كلاينت_كونست_كورينت_UNIT` | `acmclient.const.CURRENT_UNIT` | ثابت |
| `اي_سي_ام_كلاينت_وتيلس_REG_VALID_CHAR` | `acmclient.utils.REG_VALID_CHAR` | ثابت |
