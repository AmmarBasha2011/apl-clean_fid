Last updated: 2026-12-06

# مكتبة clean_fid للغة APL

مكتبة cleanfid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cleanfid`.

## التثبيت

```
عمار مكتبة تحميل clean_fid
```

أو من داخل مشروعك:

```apl
استورد cleanfid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cleanfid`، فلازم تكون متسطبة:

```
pip install clean-fid
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 47، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلينفيد_دونلودس_هيلبير_تشيك_دونلود_ورل` | `cleanfid.downloads_helper.check_download_url` | دالة |
| `كلينفيد_دونلودس_هيلبير_تشيك_دونلود_ينسيبتيون` | `cleanfid.downloads_helper.check_download_inception` | دالة |
| `كلينفيد_دونلودس_هيلبير_دونلود_جوجل_دريف` | `cleanfid.downloads_helper.download_google_drive` | دالة |
| `كلينفيد_ريسيز_بويلد_ريسيزير` | `cleanfid.resize.build_resizer` | دالة |
| `كلينفيد_ريسيز_فولدير_ريسيزير` | `cleanfid.resize.FolderResizer` | دالة |
| `كلينفيد_ريسيز_ماك_ريسيزير` | `cleanfid.resize.make_resizer` | دالة |
| `كلينفيد_فيتوريس_بويلد_فيتور_يكستراكتور` | `cleanfid.features.build_feature_extractor` | دالة |
| `كلينفيد_فيتوريس_جلب_ريفيرينك_إحصاءات` | `cleanfid.features.get_reference_statistics` | دالة |
| `كلينفيد_فيتوريس_فيتور_يكستراكتور` | `cleanfid.features.feature_extractor` | دالة |
| `كلينفيد_فيد_احذف_كوستوم_إحصاءات` | `cleanfid.fid.remove_custom_stats` | دالة |
| `كلينفيد_فيد_تيست_إحصاءات_يكسيستس` | `cleanfid.fid.test_stats_exists` | دالة |
| `كلينفيد_فيد_جلب_باتش_فيتوريس` | `cleanfid.fid.get_batch_features` | دالة |
| `كلينفيد_فيد_جلب_فولدير_فيتوريس` | `cleanfid.fid.get_folder_features` | دالة |
| `كلينفيد_فيد_جلب_فيليس_فيتوريس` | `cleanfid.fid.get_files_features` | دالة |
| `كلينفيد_فيد_جلب_موديل_فيتوريس` | `cleanfid.fid.get_model_features` | دالة |
| `كلينفيد_فيد_فريتشيت_ديستانك` | `cleanfid.fid.frechet_distance` | دالة |
| `كلينفيد_فيد_فيد_فروم_فيتس` | `cleanfid.fid.fid_from_feats` | دالة |
| `كلينفيد_فيد_فيد_فولدير` | `cleanfid.fid.fid_folder` | دالة |
| `كلينفيد_فيد_فيد_موديل` | `cleanfid.fid.fid_model` | دالة |
| `كلينفيد_فيد_كومبار_فولديرس` | `cleanfid.fid.compare_folders` | دالة |
| `كلينفيد_فيد_كومبوت_فيد` | `cleanfid.fid.compute_fid` | دالة |
| `كلينفيد_فيد_كومبوت_كيد` | `cleanfid.fid.compute_kid` | دالة |
| `كلينفيد_فيد_كيرنيل_ديستانك` | `cleanfid.fid.kernel_distance` | دالة |
| `كلينفيد_فيد_ماك_كوستوم_إحصاءات` | `cleanfid.fid.make_custom_stats` | دالة |
| `كلينفيد_ليديربورد_جلب_سكور` | `cleanfid.leaderboard.get_score` | دالة |
| `كلينفيد_وتيلس_ريسيز_داتاسيت` | `cleanfid.utils.ResizeDataset` | دالة |
| `كلينفيد_ورابيرس_كلين_FID` | `cleanfid.wrappers.CleanFID` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_أضف_جين_يماجيس` | `cleanfid.wrappers.CleanFID.add_gen_images` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_أضف_ريل_يماجيس` | `cleanfid.wrappers.CleanFID.add_real_images` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_ريسيت_جين_فيتوريس` | `cleanfid.wrappers.CleanFID.reset_gen_features` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_ريسيت_ريل_فيتوريس` | `cleanfid.wrappers.CleanFID.reset_real_features` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_كالكولات_فيد` | `cleanfid.wrappers.CleanFID.calculate_fid` | دالة |
| `كلينفيد_ورابيرس_كلين_FID_كومبوت_فيتوريس` | `cleanfid.wrappers.CleanFID.compute_features` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_A` | `cleanfid.inception_pytorch.FIDInceptionA` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_A_فوروارد` | `cleanfid.inception_pytorch.FIDInceptionA.forward` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_C` | `cleanfid.inception_pytorch.FIDInceptionC` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_C_فوروارد` | `cleanfid.inception_pytorch.FIDInceptionC.forward` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_1` | `cleanfid.inception_pytorch.FIDInceptionE_1` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_1_فوروارد` | `cleanfid.inception_pytorch.FIDInceptionE_1.forward` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_2` | `cleanfid.inception_pytorch.FIDInceptionE_2` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_2_فوروارد` | `cleanfid.inception_pytorch.FIDInceptionE_2.forward` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_فيد_ينسيبتيون_ف_3` | `cleanfid.inception_pytorch.fid_inception_v3` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3` | `cleanfid.inception_pytorch.InceptionV3` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3_فوروارد` | `cleanfid.inception_pytorch.InceptionV3.forward` | دالة |
| `كلينفيد_ينسيبتيون_تورتشسكريبت_ديسابل_جبو_فوسير_عند_بت_19` | `cleanfid.inception_torchscript.disable_gpu_fuser_on_pt19` | دالة |
| `كلينفيد_ينسيبتيون_تورتشسكريبت_ينسيبتيون_V_3_W` | `cleanfid.inception_torchscript.InceptionV3W` | دالة |
| `كلينفيد_ينسيبتيون_تورتشسكريبت_ينسيبتيون_V_3_W_فوروارد` | `cleanfid.inception_torchscript.InceptionV3W.forward` | دالة |
| `كلينفيد_ينسيبتيون_بيتورتش_FID_ويغتس_URL` | `cleanfid.inception_pytorch.FID_WEIGHTS_URL` | ثابت |
| `كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3_افتراضي_BLOCK_INDEX` | `cleanfid.inception_pytorch.InceptionV3.DEFAULT_BLOCK_INDEX` | ثابت |
