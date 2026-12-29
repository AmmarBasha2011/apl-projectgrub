Last updated: 2026-12-08

# مكتبة projectgrub للغة APL

مكتبة projectgrub للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `projectgrub`.

## التثبيت

```
عمار مكتبة تحميل projectgrub
```

أو من داخل مشروعك:

```apl
استورد projectgrub
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `projectgrub`، فلازم تكون متسطبة:

```
pip install projectgrub
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 111، الثوابت: 37).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروجيكتجروب_بريفليغت_بريفليغت_ريبورت` | `projectgrub.preflight.PreflightReport` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_بلاتفورم` | `projectgrub.preflight.check_platform` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_ثيميس_ديريكتوري_وريتابل` | `projectgrub.preflight.check_themes_directory_writable` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_جروب_إعداد_ريدابل` | `projectgrub.preflight.check_grub_config_readable` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_جروب_إعداد_وريتابل` | `projectgrub.preflight.check_grub_config_writable` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_جروب_حدّث_كوماند` | `projectgrub.preflight.check_grub_update_command` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_جروب_ديريكتوري` | `projectgrub.preflight.check_grub_directory` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_جروب_ينستاليد` | `projectgrub.preflight.check_grub_installed` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_ديسترو_كومباتيبيليتي` | `projectgrub.preflight.check_distro_compatibility` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_ديسك_سباك_افيلابل` | `projectgrub.preflight.check_disk_space_available` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_روت` | `projectgrub.preflight.check_root` | دالة |
| `بروجيكتجروب_بريفليغت_تشيك_نتيجة` | `projectgrub.preflight.CheckResult` | دالة |
| `بروجيكتجروب_بريفليغت_شغّل_كل_تشيكس` | `projectgrub.preflight.run_all_checks` | دالة |
| `بروجيكتجروب_بريفليغت_فاليدات_بريريكويسيتيس` | `projectgrub.preflight.validate_prerequisites` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم` | `projectgrub.theme_manager.Theme` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_إلى_قاموس` | `projectgrub.theme_manager.Theme.to_dict` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون` | `projectgrub.theme_manager.ThemeResolution` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون_ديسبلي_اسم` | `projectgrub.theme_manager.ThemeResolution.display_name` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ريسولوتيون_فروم_نص` | `projectgrub.theme_manager.ThemeResolution.from_string` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون` | `projectgrub.theme_manager.ThemeCollection` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_حسب_اسم` | `projectgrub.theme_manager.ThemeCollection.get_by_name` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_حسب_ريسولوتيون` | `projectgrub.theme_manager.ThemeCollection.get_by_resolution` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_كوليكتيون_جلب_فاليد` | `projectgrub.theme_manager.ThemeCollection.get_valid` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير` | `projectgrub.theme_manager.ThemeManager` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_افيلابل_ريسولوتيونس` | `projectgrub.theme_manager.ThemeManager.get_available_resolutions` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_ثيم` | `projectgrub.theme_manager.ThemeManager.get_theme` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_جلب_ثيميس` | `projectgrub.theme_manager.ThemeManager.get_themes` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_ديسكوفير_ثيميس` | `projectgrub.theme_manager.ThemeManager.discover_themes` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_ريفريش` | `projectgrub.theme_manager.ThemeManager.refresh` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_ثيم_ماناجير_سيرتش_ثيميس` | `projectgrub.theme_manager.ThemeManager.search_themes` | دالة |
| `بروجيكتجروب_ثيم_ماناجير_جلب_ثيم_ماناجير` | `projectgrub.theme_manager.get_theme_manager` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير` | `projectgrub.grub_installer.GRUBInstaller` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_جلب_ثيميس_دير` | `projectgrub.grub_installer.GRUBInstaller.get_themes_dir` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_جلب_ينستاليد_ثيم_اسم` | `projectgrub.grub_installer.GRUBInstaller.get_installed_theme_name` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_رولباك` | `projectgrub.grub_installer.GRUBInstaller.rollback` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_فيريفي_ينستالاتيون` | `projectgrub.grub_installer.GRUBInstaller.verify_installation` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_هل_ثيم_ينستاليد` | `projectgrub.grub_installer.GRUBInstaller.is_theme_installed` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_هل_ريدي` | `projectgrub.grub_installer.GRUBInstaller.is_ready` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_ونينستال` | `projectgrub.grub_installer.GRUBInstaller.uninstall` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ينستالير_ينستال` | `projectgrub.grub_installer.GRUBInstaller.install` | دالة |
| `بروجيكتجروب_جروب_ينستالير_جلب_ينستالير` | `projectgrub.grub_installer.get_installer` | دالة |
| `بروجيكتجروب_جروب_ينستالير_ونينستالاتيون_نتيجة` | `projectgrub.grub_installer.UninstallationResult` | دالة |
| `بروجيكتجروب_جروب_ينستالير_ينستالاتيون_نتيجة` | `projectgrub.grub_installer.InstallationResult` | دالة |
| `بروجيكتجروب_فاليداتورس_تشيك_ثيم_اسيتس` | `projectgrub.validators.check_theme_assets` | دالة |
| `بروجيكتجروب_فاليداتورس_جلب_ثيم_ميتاداتا` | `projectgrub.validators.get_theme_metadata` | دالة |
| `بروجيكتجروب_فاليداتورس_جلب_ريسولوتيون_فروم_مسار` | `projectgrub.validators.get_resolution_from_path` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليدات_ثيم_اسم` | `projectgrub.validators.validate_theme_name` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليدات_ثيم_تكست` | `projectgrub.validators.validate_theme_txt` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليدات_ثيم_ستروكتور` | `projectgrub.validators.validate_theme_structure` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليدات_ريسولوتيون_اسم` | `projectgrub.validators.validate_resolution_name` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليداتيون_نتيجة` | `projectgrub.validators.ValidationResult` | دالة |
| `بروجيكتجروب_فاليداتورس_فاليداتيون_يسوي` | `projectgrub.validators.ValidationIssue` | دالة |
| `بروجيكتجروب_كلي_بدء` | `projectgrub.cli.start` | دالة |
| `بروجيكتجروب_كلي_تشيك` | `projectgrub.cli.check` | دالة |
| `بروجيكتجروب_كلي_حدّث` | `projectgrub.cli.update` | دالة |
| `بروجيكتجروب_كلي_فيرسيون` | `projectgrub.cli.version` | دالة |
| `بروجيكتجروب_كلي_قائمة` | `projectgrub.cli.list` | دالة |
| `بروجيكتجروب_كلي_معلومات` | `projectgrub.cli.info` | دالة |
| `بروجيكتجروب_كلي_مين` | `projectgrub.cli.main` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة` | `projectgrub.cli.MenuState` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_شغّل` | `projectgrub.cli.MenuState.run` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_شغّل_بريفليغت` | `projectgrub.cli.MenuState.run_preflight` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_شو_بانير` | `projectgrub.cli.MenuState.show_banner` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_شو_مين_مينو` | `projectgrub.cli.MenuState.show_main_menu` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_شو_ويلكوم` | `projectgrub.cli.MenuState.show_welcome` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_ادفانسيد_ينستال` | `projectgrub.cli.MenuState.handle_advanced_install` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_بروس_ثيميس` | `projectgrub.cli.MenuState.handle_browse_themes` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_تشيك_وبداتيس` | `projectgrub.cli.MenuState.handle_check_updates` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_ثيم_فاليداتيون` | `projectgrub.cli.MenuState.handle_theme_validation` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_دياجنوستيكس` | `projectgrub.cli.MenuState.handle_diagnostics` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_ريفريش` | `projectgrub.cli.MenuState.handle_refresh` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_كونتريبوت` | `projectgrub.cli.MenuState.handle_contribute` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_كويك_ينستال` | `projectgrub.cli.MenuState.handle_quick_install` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_هيلب` | `projectgrub.cli.MenuState.handle_help` | دالة |
| `بروجيكتجروب_كلي_مينو_حالة_هاندل_ونينستال` | `projectgrub.cli.MenuState.handle_uninstall` | دالة |
| `بروجيكتجروب_وتيلس_اقرأ_جروب_إعداد` | `projectgrub.utils.read_grub_config` | دالة |
| `بروجيكتجروب_وتيلس_اكتب_جروب_إعداد` | `projectgrub.utils.write_grub_config` | دالة |
| `بروجيكتجروب_وتيلس_امسح_سكرين` | `projectgrub.utils.clear_screen` | دالة |
| `بروجيكتجروب_وتيلس_باوس` | `projectgrub.utils.pause` | دالة |
| `بروجيكتجروب_وتيلس_برينت_خطأ` | `projectgrub.utils.print_error` | دالة |
| `بروجيكتجروب_وتيلس_برينت_سوكسيس` | `projectgrub.utils.print_success` | دالة |
| `بروجيكتجروب_وتيلس_برينت_سيكتيون` | `projectgrub.utils.print_section` | دالة |
| `بروجيكتجروب_وتيلس_برينت_معلومات` | `projectgrub.utils.print_info` | دالة |
| `بروجيكتجروب_وتيلس_برينت_مينو_هيدير` | `projectgrub.utils.print_menu_header` | دالة |
| `بروجيكتجروب_وتيلس_برينت_هيدير` | `projectgrub.utils.print_header` | دالة |
| `بروجيكتجروب_وتيلس_برينت_وارنينج` | `projectgrub.utils.print_warning` | دالة |
| `بروجيكتجروب_وتيلس_ترونكات_نص` | `projectgrub.utils.truncate_string` | دالة |
| `بروجيكتجروب_وتيلس_تشيك_ديسك_سباك` | `projectgrub.utils.check_disk_space` | دالة |
| `بروجيكتجروب_وتيلس_جلب_تيرمينال_ويدث` | `projectgrub.utils.get_terminal_width` | دالة |
| `بروجيكتجروب_وتيلس_جلب_جروب_حدّث_كمد` | `projectgrub.utils.get_grub_update_cmd` | دالة |
| `بروجيكتجروب_وتيلس_جلب_جروب_دير` | `projectgrub.utils.get_grub_dir` | دالة |
| `بروجيكتجروب_وتيلس_جلب_ديريكتوري_حجم` | `projectgrub.utils.get_directory_size` | دالة |
| `بروجيكتجروب_وتيلس_جلب_ديسترو` | `projectgrub.utils.get_distro` | دالة |
| `بروجيكتجروب_وتيلس_جلب_كورينت_جروب_ثيم` | `projectgrub.utils.get_current_grub_theme` | دالة |
| `بروجيكتجروب_وتيلس_ساف_ينبوت` | `projectgrub.utils.safe_input` | دالة |
| `بروجيكتجروب_وتيلس_شغّل_كوماند` | `projectgrub.utils.run_command` | دالة |
| `بروجيكتجروب_وتيلس_فورمات_بايتات` | `projectgrub.utils.format_bytes` | دالة |
| `بروجيكتجروب_وتيلس_كونفيرم` | `projectgrub.utils.confirm` | دالة |
| `بروجيكتجروب_وتيلس_هل_روت` | `projectgrub.utils.is_root` | دالة |
| `بروجيكتجروب_وتيلس_ينسور_ديريكتوري` | `projectgrub.utils.ensure_directory` | دالة |
| `بروجيكتجروب_يكسيبتيونس_GRUB_إعداد_خطأ` | `projectgrub.exceptions.GRUBConfigError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_بروجيكت_GRUB_خطأ` | `projectgrub.exceptions.ProjectGRUBError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_بيرميسيون_خطأ` | `projectgrub.exceptions.PermissionError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ثيم_فاليداتيون_خطأ` | `projectgrub.exceptions.ThemeValidationError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ثيم_نوت_فاوند_خطأ` | `projectgrub.exceptions.ThemeNotFoundError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ديسك_سباك_خطأ` | `projectgrub.exceptions.DiskSpaceError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_رولباك_خطأ` | `projectgrub.exceptions.RollbackError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_سيستيم_تشيك_خطأ` | `projectgrub.exceptions.SystemCheckError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ونسوبورتيد_بلاتفورم_خطأ` | `projectgrub.exceptions.UnsupportedPlatformError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ونينستالاتيون_خطأ` | `projectgrub.exceptions.UninstallationError` | دالة |
| `بروجيكتجروب_يكسيبتيونس_ينستالاتيون_خطأ` | `projectgrub.exceptions.InstallationError` | دالة |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ثيميس_DIR_ستاندارد` | `projectgrub.grub_installer.GRUB_THEMES_DIR_STANDARD` | ثابت |
| `بروجيكتجروب_جروب_ينستالير_GRUB_ثيميس_DIR_فيدورا` | `projectgrub.grub_installer.GRUB_THEMES_DIR_FEDORA` | ثابت |
| `بروجيكتجروب_جروب_ينستالير_باكوب_DIR_NAME` | `projectgrub.grub_installer.BACKUP_DIR_NAME` | ثابت |
| `بروجيكتجروب_كلي_باكاج_NAME` | `projectgrub.cli.PACKAGE_NAME` | ثابت |
| `بروجيكتجروب_كلي_بانير_ART` | `projectgrub.cli.BANNER_ART` | ثابت |
| `بروجيكتجروب_كونستانتس_CLEAR_سكرين_CMD` | `projectgrub.constants.CLEAR_SCREEN_CMD` | ثابت |
| `بروجيكتجروب_كونستانتس_ERROR_COLOR` | `projectgrub.constants.ERROR_COLOR` | ثابت |
| `بروجيكتجروب_كونستانتس_GRUB_إعداد_FILE` | `projectgrub.constants.GRUB_CONFIG_FILE` | ثابت |
| `بروجيكتجروب_كونستانتس_GRUB_ثيميس_DIR_ستاندارد` | `projectgrub.constants.GRUB_THEMES_DIR_STANDARD` | ثابت |
| `بروجيكتجروب_كونستانتس_GRUB_ثيميس_DIR_فيدورا` | `projectgrub.constants.GRUB_THEMES_DIR_FEDORA` | ثابت |
| `بروجيكتجروب_كونستانتس_GRUB_حدّث_CMD_ستاندارد` | `projectgrub.constants.GRUB_UPDATE_CMD_STANDARD` | ثابت |
| `بروجيكتجروب_كونستانتس_GRUB_حدّث_CMD_فيدورا` | `projectgrub.constants.GRUB_UPDATE_CMD_FEDORA` | ثابت |
| `بروجيكتجروب_كونستانتس_INFO_COLOR` | `projectgrub.constants.INFO_COLOR` | ثابت |
| `بروجيكتجروب_كونستانتس_IS_LINUX` | `projectgrub.constants.IS_LINUX` | ثابت |
| `بروجيكتجروب_كونستانتس_IS_MACOS` | `projectgrub.constants.IS_MACOS` | ثابت |
| `بروجيكتجروب_كونستانتس_IS_نوافذ` | `projectgrub.constants.IS_WINDOWS` | ثابت |
| `بروجيكتجروب_كونستانتس_MENU_WIDTH` | `projectgrub.constants.MENU_WIDTH` | ثابت |
| `بروجيكتجروب_كونستانتس_MIN_DISK_SPACE_MB` | `projectgrub.constants.MIN_DISK_SPACE_MB` | ثابت |
| `بروجيكتجروب_كونستانتس_باكاج_NAME` | `projectgrub.constants.PACKAGE_NAME` | ثابت |
| `بروجيكتجروب_كونستانتس_باكاج_اوثور` | `projectgrub.constants.PACKAGE_AUTHOR` | ثابت |
| `بروجيكتجروب_كونستانتس_باكاج_فيرسيون` | `projectgrub.constants.PACKAGE_VERSION` | ثابت |
| `بروجيكتجروب_كونستانتس_باكوب_DIR_NAME` | `projectgrub.constants.BACKUP_DIR_NAME` | ثابت |
| `بروجيكتجروب_كونستانتس_بانير` | `projectgrub.constants.BANNER` | ثابت |
| `بروجيكتجروب_كونستانتس_بانير_ART` | `projectgrub.constants.BANNER_ART` | ثابت |
| `بروجيكتجروب_كونستانتس_بوردير_COLOR` | `projectgrub.constants.BORDER_COLOR` | ثابت |
| `بروجيكتجروب_كونستانتس_تيرمينال_WIDTH_MAX` | `projectgrub.constants.TERMINAL_WIDTH_MAX` | ثابت |
| `بروجيكتجروب_كونستانتس_تيرمينال_WIDTH_افتراضي` | `projectgrub.constants.TERMINAL_WIDTH_DEFAULT` | ثابت |
| `بروجيكتجروب_كونستانتس_سوكسيس_COLOR` | `projectgrub.constants.SUCCESS_COLOR` | ثابت |
| `بروجيكتجروب_كونستانتس_هيدير_COLOR` | `projectgrub.constants.HEADER_COLOR` | ثابت |
| `بروجيكتجروب_كونستانتس_وارنينج_COLOR` | `projectgrub.constants.WARNING_COLOR` | ثابت |
| `بروجيكتجروب_وتيلس_CLEAR_سكرين_CMD` | `projectgrub.utils.CLEAR_SCREEN_CMD` | ثابت |
| `بروجيكتجروب_وتيلس_ERROR_COLOR` | `projectgrub.utils.ERROR_COLOR` | ثابت |
| `بروجيكتجروب_وتيلس_INFO_COLOR` | `projectgrub.utils.INFO_COLOR` | ثابت |
| `بروجيكتجروب_وتيلس_تيرمينال_WIDTH_MAX` | `projectgrub.utils.TERMINAL_WIDTH_MAX` | ثابت |
| `بروجيكتجروب_وتيلس_تيرمينال_WIDTH_افتراضي` | `projectgrub.utils.TERMINAL_WIDTH_DEFAULT` | ثابت |
| `بروجيكتجروب_وتيلس_سوكسيس_COLOR` | `projectgrub.utils.SUCCESS_COLOR` | ثابت |
| `بروجيكتجروب_وتيلس_وارنينج_COLOR` | `projectgrub.utils.WARNING_COLOR` | ثابت |
