"""مولّد تلقائياً — مكتبة gitlint_core لـ APL.

مكتبة gitlint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitlint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITLINT_CORE_FUNCS = {
    "جيتلينت_إعداد_رول_كوليكتيون": "gitlint.config.RuleCollection",
    "جيتلينت_إعداد_رول_كوليكتيون_أضف_رول": "gitlint.config.RuleCollection.add_rule",
    "جيتلينت_إعداد_رول_كوليكتيون_أضف_روليس": "gitlint.config.RuleCollection.add_rules",
    "جيتلينت_إعداد_رول_كوليكتيون_احذف_روليس_حسب_اتر": "gitlint.config.RuleCollection.delete_rules_by_attr",
    "جيتلينت_إعداد_رول_كوليكتيون_جد_رول": "gitlint.config.RuleCollection.find_rule",
    "جيتلينت_إعداد_لينت_إعداد": "gitlint.config.LintConfig",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير": "gitlint.config.LintConfigBuilder",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_بويلد": "gitlint.config.LintConfigBuilder.build",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_إعداد_فروم_كوميت": "gitlint.config.LintConfigBuilder.set_config_from_commit",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_إعداد_فروم_نص_قائمة": "gitlint.config.LintConfigBuilder.set_config_from_string_list",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_خيار": "gitlint.config.LintConfigBuilder.set_option",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_فروم_إعداد_ملف": "gitlint.config.LintConfigBuilder.set_from_config_file",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_كلون": "gitlint.config.LintConfigBuilder.clone",
    "جيتلينت_إعداد_لينت_إعداد_جلب_رول_خيار": "gitlint.config.LintConfig.get_rule_option",
    "جيتلينت_إعداد_لينت_إعداد_جينيراتور": "gitlint.config.LintConfigGenerator",
    "جيتلينت_إعداد_لينت_إعداد_جينيراتور_جينيرات_إعداد": "gitlint.config.LintConfigGenerator.generate_config",
    "جيتلينت_إعداد_لينت_إعداد_خطأ": "gitlint.config.LintConfigError",
    "جيتلينت_إعداد_لينت_إعداد_ضبط_جينيرال_خيار": "gitlint.config.LintConfig.set_general_option",
    "جيتلينت_إعداد_لينت_إعداد_ضبط_رول_خيار": "gitlint.config.LintConfig.set_rule_option",
    "جيتلينت_إعداد_هاندل_خيار_خطأ": "gitlint.config.handle_option_error",
    "جيتلينت_استثناء_جيتلينت_خطأ": "gitlint.exception.GitlintError",
    "جيتلينت_جيت_جيت_تشانجيد_ملف_إحصاءات": "gitlint.git.GitChangedFileStats",
    "جيتلينت_جيت_جيت_فيرسيون": "gitlint.git.git_version",
    "جيتلينت_جيت_جيت_كوميت": "gitlint.git.GitCommit",
    "جيتلينت_جيت_جيت_كوميت_ميساج": "gitlint.git.GitCommitMessage",
    "جيتلينت_جيت_جيت_كوميت_ميساج_فروم_فول_ميساج": "gitlint.git.GitCommitMessage.from_full_message",
    "جيتلينت_جيت_جيت_كومينتشار": "gitlint.git.git_commentchar",
    "جيتلينت_جيت_جيت_كونتيكست": "gitlint.git.GitContext",
    "جيتلينت_جيت_جيت_كونتيكست_خطأ": "gitlint.git.GitContextError",
    "جيتلينت_جيت_جيت_كونتيكست_فروم_ستاجيد_كوميت": "gitlint.git.GitContext.from_staged_commit",
    "جيتلينت_جيت_جيت_كونتيكست_فروم_كوميت_مسج": "gitlint.git.GitContext.from_commit_msg",
    "جيتلينت_جيت_جيت_كونتيكست_فروم_لوكال_ريبوسيتوري": "gitlint.git.GitContext.from_local_repository",
    "جيتلينت_جيت_جيت_نوت_ينستاليد_خطأ": "gitlint.git.GitNotInstalledError",
    "جيتلينت_جيت_جيت_هوكس_دير": "gitlint.git.git_hooks_dir",
    "جيتلينت_جيت_جيت_يكسيت_كود_خطأ": "gitlint.git.GitExitCodeError",
    "جيتلينت_جيت_ستاجيد_لوكال_جيت_كوميت": "gitlint.git.StagedLocalGitCommit",
    "جيتلينت_جيت_لوكال_جيت_كوميت": "gitlint.git.LocalGitCommit",
    "جيتلينت_خيارات_الو_لاشيء": "gitlint.options.allow_none",
    "جيتلينت_خيارات_رول_خيار": "gitlint.options.RuleOption",
    "جيتلينت_خيارات_رول_خيار_خطأ": "gitlint.options.RuleOptionError",
    "جيتلينت_خيارات_رول_خيار_ضبط": "gitlint.options.RuleOption.set",
    "جيتلينت_خيارات_ريجيكس_خيار": "gitlint.options.RegexOption",
    "جيتلينت_خيارات_ريجيكس_خيار_ضبط": "gitlint.options.RegexOption.set",
    "جيتلينت_خيارات_صحيح_خيار": "gitlint.options.IntOption",
    "جيتلينت_خيارات_صحيح_خيار_ضبط": "gitlint.options.IntOption.set",
    "جيتلينت_خيارات_قائمة_خيار": "gitlint.options.ListOption",
    "جيتلينت_خيارات_قائمة_خيار_ضبط": "gitlint.options.ListOption.set",
    "جيتلينت_خيارات_مسار_خيار": "gitlint.options.PathOption",
    "جيتلينت_خيارات_مسار_خيار_ضبط": "gitlint.options.PathOption.set",
    "جيتلينت_خيارات_منطقي_خيار": "gitlint.options.BoolOption",
    "جيتلينت_خيارات_منطقي_خيار_ضبط": "gitlint.options.BoolOption.set",
    "جيتلينت_خيارات_نص_خيار": "gitlint.options.StrOption",
    "جيتلينت_خيارات_نص_خيار_ضبط": "gitlint.options.StrOption.set",
    "جيتلينت_ديبريكاتيون_ديبريكاتيون": "gitlint.deprecation.Deprecation",
    "جيتلينت_ديبريكاتيون_ديبريكاتيون_جلب_ريجيكس_ميثود": "gitlint.deprecation.Deprecation.get_regex_method",
    "جيتلينت_ديسبلي_ديسبلي": "gitlint.display.Display",
    "جيتلينت_ديسبلي_ديسبلي_ف": "gitlint.display.Display.v",
    "جيتلينت_ديسبلي_ديسبلي_ف_2": "gitlint.display.Display.vv",
    "جيتلينت_ديسبلي_ديسبلي_ف_3": "gitlint.display.Display.vvv",
    "جيتلينت_ديسبلي_ديسبلي_ي": "gitlint.display.Display.e",
    "جيتلينت_ديسبلي_ديسبلي_ي_2": "gitlint.display.Display.ee",
    "جيتلينت_ديسبلي_ديسبلي_ي_3": "gitlint.display.Display.eee",
    "جيتلينت_ذاكرة_مؤقتة_بروبيرتي_ذاكرة_مؤقتة": "gitlint.cache.PropertyCache",
    "جيتلينت_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "gitlint.cache.cache",
    "جيتلينت_رول_فيندير_اسيرت_فاليد_رول_كلاس": "gitlint.rule_finder.assert_valid_rule_class",
    "جيتلينت_رول_فيندير_جد_رول_كلاسيس": "gitlint.rule_finder.find_rule_classes",
    "جيتلينت_روليس_أقصى_سطر_طول": "gitlint.rules.MaxLineLength",
    "جيتلينت_روليس_أقصى_سطر_طول_فاليدات": "gitlint.rules.MaxLineLength.validate",
    "جيتلينت_روليس_اوثور_فاليد_يميل": "gitlint.rules.AuthorValidEmail",
    "جيتلينت_روليس_اوثور_فاليد_يميل_فاليدات": "gitlint.rules.AuthorValidEmail.validate",
    "جيتلينت_روليس_بودي_أدنى_طول": "gitlint.rules.BodyMinLength",
    "جيتلينت_روليس_بودي_أدنى_طول_فاليدات": "gitlint.rules.BodyMinLength.validate",
    "جيتلينت_روليس_بودي_أقصى_سطر_طول": "gitlint.rules.BodyMaxLineLength",
    "جيتلينت_روليس_بودي_أول_سطر_يمبتي": "gitlint.rules.BodyFirstLineEmpty",
    "جيتلينت_روليس_بودي_أول_سطر_يمبتي_فاليدات": "gitlint.rules.BodyFirstLineEmpty.validate",
    "جيتلينت_روليس_بودي_تريلينج_وهيتيسباك": "gitlint.rules.BodyTrailingWhitespace",
    "جيتلينت_روليس_بودي_تشانجيد_ملف_مينتيون": "gitlint.rules.BodyChangedFileMention",
    "جيتلينت_روليس_بودي_تشانجيد_ملف_مينتيون_فاليدات": "gitlint.rules.BodyChangedFileMention.validate",
    "جيتلينت_روليس_بودي_ريجيكس_مطابقات": "gitlint.rules.BodyRegexMatches",
    "جيتلينت_روليس_بودي_ريجيكس_مطابقات_فاليدات": "gitlint.rules.BodyRegexMatches.validate",
    "جيتلينت_روليس_بودي_ميسينج": "gitlint.rules.BodyMissing",
    "جيتلينت_روليس_بودي_ميسينج_فاليدات": "gitlint.rules.BodyMissing.validate",
    "جيتلينت_روليس_بودي_هارد_تاب": "gitlint.rules.BodyHardTab",
    "جيتلينت_روليس_تريلينج_وهيت_سباك": "gitlint.rules.TrailingWhiteSpace",
    "جيتلينت_روليس_تريلينج_وهيت_سباك_فاليدات": "gitlint.rules.TrailingWhiteSpace.validate",
    "جيتلينت_روليس_تيتل_أدنى_طول": "gitlint.rules.TitleMinLength",
    "جيتلينت_روليس_تيتل_أدنى_طول_فاليدات": "gitlint.rules.TitleMinLength.validate",
    "جيتلينت_روليس_تيتل_أقصى_طول": "gitlint.rules.TitleMaxLength",
    "جيتلينت_روليس_تيتل_تريلينج_بونكتواتيون": "gitlint.rules.TitleTrailingPunctuation",
    "جيتلينت_روليس_تيتل_تريلينج_بونكتواتيون_فاليدات": "gitlint.rules.TitleTrailingPunctuation.validate",
    "جيتلينت_روليس_تيتل_تريلينج_وهيتيسباك": "gitlint.rules.TitleTrailingWhitespace",
    "جيتلينت_روليس_تيتل_ريجيكس_مطابقات": "gitlint.rules.TitleRegexMatches",
    "جيتلينت_روليس_تيتل_ريجيكس_مطابقات_فاليدات": "gitlint.rules.TitleRegexMatches.validate",
    "جيتلينت_روليس_تيتل_ليدينج_وهيتيسباك": "gitlint.rules.TitleLeadingWhitespace",
    "جيتلينت_روليس_تيتل_موست_نوت_يحتوي_كلمة": "gitlint.rules.TitleMustNotContainWord",
    "جيتلينت_روليس_تيتل_هارد_تاب": "gitlint.rules.TitleHardTab",
    "جيتلينت_روليس_رول": "gitlint.rules.Rule",
    "جيتلينت_روليس_رول_فيولاتيون": "gitlint.rules.RuleViolation",
    "جيتلينت_روليس_سطر_رول": "gitlint.rules.LineRule",
    "جيتلينت_روليس_سطر_رول_تارجيت": "gitlint.rules.LineRuleTarget",
    "جيتلينت_روليس_سطر_موست_نوت_يحتوي_كلمة": "gitlint.rules.LineMustNotContainWord",
    "جيتلينت_روليس_سطر_موست_نوت_يحتوي_كلمة_فاليدات": "gitlint.rules.LineMustNotContainWord.validate",
    "جيتلينت_روليس_كوميت_رول": "gitlint.rules.CommitRule",
    "جيتلينت_روليس_كوميت_ميساج_بودي": "gitlint.rules.CommitMessageBody",
    "جيتلينت_روليس_كوميت_ميساج_تيتل": "gitlint.rules.CommitMessageTitle",
    "جيتلينت_روليس_كونفيجوراتيون_رول": "gitlint.rules.ConfigurationRule",
    "جيتلينت_روليس_ليدينج_وهيت_سباك": "gitlint.rules.LeadingWhiteSpace",
    "جيتلينت_روليس_ليدينج_وهيت_سباك_فاليدات": "gitlint.rules.LeadingWhiteSpace.validate",
    "جيتلينت_روليس_هارد_تاب": "gitlint.rules.HardTab",
    "جيتلينت_روليس_هارد_تاب_فاليدات": "gitlint.rules.HardTab.validate",
    "جيتلينت_روليس_وسير_رول_خطأ": "gitlint.rules.UserRuleError",
    "جيتلينت_روليس_يجنور_بودي_أسطر": "gitlint.rules.IgnoreBodyLines",
    "جيتلينت_روليس_يجنور_بودي_أسطر_ابلي": "gitlint.rules.IgnoreBodyLines.apply",
    "جيتلينت_روليس_يجنور_حسب_اوثور_اسم": "gitlint.rules.IgnoreByAuthorName",
    "جيتلينت_روليس_يجنور_حسب_اوثور_اسم_ابلي": "gitlint.rules.IgnoreByAuthorName.apply",
    "جيتلينت_روليس_يجنور_حسب_بودي": "gitlint.rules.IgnoreByBody",
    "جيتلينت_روليس_يجنور_حسب_بودي_ابلي": "gitlint.rules.IgnoreByBody.apply",
    "جيتلينت_روليس_يجنور_حسب_تيتل": "gitlint.rules.IgnoreByTitle",
    "جيتلينت_روليس_يجنور_حسب_تيتل_ابلي": "gitlint.rules.IgnoreByTitle.apply",
    "جيتلينت_شيل_جيت": "gitlint.shell.git",
    "جيتلينت_شيل_خطأ_ريتورن_كود": "gitlint.shell.ErrorReturnCode",
    "جيتلينت_شيل_ش_نتيجة": "gitlint.shell.ShResult",
    "جيتلينت_شيل_شيل": "gitlint.shell.shell",
    "جيتلينت_شيل_كوماند_نوت_فاوند": "gitlint.shell.CommandNotFound",
    "جيتلينت_كلي_بويلد_إعداد": "gitlint.cli.build_config",
    "جيتلينت_كلي_بويلد_جيت_كونتيكست": "gitlint.cli.build_git_context",
    "جيتلينت_كلي_جلب_ستدين_بيانات": "gitlint.cli.get_stdin_data",
    "جيتلينت_كلي_جيت_لينت_وساج_خطأ": "gitlint.cli.GitLintUsageError",
    "جيتلينت_كلي_سجل_سيستيم_معلومات": "gitlint.cli.log_system_info",
    "جيتلينت_كلي_سيتوب_تسجيل": "gitlint.cli.setup_logging",
    "جيتلينت_كلي_كونتيكست_وبج": "gitlint.cli.ContextObj",
    "جيتلينت_كلي_هاندل_جيتلينت_خطأ": "gitlint.cli.handle_gitlint_error",
    "جيتلينت_كونتريب_روليس_اوثورس_كوميت_الويد_اوثورس": "gitlint.contrib.rules.authors_commit.AllowedAuthors",
    "جيتلينت_كونتريب_روليس_اوثورس_كوميت_الويد_اوثورس_فاليدات": "gitlint.contrib.rules.authors_commit.AllowedAuthors.validate",
    "جيتلينت_كونتريب_روليس_ديسالو_كلينوب_كوميتس_ديسالو_كلينوب_كوميتس": "gitlint.contrib.rules.disallow_cleanup_commits.DisallowCleanupCommits",
    "جيتلينت_كونتريب_روليس_ديسالو_كلينوب_كوميتس_ديسالو_كلينوب_كوميتس_فاليدات": "gitlint.contrib.rules.disallow_cleanup_commits.DisallowCleanupCommits.validate",
    "جيتلينت_كونتريب_روليس_سيجنيدوف_حسب_سيجنيد_وف_حسب": "gitlint.contrib.rules.signedoff_by.SignedOffBy",
    "جيتلينت_كونتريب_روليس_سيجنيدوف_حسب_سيجنيد_وف_حسب_فاليدات": "gitlint.contrib.rules.signedoff_by.SignedOffBy.validate",
    "جيتلينت_كونتريب_روليس_كونفينتيونال_كوميت_كونفينتيونال_كوميت": "gitlint.contrib.rules.conventional_commit.ConventionalCommit",
    "جيتلينت_كونتريب_روليس_كونفينتيونال_كوميت_كونفينتيونال_كوميت_فاليدات": "gitlint.contrib.rules.conventional_commit.ConventionalCommit.validate",
    "جيتلينت_لينت_جيت_لينتير": "gitlint.lint.GitLinter",
    "جيتلينت_لينت_جيت_لينتير_برينت_فيولاتيونس": "gitlint.lint.GitLinter.print_violations",
    "جيتلينت_لينت_جيت_لينتير_شاولد_يجنور_رول": "gitlint.lint.GitLinter.should_ignore_rule",
    "جيتلينت_لينت_جيت_لينتير_لينت": "gitlint.lint.GitLinter.lint",
    "جيتلينت_هوكس_جيت_هوك_ينستالير": "gitlint.hooks.GitHookInstaller",
    "جيتلينت_هوكس_جيت_هوك_ينستالير_خطأ": "gitlint.hooks.GitHookInstallerError",
    "جيتلينت_هوكس_جيت_هوك_ينستالير_كوميت_مسج_هوك_مسار": "gitlint.hooks.GitHookInstaller.commit_msg_hook_path",
    "جيتلينت_هوكس_جيت_هوك_ينستالير_ونينستال_كوميت_مسج_هوك": "gitlint.hooks.GitHookInstaller.uninstall_commit_msg_hook",
    "جيتلينت_هوكس_جيت_هوك_ينستالير_ينستال_كوميت_مسج_هوك": "gitlint.hooks.GitHookInstaller.install_commit_msg_hook",
    "جيتلينت_وتيلس_بلاتفورم_هل_نوافذ": "gitlint.utils.platform_is_windows",
    "جيتلينت_وتيلس_جيتبريفيريدينكودينج": "gitlint.utils.getpreferredencoding",
    "جيتلينت_وتيلس_وس_ش_ليبراري": "gitlint.utils.use_sh_library",
}

GITLINT_CORE_CONSTS = {
    "جيتلينت_إعداد_FILE_ينكودينج": "gitlint.config.FILE_ENCODING",
    "جيتلينت_إعداد_جيتلينت_إعداد_تيمبلات_SRC_PATH": "gitlint.config.GITLINT_CONFIG_TEMPLATE_SRC_PATH",
    "جيتلينت_إعداد_لينت_إعداد_بويلدير_RULE_كواليفير_سيمبول": "gitlint.config.LintConfigBuilder.RULE_QUALIFIER_SYMBOL",
    "جيتلينت_جيت_GIT_تيميفورمات": "gitlint.git.GIT_TIMEFORMAT",
    "جيتلينت_ديبريكاتيون_ديبريكاتيد_LOG_فورمات": "gitlint.deprecation.DEPRECATED_LOG_FORMAT",
    "جيتلينت_روليس_اوثور_فاليد_يميل_افتراضي_اوثور_VALID_EMAIL_REGEX": "gitlint.rules.AuthorValidEmail.DEFAULT_AUTHOR_VALID_EMAIL_REGEX",
    "جيتلينت_شيل_USE_SH_LIB": "gitlint.shell.USE_SH_LIB",
    "جيتلينت_شيل_تيرمينال_ينكودينج": "gitlint.shell.TERMINAL_ENCODING",
    "جيتلينت_كلي_GIT_كونتيكست_ERROR_CODE": "gitlint.cli.GIT_CONTEXT_ERROR_CODE",
    "جيتلينت_كلي_LOG_فورمات": "gitlint.cli.LOG_FORMAT",
    "جيتلينت_كلي_MAX_فيولاتيون_ERROR_CODE": "gitlint.cli.MAX_VIOLATION_ERROR_CODE",
    "جيتلينت_كلي_USAGE_ERROR_CODE": "gitlint.cli.USAGE_ERROR_CODE",
    "جيتلينت_كلي_إعداد_ERROR_CODE": "gitlint.cli.CONFIG_ERROR_CODE",
    "جيتلينت_كلي_افتراضي_إعداد_FILE": "gitlint.cli.DEFAULT_CONFIG_FILE",
    "جيتلينت_كلي_افتراضي_كوميت_MSG_يديتور": "gitlint.cli.DEFAULT_COMMIT_MSG_EDITOR",
    "جيتلينت_كلي_جيتلينت_سوكسيس": "gitlint.cli.GITLINT_SUCCESS",
    "جيتلينت_كلي_ديبريكاتيد_LOG_فورمات": "gitlint.cli.DEPRECATED_LOG_FORMAT",
    "جيتلينت_هوكس_FILE_ينكودينج": "gitlint.hooks.FILE_ENCODING",
    "جيتلينت_هوكس_جيتلينت_HOOK_يدينتيفير": "gitlint.hooks.GITLINT_HOOK_IDENTIFIER",
    "جيتلينت_هوكس_كوميت_MSG_HOOK_DST_PATH": "gitlint.hooks.COMMIT_MSG_HOOK_DST_PATH",
    "جيتلينت_هوكس_كوميت_MSG_HOOK_SRC_PATH": "gitlint.hooks.COMMIT_MSG_HOOK_SRC_PATH",
    "جيتلينت_وتيلس_FILE_ينكودينج": "gitlint.utils.FILE_ENCODING",
    "جيتلينت_وتيلس_LOG_فورمات": "gitlint.utils.LOG_FORMAT",
    "جيتلينت_وتيلس_USE_SH_LIB": "gitlint.utils.USE_SH_LIB",
    "جيتلينت_وتيلس_بلاتفورم_IS_نوافذ": "gitlint.utils.PLATFORM_IS_WINDOWS",
    "جيتلينت_وتيلس_تيرمينال_ينكودينج": "gitlint.utils.TERMINAL_ENCODING",
}

IMPORT_MODULES = ['gitlint', 'gitlint.cache', 'gitlint.cli', 'gitlint.config', 'gitlint.contrib.rules.authors_commit', 'gitlint.contrib.rules.conventional_commit', 'gitlint.contrib.rules.disallow_cleanup_commits', 'gitlint.contrib.rules.signedoff_by', 'gitlint.deprecation', 'gitlint.display', 'gitlint.exception', 'gitlint.git', 'gitlint.hooks', 'gitlint.lint', 'gitlint.options', 'gitlint.rule_finder', 'gitlint.rules', 'gitlint.shell', 'gitlint.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gitlint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITLINT_CORE_HELP = [
    "# gitlint_core - مكتبة gitlint للغة APL",
]

_GITLINT_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gitlint_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITLINT_CORE_CONSTS:
        return GITLINT_CORE_CONSTS[word]
    if word in GITLINT_CORE_FUNCS:
        return GITLINT_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITLINT_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITLINT_CORE_TOKEN.sub(_gitlint_core_replace, text)
