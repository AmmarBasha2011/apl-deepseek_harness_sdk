Last updated: 2026-12-05

# مكتبة deepseek_harness_sdk للغة APL

مكتبة deepseek_harness للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `deepseek_harness`.

## التثبيت

```
عمار مكتبة تحميل deepseek_harness_sdk
```

أو من داخل مشروعك:

```apl
استورد deepseek_harness
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `deepseek_harness`، فلازم تكون متسطبة:

```
pip install deepseek-harness-sdk
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 61، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس` | `deepseek_harness.api.DeepSeekHarness` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_أغلق` | `deepseek_harness.api.DeepSeekHarness.close` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_إعداد` | `deepseek_harness.api.DeepSeekHarnessConfig` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_بدء` | `deepseek_harness.api.DeepSeekHarness.start` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_بدء_سيسيون` | `deepseek_harness.api.DeepSeekHarness.start_session` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_ريسوم_سيسيون` | `deepseek_harness.api.DeepSeekHarness.resume_session` | دالة |
| `ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_شغّل` | `deepseek_harness.api.DeepSeekHarness.run` | دالة |
| `ديبسيك_هارنيس_ابي_سيسيون` | `deepseek_harness.api.Session` | دالة |
| `ديبسيك_هارنيس_ابي_سيسيون_جلب_وركينج_ديريكتوري` | `deepseek_harness.api.Session.get_working_directory` | دالة |
| `ديبسيك_هارنيس_ابي_سيسيون_شغّل` | `deepseek_harness.api.Session.run` | دالة |
| `ديبسيك_هارنيس_ابي_سيسيون_ضبط_وركينج_ديريكتوري` | `deepseek_harness.api.Session.set_working_directory` | دالة |
| `ديبسيك_هارنيس_ابي_شغّل_نتيجة` | `deepseek_harness.api.RunResult` | دالة |
| `ديبسيك_هارنيس_ابي_فينال_ريسبونس` | `deepseek_harness.api.final_response` | دالة |
| `ديبسيك_هارنيس_ابي_فينيش_ريسون` | `deepseek_harness.api.finish_reason` | دالة |
| `ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون` | `deepseek_harness.client.NotificationSubscription` | دالة |
| `ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_أغلق` | `deepseek_harness.client.NotificationSubscription.close` | دالة |
| `ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_التالي` | `deepseek_harness.client.NotificationSubscription.next` | دالة |
| `ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_درين` | `deepseek_harness.client.NotificationSubscription.drain` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_إعداد` | `deepseek_harness.client.HarnessConfig` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت` | `deepseek_harness.client.HarnessClient` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_أغلق` | `deepseek_harness.client.HarnessClient.close` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_التالي_ريكويست` | `deepseek_harness.client.HarnessClient.next_request` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_التالي_نوتيفيكاتيون` | `deepseek_harness.client.HarnessClient.next_notification` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_بدء` | `deepseek_harness.client.HarnessClient.start` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_جلب_وركينج_ديريكتوري` | `deepseek_harness.client.HarnessClient.get_working_directory` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسبوند` | `deepseek_harness.client.HarnessClient.respond` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسبوند_خطأ` | `deepseek_harness.client.HarnessClient.respond_error` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسوم_سيسيون` | `deepseek_harness.client.HarnessClient.resume_session` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريكويست` | `deepseek_harness.client.HarnessClient.request` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سوبسكريب_سيسيون_نوتيفيكاتيونس` | `deepseek_harness.client.HarnessClient.subscribe_session_notifications` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سوبسكريب_نوتيفيكاتيونس` | `deepseek_harness.client.HarnessClient.subscribe_notifications` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سيسيون_برومبت` | `deepseek_harness.client.HarnessClient.session_prompt` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ضبط_وركينج_ديريكتوري` | `deepseek_harness.client.HarnessClient.set_working_directory` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_نوتيفي` | `deepseek_harness.client.HarnessClient.notify` | دالة |
| `ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ينيتياليز` | `deepseek_harness.client.HarnessClient.initialize` | دالة |
| `ديبسيك_هارنيس_موديلس_ابروفال_ريكويست_بارامس` | `deepseek_harness.models.ApprovalRequestParams` | دالة |
| `ديبسيك_هارنيس_موديلس_ابروفال_ريكويست_نتيجة` | `deepseek_harness.models.ApprovalRequestResult` | دالة |
| `ديبسيك_هارنيس_موديلس_ريسوم_سيسيون_خيارات` | `deepseek_harness.models.ResumeSessionOptions` | دالة |
| `ديبسيك_هارنيس_موديلس_سيرفير_معلومات` | `deepseek_harness.models.ServerInfo` | دالة |
| `ديبسيك_هارنيس_موديلس_كوماند_خطأ_نتيجة` | `deepseek_harness.models.CommandErrorResult` | دالة |
| `ديبسيك_هارنيس_موديلس_كوماند_سوكسيس_نتيجة` | `deepseek_harness.models.CommandSuccessResult` | دالة |
| `ديبسيك_هارنيس_موديلس_كوماند_يكسيكوتيون` | `deepseek_harness.models.CommandExecution` | دالة |
| `ديبسيك_هارنيس_موديلس_نوتيفيكاتيون` | `deepseek_harness.models.Notification` | دالة |
| `ديبسيك_هارنيس_موديلس_وسير_كويستيون_انسوير` | `deepseek_harness.models.UserQuestionAnswer` | دالة |
| `ديبسيك_هارنيس_موديلس_وسير_كويستيون_انسوير_عنصر` | `deepseek_harness.models.UserQuestionAnswerItem` | دالة |
| `ديبسيك_هارنيس_موديلس_وسير_كويستيون_ريكويست` | `deepseek_harness.models.UserQuestionRequest` | دالة |
| `ديبسيك_هارنيس_موديلس_ينكومينج_ريكويست` | `deepseek_harness.models.IncomingRequest` | دالة |
| `ديبسيك_هارنيس_موديلس_ينيتياليز_ريسبونس` | `deepseek_harness.models.InitializeResponse` | دالة |
| `ديبسيك_هارنيس_وفيك_ريكالكولات` | `deepseek_harness.office.recalculate` | دالة |
| `ديبسيك_هارنيس_وفيك_ريندير_يماجيس` | `deepseek_harness.office.render_images` | دالة |
| `ديبسيك_هارنيس_وفيك_ريندير_يماجيس_نتيجة` | `deepseek_harness.office.RenderImagesResult` | دالة |
| `ديبسيك_هارنيس_وفيك_رينديريد_يماج` | `deepseek_harness.office.RenderedImage` | دالة |
| `ديبسيك_هارنيس_وفيك_كونفيرت` | `deepseek_harness.office.convert` | دالة |
| `ديبسيك_هارنيس_وفيك_كونفيرسيون_نتيجة` | `deepseek_harness.office.ConversionResult` | دالة |
| `ديبسيك_هارنيس_وفيك_وفيك_خطأ` | `deepseek_harness.office.OfficeError` | دالة |
| `ديبسيك_هارنيس_وفيك_وفيك_خيارات` | `deepseek_harness.office.OfficeOptions` | دالة |
| `ديبسيك_هارنيس_وفيك_يماج_ريكتانجل` | `deepseek_harness.office.ImageRectangle` | دالة |
| `ديبسيك_هارنيس_يرورس_ترانسبورت_كلوسيد_خطأ` | `deepseek_harness.errors.TransportClosedError` | دالة |
| `ديبسيك_هارنيس_يرورس_جسون_ربك_خطأ` | `deepseek_harness.errors.JsonRpcError` | دالة |
| `ديبسيك_هارنيس_يرورس_سدك_بروتوكول_خطأ` | `deepseek_harness.errors.SdkProtocolError` | دالة |
| `ديبسيك_هارنيس_يرورس_هارنيس_خطأ` | `deepseek_harness.errors.HarnessError` | دالة |
