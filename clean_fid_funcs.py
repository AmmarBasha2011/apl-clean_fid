"""مولّد تلقائياً — مكتبة clean_fid لـ APL.

مكتبة cleanfid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cleanfid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLEAN_FID_FUNCS = {
    "كلينفيد_دونلودس_هيلبير_تشيك_دونلود_ورل": "cleanfid.downloads_helper.check_download_url",
    "كلينفيد_دونلودس_هيلبير_تشيك_دونلود_ينسيبتيون": "cleanfid.downloads_helper.check_download_inception",
    "كلينفيد_دونلودس_هيلبير_دونلود_جوجل_دريف": "cleanfid.downloads_helper.download_google_drive",
    "كلينفيد_ريسيز_بويلد_ريسيزير": "cleanfid.resize.build_resizer",
    "كلينفيد_ريسيز_فولدير_ريسيزير": "cleanfid.resize.FolderResizer",
    "كلينفيد_ريسيز_ماك_ريسيزير": "cleanfid.resize.make_resizer",
    "كلينفيد_فيتوريس_بويلد_فيتور_يكستراكتور": "cleanfid.features.build_feature_extractor",
    "كلينفيد_فيتوريس_جلب_ريفيرينك_إحصاءات": "cleanfid.features.get_reference_statistics",
    "كلينفيد_فيتوريس_فيتور_يكستراكتور": "cleanfid.features.feature_extractor",
    "كلينفيد_فيد_احذف_كوستوم_إحصاءات": "cleanfid.fid.remove_custom_stats",
    "كلينفيد_فيد_تيست_إحصاءات_يكسيستس": "cleanfid.fid.test_stats_exists",
    "كلينفيد_فيد_جلب_باتش_فيتوريس": "cleanfid.fid.get_batch_features",
    "كلينفيد_فيد_جلب_فولدير_فيتوريس": "cleanfid.fid.get_folder_features",
    "كلينفيد_فيد_جلب_فيليس_فيتوريس": "cleanfid.fid.get_files_features",
    "كلينفيد_فيد_جلب_موديل_فيتوريس": "cleanfid.fid.get_model_features",
    "كلينفيد_فيد_فريتشيت_ديستانك": "cleanfid.fid.frechet_distance",
    "كلينفيد_فيد_فيد_فروم_فيتس": "cleanfid.fid.fid_from_feats",
    "كلينفيد_فيد_فيد_فولدير": "cleanfid.fid.fid_folder",
    "كلينفيد_فيد_فيد_موديل": "cleanfid.fid.fid_model",
    "كلينفيد_فيد_كومبار_فولديرس": "cleanfid.fid.compare_folders",
    "كلينفيد_فيد_كومبوت_فيد": "cleanfid.fid.compute_fid",
    "كلينفيد_فيد_كومبوت_كيد": "cleanfid.fid.compute_kid",
    "كلينفيد_فيد_كيرنيل_ديستانك": "cleanfid.fid.kernel_distance",
    "كلينفيد_فيد_ماك_كوستوم_إحصاءات": "cleanfid.fid.make_custom_stats",
    "كلينفيد_ليديربورد_جلب_سكور": "cleanfid.leaderboard.get_score",
    "كلينفيد_وتيلس_ريسيز_داتاسيت": "cleanfid.utils.ResizeDataset",
    "كلينفيد_ورابيرس_كلين_FID": "cleanfid.wrappers.CleanFID",
    "كلينفيد_ورابيرس_كلين_FID_أضف_جين_يماجيس": "cleanfid.wrappers.CleanFID.add_gen_images",
    "كلينفيد_ورابيرس_كلين_FID_أضف_ريل_يماجيس": "cleanfid.wrappers.CleanFID.add_real_images",
    "كلينفيد_ورابيرس_كلين_FID_ريسيت_جين_فيتوريس": "cleanfid.wrappers.CleanFID.reset_gen_features",
    "كلينفيد_ورابيرس_كلين_FID_ريسيت_ريل_فيتوريس": "cleanfid.wrappers.CleanFID.reset_real_features",
    "كلينفيد_ورابيرس_كلين_FID_كالكولات_فيد": "cleanfid.wrappers.CleanFID.calculate_fid",
    "كلينفيد_ورابيرس_كلين_FID_كومبوت_فيتوريس": "cleanfid.wrappers.CleanFID.compute_features",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_A": "cleanfid.inception_pytorch.FIDInceptionA",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_A_فوروارد": "cleanfid.inception_pytorch.FIDInceptionA.forward",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_C": "cleanfid.inception_pytorch.FIDInceptionC",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_C_فوروارد": "cleanfid.inception_pytorch.FIDInceptionC.forward",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_1": "cleanfid.inception_pytorch.FIDInceptionE_1",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_1_فوروارد": "cleanfid.inception_pytorch.FIDInceptionE_1.forward",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_2": "cleanfid.inception_pytorch.FIDInceptionE_2",
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ينسيبتيون_E_2_فوروارد": "cleanfid.inception_pytorch.FIDInceptionE_2.forward",
    "كلينفيد_ينسيبتيون_بيتورتش_فيد_ينسيبتيون_ف_3": "cleanfid.inception_pytorch.fid_inception_v3",
    "كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3": "cleanfid.inception_pytorch.InceptionV3",
    "كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3_فوروارد": "cleanfid.inception_pytorch.InceptionV3.forward",
    "كلينفيد_ينسيبتيون_تورتشسكريبت_ديسابل_جبو_فوسير_عند_بت_19": "cleanfid.inception_torchscript.disable_gpu_fuser_on_pt19",
    "كلينفيد_ينسيبتيون_تورتشسكريبت_ينسيبتيون_V_3_W": "cleanfid.inception_torchscript.InceptionV3W",
    "كلينفيد_ينسيبتيون_تورتشسكريبت_ينسيبتيون_V_3_W_فوروارد": "cleanfid.inception_torchscript.InceptionV3W.forward",
}

CLEAN_FID_CONSTS = {
    "كلينفيد_ينسيبتيون_بيتورتش_FID_ويغتس_URL": "cleanfid.inception_pytorch.FID_WEIGHTS_URL",
    "كلينفيد_ينسيبتيون_بيتورتش_ينسيبتيون_V_3_افتراضي_BLOCK_INDEX": "cleanfid.inception_pytorch.InceptionV3.DEFAULT_BLOCK_INDEX",
}

IMPORT_MODULES = ['cleanfid', 'cleanfid.downloads_helper', 'cleanfid.features', 'cleanfid.fid', 'cleanfid.inception_pytorch', 'cleanfid.inception_torchscript', 'cleanfid.leaderboard', 'cleanfid.resize', 'cleanfid.utils', 'cleanfid.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:cleanfid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLEAN_FID_HELP = [
    "# clean_fid - مكتبة cleanfid للغة APL",
]

_CLEAN_FID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clean_fid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLEAN_FID_CONSTS:
        return CLEAN_FID_CONSTS[word]
    if word in CLEAN_FID_FUNCS:
        return CLEAN_FID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLEAN_FID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLEAN_FID_TOKEN.sub(_clean_fid_replace, text)
