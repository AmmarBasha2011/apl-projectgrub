"""مولّد تلقائياً — مكتبة projectgrub لـ APL.

مكتبة projectgrub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية projectgrub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROJECTGRUB_FUNCS = {
    "بروجيكتجروب_بريفليغت_بريفليغت_ريبورت": "projectgrub.preflight.PreflightReport",
    "بروجيكتجروب_بريفليغت_تشيك_بلاتفورم": "projectgrub.preflight.check_platform",
    "بروجيكتجروب_بريفليغت_تشيك_ثيميس_ديريكتوري_وريتابل": "projectgrub.preflight.check_themes_directory_writable",
    "بروجيكتجروب_بريفليغت_تشيك_جروب_إعداد_ريدابل": "projectgrub.preflight.check_grub_config_readable",
    "بروجيكتجروب_بريفليغت_تشيك_جروب_إعداد_وريتابل": "projectgrub.preflight.check_grub_config_writable",
    "بروجيكتجروب_بريفليغت_تشيك_جروب_حدّث_كوماند": "projectgrub.preflight.check_grub_update_command",
    "بروجيكتجروب_بريفليغت_تشيك_جروب_ديريكتوري": "projectgrub.preflight.check_grub_directory",
    "بروجيكتجروب_بريفليغت_تشيك_جروب_ينستاليد": "projectgrub.preflight.check_grub_installed",
    "بروجيكتجروب_بريفليغت_تشيك_ديسترو_كومباتيبيليتي": "projectgrub.preflight.check_distro_compatibility",
    "بروجيكتجروب_بريفليغت_تشيك_ديسك_سباك_افيلابل": "projectgrub.preflight.check_disk_space_available",
    "بروجيكتجروب_بريفليغت_تشيك_روت": "projectgrub.preflight.check_root",
    "بروجيكتجروب_بريفليغت_تشيك_نتيجة": "projectgrub.preflight.CheckResult",
    "بروجيكتجروب_بريفليغت_شغّل_كل_تشيكس": "projectgrub.preflight.run_all_checks",
    "بروجيكتجروب_بريفليغت_فاليدات_بريريكويسيتيس": "projectgrub.preflight.validate_prerequisites",
    "بروجيكتجروب_ثيم_ماناجير_ثيم": "projectgrub.theme_manager.Theme",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_إلى_قاموس": "projectgrub.theme_manager.Theme.to_dict",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون": "projectgrub.theme_manager.ThemeResolution",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون_ديسبلي_اسم": "projectgrub.theme_manager.ThemeResolution.display_name",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون_فروم_نص": "projectgrub.theme_manager.ThemeResolution.from_string",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون": "projectgrub.theme_manager.ThemeCollection",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_حسب_اسم": "projectgrub.theme_manager.ThemeCollection.get_by_name",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_حسب_ريسولوتيون": "projectgrub.theme_manager.ThemeCollection.get_by_resolution",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_فاليد": "projectgrub.theme_manager.ThemeCollection.get_valid",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير": "projectgrub.theme_manager.ThemeManager",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_افيلابل_ريسولوتيونس": "projectgrub.theme_manager.ThemeManager.get_available_resolutions",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_ثيم": "projectgrub.theme_manager.ThemeManager.get_theme",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_ثيميس": "projectgrub.theme_manager.ThemeManager.get_themes",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_ديسكوفير_ثيميس": "projectgrub.theme_manager.ThemeManager.discover_themes",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_ريفريش": "projectgrub.theme_manager.ThemeManager.refresh",
    "بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_سيرتش_ثيميس": "projectgrub.theme_manager.ThemeManager.search_themes",
    "بروجيكتجروب_ثيم_ماناجير_جلب_ثيم_ماناجير": "projectgrub.theme_manager.get_theme_manager",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير": "projectgrub.grub_installer.GRUBInstaller",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_جلب_ثيميس_دير": "projectgrub.grub_installer.GRUBInstaller.get_themes_dir",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_جلب_ينستاليد_ثيم_اسم": "projectgrub.grub_installer.GRUBInstaller.get_installed_theme_name",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_رولباك": "projectgrub.grub_installer.GRUBInstaller.rollback",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_فيريفي_ينستالاتيون": "projectgrub.grub_installer.GRUBInstaller.verify_installation",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_هل_ثيم_ينستاليد": "projectgrub.grub_installer.GRUBInstaller.is_theme_installed",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_هل_ريدي": "projectgrub.grub_installer.GRUBInstaller.is_ready",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_ونينستال": "projectgrub.grub_installer.GRUBInstaller.uninstall",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_ينستال": "projectgrub.grub_installer.GRUBInstaller.install",
    "بروجيكتجروب_جروب_ينستالير_جلب_ينستالير": "projectgrub.grub_installer.get_installer",
    "بروجيكتجروب_جروب_ينستالير_ونينستالاتيون_نتيجة": "projectgrub.grub_installer.UninstallationResult",
    "بروجيكتجروب_جروب_ينستالير_ينستالاتيون_نتيجة": "projectgrub.grub_installer.InstallationResult",
    "بروجيكتجروب_فاليداتورس_تشيك_ثيم_اسيتس": "projectgrub.validators.check_theme_assets",
    "بروجيكتجروب_فاليداتورس_جلب_ثيم_ميتاداتا": "projectgrub.validators.get_theme_metadata",
    "بروجيكتجروب_فاليداتورس_جلب_ريسولوتيون_فروم_مسار": "projectgrub.validators.get_resolution_from_path",
    "بروجيكتجروب_فاليداتورس_فاليدات_ثيم_اسم": "projectgrub.validators.validate_theme_name",
    "بروجيكتجروب_فاليداتورس_فاليدات_ثيم_تكست": "projectgrub.validators.validate_theme_txt",
    "بروجيكتجروب_فاليداتورس_فاليدات_ثيم_ستروكتور": "projectgrub.validators.validate_theme_structure",
    "بروجيكتجروب_فاليداتورس_فاليدات_ريسولوتيون_اسم": "projectgrub.validators.validate_resolution_name",
    "بروجيكتجروب_فاليداتورس_فاليداتيون_نتيجة": "projectgrub.validators.ValidationResult",
    "بروجيكتجروب_فاليداتورس_فاليداتيون_يسوي": "projectgrub.validators.ValidationIssue",
    "بروجيكتجروب_كلي_بدء": "projectgrub.cli.start",
    "بروجيكتجروب_كلي_تشيك": "projectgrub.cli.check",
    "بروجيكتجروب_كلي_حدّث": "projectgrub.cli.update",
    "بروجيكتجروب_كلي_فيرسيون": "projectgrub.cli.version",
    "بروجيكتجروب_كلي_قائمة": "projectgrub.cli.list",
    "بروجيكتجروب_كلي_معلومات": "projectgrub.cli.info",
    "بروجيكتجروب_كلي_مين": "projectgrub.cli.main",
    "بروجيكتجروب_كلي_مينو_حالة": "projectgrub.cli.MenuState",
    "بروجيكتجروب_كلي_مينو_حالة_شغّل": "projectgrub.cli.MenuState.run",
    "بروجيكتجروب_كلي_مينو_حالة_شغّل_بريفليغت": "projectgrub.cli.MenuState.run_preflight",
    "بروجيكتجروب_كلي_مينو_حالة_شو_بانير": "projectgrub.cli.MenuState.show_banner",
    "بروجيكتجروب_كلي_مينو_حالة_شو_مين_مينو": "projectgrub.cli.MenuState.show_main_menu",
    "بروجيكتجروب_كلي_مينو_حالة_شو_ويلكوم": "projectgrub.cli.MenuState.show_welcome",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_ادفانسيد_ينستال": "projectgrub.cli.MenuState.handle_advanced_install",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_بروس_ثيميس": "projectgrub.cli.MenuState.handle_browse_themes",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_تشيك_وبداتيس": "projectgrub.cli.MenuState.handle_check_updates",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_ثيم_فاليداتيون": "projectgrub.cli.MenuState.handle_theme_validation",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_دياجنوستيكس": "projectgrub.cli.MenuState.handle_diagnostics",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_ريفريش": "projectgrub.cli.MenuState.handle_refresh",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_كونتريبوت": "projectgrub.cli.MenuState.handle_contribute",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_كويك_ينستال": "projectgrub.cli.MenuState.handle_quick_install",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_هيلب": "projectgrub.cli.MenuState.handle_help",
    "بروجيكتجروب_كلي_مينو_حالة_هاندل_ونينستال": "projectgrub.cli.MenuState.handle_uninstall",
    "بروجيكتجروب_وتيلس_اقرأ_جروب_إعداد": "projectgrub.utils.read_grub_config",
    "بروجيكتجروب_وتيلس_اكتب_جروب_إعداد": "projectgrub.utils.write_grub_config",
    "بروجيكتجروب_وتيلس_امسح_سكرين": "projectgrub.utils.clear_screen",
    "بروجيكتجروب_وتيلس_باوس": "projectgrub.utils.pause",
    "بروجيكتجروب_وتيلس_برينت_خطأ": "projectgrub.utils.print_error",
    "بروجيكتجروب_وتيلس_برينت_سوكسيس": "projectgrub.utils.print_success",
    "بروجيكتجروب_وتيلس_برينت_سيكتيون": "projectgrub.utils.print_section",
    "بروجيكتجروب_وتيلس_برينت_معلومات": "projectgrub.utils.print_info",
    "بروجيكتجروب_وتيلس_برينت_مينو_هيدير": "projectgrub.utils.print_menu_header",
    "بروجيكتجروب_وتيلس_برينت_هيدير": "projectgrub.utils.print_header",
    "بروجيكتجروب_وتيلس_برينت_وارنينج": "projectgrub.utils.print_warning",
    "بروجيكتجروب_وتيلس_ترونكات_نص": "projectgrub.utils.truncate_string",
    "بروجيكتجروب_وتيلس_تشيك_ديسك_سباك": "projectgrub.utils.check_disk_space",
    "بروجيكتجروب_وتيلس_جلب_تيرمينال_ويدث": "projectgrub.utils.get_terminal_width",
    "بروجيكتجروب_وتيلس_جلب_جروب_حدّث_كمد": "projectgrub.utils.get_grub_update_cmd",
    "بروجيكتجروب_وتيلس_جلب_جروب_دير": "projectgrub.utils.get_grub_dir",
    "بروجيكتجروب_وتيلس_جلب_ديريكتوري_حجم": "projectgrub.utils.get_directory_size",
    "بروجيكتجروب_وتيلس_جلب_ديسترو": "projectgrub.utils.get_distro",
    "بروجيكتجروب_وتيلس_جلب_كورينت_جروب_ثيم": "projectgrub.utils.get_current_grub_theme",
    "بروجيكتجروب_وتيلس_ساف_ينبوت": "projectgrub.utils.safe_input",
    "بروجيكتجروب_وتيلس_شغّل_كوماند": "projectgrub.utils.run_command",
    "بروجيكتجروب_وتيلس_فورمات_بايتات": "projectgrub.utils.format_bytes",
    "بروجيكتجروب_وتيلس_كونفيرم": "projectgrub.utils.confirm",
    "بروجيكتجروب_وتيلس_هل_روت": "projectgrub.utils.is_root",
    "بروجيكتجروب_وتيلس_ينسور_ديريكتوري": "projectgrub.utils.ensure_directory",
    "بروجيكتجروب_يكسيبتيونس_GRUB_إعداد_خطأ": "projectgrub.exceptions.GRUBConfigError",
    "بروجيكتجروب_يكسيبتيونس_بروجيكت_GRUB_خطأ": "projectgrub.exceptions.ProjectGRUBError",
    "بروجيكتجروب_يكسيبتيونس_بيرميسيون_خطأ": "projectgrub.exceptions.PermissionError",
    "بروجيكتجروب_يكسيبتيونس_ثيم_فاليداتيون_خطأ": "projectgrub.exceptions.ThemeValidationError",
    "بروجيكتجروب_يكسيبتيونس_ثيم_نوت_فاوند_خطأ": "projectgrub.exceptions.ThemeNotFoundError",
    "بروجيكتجروب_يكسيبتيونس_ديسك_سباك_خطأ": "projectgrub.exceptions.DiskSpaceError",
    "بروجيكتجروب_يكسيبتيونس_رولباك_خطأ": "projectgrub.exceptions.RollbackError",
    "بروجيكتجروب_يكسيبتيونس_سيستيم_تشيك_خطأ": "projectgrub.exceptions.SystemCheckError",
    "بروجيكتجروب_يكسيبتيونس_ونسوبورتيد_بلاتفورم_خطأ": "projectgrub.exceptions.UnsupportedPlatformError",
    "بروجيكتجروب_يكسيبتيونس_ونينستالاتيون_خطأ": "projectgrub.exceptions.UninstallationError",
    "بروجيكتجروب_يكسيبتيونس_ينستالاتيون_خطأ": "projectgrub.exceptions.InstallationError",
}

PROJECTGRUB_CONSTS = {
    "بروجيكتجروب_جروب_ينستالير_GRUB_ثيميس_DIR_ستاندارد": "projectgrub.grub_installer.GRUB_THEMES_DIR_STANDARD",
    "بروجيكتجروب_جروب_ينستالير_GRUB_ثيميس_DIR_فيدورا": "projectgrub.grub_installer.GRUB_THEMES_DIR_FEDORA",
    "بروجيكتجروب_جروب_ينستالير_باكوب_DIR_NAME": "projectgrub.grub_installer.BACKUP_DIR_NAME",
    "بروجيكتجروب_كلي_باكاج_NAME": "projectgrub.cli.PACKAGE_NAME",
    "بروجيكتجروب_كلي_بانير_ART": "projectgrub.cli.BANNER_ART",
    "بروجيكتجروب_كونستانتس_CLEAR_سكرين_CMD": "projectgrub.constants.CLEAR_SCREEN_CMD",
    "بروجيكتجروب_كونستانتس_ERROR_COLOR": "projectgrub.constants.ERROR_COLOR",
    "بروجيكتجروب_كونستانتس_GRUB_إعداد_FILE": "projectgrub.constants.GRUB_CONFIG_FILE",
    "بروجيكتجروب_كونستانتس_GRUB_ثيميس_DIR_ستاندارد": "projectgrub.constants.GRUB_THEMES_DIR_STANDARD",
    "بروجيكتجروب_كونستانتس_GRUB_ثيميس_DIR_فيدورا": "projectgrub.constants.GRUB_THEMES_DIR_FEDORA",
    "بروجيكتجروب_كونستانتس_GRUB_حدّث_CMD_ستاندارد": "projectgrub.constants.GRUB_UPDATE_CMD_STANDARD",
    "بروجيكتجروب_كونستانتس_GRUB_حدّث_CMD_فيدورا": "projectgrub.constants.GRUB_UPDATE_CMD_FEDORA",
    "بروجيكتجروب_كونستانتس_INFO_COLOR": "projectgrub.constants.INFO_COLOR",
    "بروجيكتجروب_كونستانتس_IS_LINUX": "projectgrub.constants.IS_LINUX",
    "بروجيكتجروب_كونستانتس_IS_MACOS": "projectgrub.constants.IS_MACOS",
    "بروجيكتجروب_كونستانتس_IS_نوافذ": "projectgrub.constants.IS_WINDOWS",
    "بروجيكتجروب_كونستانتس_MENU_WIDTH": "projectgrub.constants.MENU_WIDTH",
    "بروجيكتجروب_كونستانتس_MIN_DISK_SPACE_MB": "projectgrub.constants.MIN_DISK_SPACE_MB",
    "بروجيكتجروب_كونستانتس_باكاج_NAME": "projectgrub.constants.PACKAGE_NAME",
    "بروجيكتجروب_كونستانتس_باكاج_اوثور": "projectgrub.constants.PACKAGE_AUTHOR",
    "بروجيكتجروب_كونستانتس_باكاج_فيرسيون": "projectgrub.constants.PACKAGE_VERSION",
    "بروجيكتجروب_كونستانتس_باكوب_DIR_NAME": "projectgrub.constants.BACKUP_DIR_NAME",
    "بروجيكتجروب_كونستانتس_بانير": "projectgrub.constants.BANNER",
    "بروجيكتجروب_كونستانتس_بانير_ART": "projectgrub.constants.BANNER_ART",
    "بروجيكتجروب_كونستانتس_بوردير_COLOR": "projectgrub.constants.BORDER_COLOR",
    "بروجيكتجروب_كونستانتس_تيرمينال_WIDTH_MAX": "projectgrub.constants.TERMINAL_WIDTH_MAX",
    "بروجيكتجروب_كونستانتس_تيرمينال_WIDTH_افتراضي": "projectgrub.constants.TERMINAL_WIDTH_DEFAULT",
    "بروجيكتجروب_كونستانتس_سوكسيس_COLOR": "projectgrub.constants.SUCCESS_COLOR",
    "بروجيكتجروب_كونستانتس_هيدير_COLOR": "projectgrub.constants.HEADER_COLOR",
    "بروجيكتجروب_كونستانتس_وارنينج_COLOR": "projectgrub.constants.WARNING_COLOR",
    "بروجيكتجروب_وتيلس_CLEAR_سكرين_CMD": "projectgrub.utils.CLEAR_SCREEN_CMD",
    "بروجيكتجروب_وتيلس_ERROR_COLOR": "projectgrub.utils.ERROR_COLOR",
    "بروجيكتجروب_وتيلس_INFO_COLOR": "projectgrub.utils.INFO_COLOR",
    "بروجيكتجروب_وتيلس_تيرمينال_WIDTH_MAX": "projectgrub.utils.TERMINAL_WIDTH_MAX",
    "بروجيكتجروب_وتيلس_تيرمينال_WIDTH_افتراضي": "projectgrub.utils.TERMINAL_WIDTH_DEFAULT",
    "بروجيكتجروب_وتيلس_سوكسيس_COLOR": "projectgrub.utils.SUCCESS_COLOR",
    "بروجيكتجروب_وتيلس_وارنينج_COLOR": "projectgrub.utils.WARNING_COLOR",
}

IMPORT_MODULES = ['projectgrub', 'projectgrub.cli', 'projectgrub.constants', 'projectgrub.exceptions', 'projectgrub.grub_installer', 'projectgrub.preflight', 'projectgrub.theme_manager', 'projectgrub.utils', 'projectgrub.validators']
IMPORT_CHECK = r"(?<![\w.])(?:projectgrub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROJECTGRUB_HELP = [
    "# projectgrub - مكتبة projectgrub للغة APL",
]

_PROJECTGRUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _projectgrub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROJECTGRUB_CONSTS:
        return PROJECTGRUB_CONSTS[word]
    if word in PROJECTGRUB_FUNCS:
        return PROJECTGRUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROJECTGRUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROJECTGRUB_TOKEN.sub(_projectgrub_replace, text)
