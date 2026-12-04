# مكتبة gitlint_core للغة APL

مكتبة gitlint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gitlint`.

## التثبيت

```
عمار مكتبة تحميل gitlint_core
```

أو من داخل مشروعك:

```apl
استورد gitlint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gitlint`، فلازم تكون متسطبة:

```
pip install gitlint-core
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 152، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتلينت_إعداد_رول_كوليكتيون` | `gitlint.config.RuleCollection` | دالة |
| `جيتلينت_إعداد_رول_كوليكتيون_أضف_رول` | `gitlint.config.RuleCollection.add_rule` | دالة |
| `جيتلينت_إعداد_رول_كوليكتيون_أضف_روليس` | `gitlint.config.RuleCollection.add_rules` | دالة |
| `جيتلينت_إعداد_رول_كوليكتيون_احذف_روليس_حسب_اتر` | `gitlint.config.RuleCollection.delete_rules_by_attr` | دالة |
| `جيتلينت_إعداد_رول_كوليكتيون_جد_رول` | `gitlint.config.RuleCollection.find_rule` | دالة |
| `جيتلينت_إعداد_لينت_إعداد` | `gitlint.config.LintConfig` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير` | `gitlint.config.LintConfigBuilder` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_بويلد` | `gitlint.config.LintConfigBuilder.build` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_إعداد_فروم_كوميت` | `gitlint.config.LintConfigBuilder.set_config_from_commit` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_إعداد_فروم_نص_قائمة` | `gitlint.config.LintConfigBuilder.set_config_from_string_list` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_خيار` | `gitlint.config.LintConfigBuilder.set_option` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_ضبط_فروم_إعداد_ملف` | `gitlint.config.LintConfigBuilder.set_from_config_file` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_كلون` | `gitlint.config.LintConfigBuilder.clone` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_جلب_رول_خيار` | `gitlint.config.LintConfig.get_rule_option` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_جينيراتور` | `gitlint.config.LintConfigGenerator` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_جينيراتور_جينيرات_إعداد` | `gitlint.config.LintConfigGenerator.generate_config` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_خطأ` | `gitlint.config.LintConfigError` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_ضبط_جينيرال_خيار` | `gitlint.config.LintConfig.set_general_option` | دالة |
| `جيتلينت_إعداد_لينت_إعداد_ضبط_رول_خيار` | `gitlint.config.LintConfig.set_rule_option` | دالة |
| `جيتلينت_إعداد_هاندل_خيار_خطأ` | `gitlint.config.handle_option_error` | دالة |
| `جيتلينت_استثناء_جيتلينت_خطأ` | `gitlint.exception.GitlintError` | دالة |
| `جيتلينت_جيت_جيت_تشانجيد_ملف_إحصاءات` | `gitlint.git.GitChangedFileStats` | دالة |
| `جيتلينت_جيت_جيت_فيرسيون` | `gitlint.git.git_version` | دالة |
| `جيتلينت_جيت_جيت_كوميت` | `gitlint.git.GitCommit` | دالة |
| `جيتلينت_جيت_جيت_كوميت_ميساج` | `gitlint.git.GitCommitMessage` | دالة |
| `جيتلينت_جيت_جيت_كوميت_ميساج_فروم_فول_ميساج` | `gitlint.git.GitCommitMessage.from_full_message` | دالة |
| `جيتلينت_جيت_جيت_كومينتشار` | `gitlint.git.git_commentchar` | دالة |
| `جيتلينت_جيت_جيت_كونتيكست` | `gitlint.git.GitContext` | دالة |
| `جيتلينت_جيت_جيت_كونتيكست_خطأ` | `gitlint.git.GitContextError` | دالة |
| `جيتلينت_جيت_جيت_كونتيكست_فروم_ستاجيد_كوميت` | `gitlint.git.GitContext.from_staged_commit` | دالة |
| `جيتلينت_جيت_جيت_كونتيكست_فروم_كوميت_مسج` | `gitlint.git.GitContext.from_commit_msg` | دالة |
| `جيتلينت_جيت_جيت_كونتيكست_فروم_لوكال_ريبوسيتوري` | `gitlint.git.GitContext.from_local_repository` | دالة |
| `جيتلينت_جيت_جيت_نوت_ينستاليد_خطأ` | `gitlint.git.GitNotInstalledError` | دالة |
| `جيتلينت_جيت_جيت_هوكس_دير` | `gitlint.git.git_hooks_dir` | دالة |
| `جيتلينت_جيت_جيت_يكسيت_كود_خطأ` | `gitlint.git.GitExitCodeError` | دالة |
| `جيتلينت_جيت_ستاجيد_لوكال_جيت_كوميت` | `gitlint.git.StagedLocalGitCommit` | دالة |
| `جيتلينت_جيت_لوكال_جيت_كوميت` | `gitlint.git.LocalGitCommit` | دالة |
| `جيتلينت_خيارات_الو_لاشيء` | `gitlint.options.allow_none` | دالة |
| `جيتلينت_خيارات_رول_خيار` | `gitlint.options.RuleOption` | دالة |
| `جيتلينت_خيارات_رول_خيار_خطأ` | `gitlint.options.RuleOptionError` | دالة |
| `جيتلينت_خيارات_رول_خيار_ضبط` | `gitlint.options.RuleOption.set` | دالة |
| `جيتلينت_خيارات_ريجيكس_خيار` | `gitlint.options.RegexOption` | دالة |
| `جيتلينت_خيارات_ريجيكس_خيار_ضبط` | `gitlint.options.RegexOption.set` | دالة |
| `جيتلينت_خيارات_صحيح_خيار` | `gitlint.options.IntOption` | دالة |
| `جيتلينت_خيارات_صحيح_خيار_ضبط` | `gitlint.options.IntOption.set` | دالة |
| `جيتلينت_خيارات_قائمة_خيار` | `gitlint.options.ListOption` | دالة |
| `جيتلينت_خيارات_قائمة_خيار_ضبط` | `gitlint.options.ListOption.set` | دالة |
| `جيتلينت_خيارات_مسار_خيار` | `gitlint.options.PathOption` | دالة |
| `جيتلينت_خيارات_مسار_خيار_ضبط` | `gitlint.options.PathOption.set` | دالة |
| `جيتلينت_خيارات_منطقي_خيار` | `gitlint.options.BoolOption` | دالة |
| `جيتلينت_خيارات_منطقي_خيار_ضبط` | `gitlint.options.BoolOption.set` | دالة |
| `جيتلينت_خيارات_نص_خيار` | `gitlint.options.StrOption` | دالة |
| `جيتلينت_خيارات_نص_خيار_ضبط` | `gitlint.options.StrOption.set` | دالة |
| `جيتلينت_ديبريكاتيون_ديبريكاتيون` | `gitlint.deprecation.Deprecation` | دالة |
| `جيتلينت_ديبريكاتيون_ديبريكاتيون_جلب_ريجيكس_ميثود` | `gitlint.deprecation.Deprecation.get_regex_method` | دالة |
| `جيتلينت_ديسبلي_ديسبلي` | `gitlint.display.Display` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ف` | `gitlint.display.Display.v` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ف_2` | `gitlint.display.Display.vv` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ف_3` | `gitlint.display.Display.vvv` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ي` | `gitlint.display.Display.e` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ي_2` | `gitlint.display.Display.ee` | دالة |
| `جيتلينت_ديسبلي_ديسبلي_ي_3` | `gitlint.display.Display.eee` | دالة |
| `جيتلينت_ذاكرة_مؤقتة_بروبيرتي_ذاكرة_مؤقتة` | `gitlint.cache.PropertyCache` | دالة |
| `جيتلينت_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `gitlint.cache.cache` | دالة |
| `جيتلينت_رول_فيندير_اسيرت_فاليد_رول_كلاس` | `gitlint.rule_finder.assert_valid_rule_class` | دالة |
| `جيتلينت_رول_فيندير_جد_رول_كلاسيس` | `gitlint.rule_finder.find_rule_classes` | دالة |
| `جيتلينت_روليس_أقصى_سطر_طول` | `gitlint.rules.MaxLineLength` | دالة |
| `جيتلينت_روليس_أقصى_سطر_طول_فاليدات` | `gitlint.rules.MaxLineLength.validate` | دالة |
| `جيتلينت_روليس_اوثور_فاليد_يميل` | `gitlint.rules.AuthorValidEmail` | دالة |
| `جيتلينت_روليس_اوثور_فاليد_يميل_فاليدات` | `gitlint.rules.AuthorValidEmail.validate` | دالة |
| `جيتلينت_روليس_بودي_أدنى_طول` | `gitlint.rules.BodyMinLength` | دالة |
| `جيتلينت_روليس_بودي_أدنى_طول_فاليدات` | `gitlint.rules.BodyMinLength.validate` | دالة |
| `جيتلينت_روليس_بودي_أقصى_سطر_طول` | `gitlint.rules.BodyMaxLineLength` | دالة |
| `جيتلينت_روليس_بودي_أول_سطر_يمبتي` | `gitlint.rules.BodyFirstLineEmpty` | دالة |
| `جيتلينت_روليس_بودي_أول_سطر_يمبتي_فاليدات` | `gitlint.rules.BodyFirstLineEmpty.validate` | دالة |
| `جيتلينت_روليس_بودي_تريلينج_وهيتيسباك` | `gitlint.rules.BodyTrailingWhitespace` | دالة |
| `جيتلينت_روليس_بودي_تشانجيد_ملف_مينتيون` | `gitlint.rules.BodyChangedFileMention` | دالة |
| `جيتلينت_روليس_بودي_تشانجيد_ملف_مينتيون_فاليدات` | `gitlint.rules.BodyChangedFileMention.validate` | دالة |
| `جيتلينت_روليس_بودي_ريجيكس_مطابقات` | `gitlint.rules.BodyRegexMatches` | دالة |
| `جيتلينت_روليس_بودي_ريجيكس_مطابقات_فاليدات` | `gitlint.rules.BodyRegexMatches.validate` | دالة |
| `جيتلينت_روليس_بودي_ميسينج` | `gitlint.rules.BodyMissing` | دالة |
| `جيتلينت_روليس_بودي_ميسينج_فاليدات` | `gitlint.rules.BodyMissing.validate` | دالة |
| `جيتلينت_روليس_بودي_هارد_تاب` | `gitlint.rules.BodyHardTab` | دالة |
| `جيتلينت_روليس_تريلينج_وهيت_سباك` | `gitlint.rules.TrailingWhiteSpace` | دالة |
| `جيتلينت_روليس_تريلينج_وهيت_سباك_فاليدات` | `gitlint.rules.TrailingWhiteSpace.validate` | دالة |
| `جيتلينت_روليس_تيتل_أدنى_طول` | `gitlint.rules.TitleMinLength` | دالة |
| `جيتلينت_روليس_تيتل_أدنى_طول_فاليدات` | `gitlint.rules.TitleMinLength.validate` | دالة |
| `جيتلينت_روليس_تيتل_أقصى_طول` | `gitlint.rules.TitleMaxLength` | دالة |
| `جيتلينت_روليس_تيتل_تريلينج_بونكتواتيون` | `gitlint.rules.TitleTrailingPunctuation` | دالة |
| `جيتلينت_روليس_تيتل_تريلينج_بونكتواتيون_فاليدات` | `gitlint.rules.TitleTrailingPunctuation.validate` | دالة |
| `جيتلينت_روليس_تيتل_تريلينج_وهيتيسباك` | `gitlint.rules.TitleTrailingWhitespace` | دالة |
| `جيتلينت_روليس_تيتل_ريجيكس_مطابقات` | `gitlint.rules.TitleRegexMatches` | دالة |
| `جيتلينت_روليس_تيتل_ريجيكس_مطابقات_فاليدات` | `gitlint.rules.TitleRegexMatches.validate` | دالة |
| `جيتلينت_روليس_تيتل_ليدينج_وهيتيسباك` | `gitlint.rules.TitleLeadingWhitespace` | دالة |
| `جيتلينت_روليس_تيتل_موست_نوت_يحتوي_كلمة` | `gitlint.rules.TitleMustNotContainWord` | دالة |
| `جيتلينت_روليس_تيتل_هارد_تاب` | `gitlint.rules.TitleHardTab` | دالة |
| `جيتلينت_روليس_رول` | `gitlint.rules.Rule` | دالة |
| `جيتلينت_روليس_رول_فيولاتيون` | `gitlint.rules.RuleViolation` | دالة |
| `جيتلينت_روليس_سطر_رول` | `gitlint.rules.LineRule` | دالة |
| `جيتلينت_روليس_سطر_رول_تارجيت` | `gitlint.rules.LineRuleTarget` | دالة |
| `جيتلينت_روليس_سطر_موست_نوت_يحتوي_كلمة` | `gitlint.rules.LineMustNotContainWord` | دالة |
| `جيتلينت_روليس_سطر_موست_نوت_يحتوي_كلمة_فاليدات` | `gitlint.rules.LineMustNotContainWord.validate` | دالة |
| `جيتلينت_روليس_كوميت_رول` | `gitlint.rules.CommitRule` | دالة |
| `جيتلينت_روليس_كوميت_ميساج_بودي` | `gitlint.rules.CommitMessageBody` | دالة |
| `جيتلينت_روليس_كوميت_ميساج_تيتل` | `gitlint.rules.CommitMessageTitle` | دالة |
| `جيتلينت_روليس_كونفيجوراتيون_رول` | `gitlint.rules.ConfigurationRule` | دالة |
| `جيتلينت_روليس_ليدينج_وهيت_سباك` | `gitlint.rules.LeadingWhiteSpace` | دالة |
| `جيتلينت_روليس_ليدينج_وهيت_سباك_فاليدات` | `gitlint.rules.LeadingWhiteSpace.validate` | دالة |
| `جيتلينت_روليس_هارد_تاب` | `gitlint.rules.HardTab` | دالة |
| `جيتلينت_روليس_هارد_تاب_فاليدات` | `gitlint.rules.HardTab.validate` | دالة |
| `جيتلينت_روليس_وسير_رول_خطأ` | `gitlint.rules.UserRuleError` | دالة |
| `جيتلينت_روليس_يجنور_بودي_أسطر` | `gitlint.rules.IgnoreBodyLines` | دالة |
| `جيتلينت_روليس_يجنور_بودي_أسطر_ابلي` | `gitlint.rules.IgnoreBodyLines.apply` | دالة |
| `جيتلينت_روليس_يجنور_حسب_اوثور_اسم` | `gitlint.rules.IgnoreByAuthorName` | دالة |
| `جيتلينت_روليس_يجنور_حسب_اوثور_اسم_ابلي` | `gitlint.rules.IgnoreByAuthorName.apply` | دالة |
| `جيتلينت_روليس_يجنور_حسب_بودي` | `gitlint.rules.IgnoreByBody` | دالة |
| `جيتلينت_روليس_يجنور_حسب_بودي_ابلي` | `gitlint.rules.IgnoreByBody.apply` | دالة |
| `جيتلينت_روليس_يجنور_حسب_تيتل` | `gitlint.rules.IgnoreByTitle` | دالة |
| `جيتلينت_روليس_يجنور_حسب_تيتل_ابلي` | `gitlint.rules.IgnoreByTitle.apply` | دالة |
| `جيتلينت_شيل_جيت` | `gitlint.shell.git` | دالة |
| `جيتلينت_شيل_خطأ_ريتورن_كود` | `gitlint.shell.ErrorReturnCode` | دالة |
| `جيتلينت_شيل_ش_نتيجة` | `gitlint.shell.ShResult` | دالة |
| `جيتلينت_شيل_شيل` | `gitlint.shell.shell` | دالة |
| `جيتلينت_شيل_كوماند_نوت_فاوند` | `gitlint.shell.CommandNotFound` | دالة |
| `جيتلينت_كلي_بويلد_إعداد` | `gitlint.cli.build_config` | دالة |
| `جيتلينت_كلي_بويلد_جيت_كونتيكست` | `gitlint.cli.build_git_context` | دالة |
| `جيتلينت_كلي_جلب_ستدين_بيانات` | `gitlint.cli.get_stdin_data` | دالة |
| `جيتلينت_كلي_جيت_لينت_وساج_خطأ` | `gitlint.cli.GitLintUsageError` | دالة |
| `جيتلينت_كلي_سجل_سيستيم_معلومات` | `gitlint.cli.log_system_info` | دالة |
| `جيتلينت_كلي_سيتوب_تسجيل` | `gitlint.cli.setup_logging` | دالة |
| `جيتلينت_كلي_كونتيكست_وبج` | `gitlint.cli.ContextObj` | دالة |
| `جيتلينت_كلي_هاندل_جيتلينت_خطأ` | `gitlint.cli.handle_gitlint_error` | دالة |
| `جيتلينت_كونتريب_روليس_اوثورس_كوميت_الويد_اوثورس` | `gitlint.contrib.rules.authors_commit.AllowedAuthors` | دالة |
| `جيتلينت_كونتريب_روليس_اوثورس_كوميت_الويد_اوثورس_فاليدات` | `gitlint.contrib.rules.authors_commit.AllowedAuthors.validate` | دالة |
| `جيتلينت_كونتريب_روليس_ديسالو_كلينوب_كوميتس_ديسالو_كلينوب_كوميتس` | `gitlint.contrib.rules.disallow_cleanup_commits.DisallowCleanupCommits` | دالة |
| `جيتلينت_كونتريب_روليس_ديسالو_كلينوب_كوميتس_ديسالو_كلينوب_كوميتس_فاليدات` | `gitlint.contrib.rules.disallow_cleanup_commits.DisallowCleanupCommits.validate` | دالة |
| `جيتلينت_كونتريب_روليس_سيجنيدوف_حسب_سيجنيد_وف_حسب` | `gitlint.contrib.rules.signedoff_by.SignedOffBy` | دالة |
| `جيتلينت_كونتريب_روليس_سيجنيدوف_حسب_سيجنيد_وف_حسب_فاليدات` | `gitlint.contrib.rules.signedoff_by.SignedOffBy.validate` | دالة |
| `جيتلينت_كونتريب_روليس_كونفينتيونال_كوميت_كونفينتيونال_كوميت` | `gitlint.contrib.rules.conventional_commit.ConventionalCommit` | دالة |
| `جيتلينت_كونتريب_روليس_كونفينتيونال_كوميت_كونفينتيونال_كوميت_فاليدات` | `gitlint.contrib.rules.conventional_commit.ConventionalCommit.validate` | دالة |
| `جيتلينت_لينت_جيت_لينتير` | `gitlint.lint.GitLinter` | دالة |
| `جيتلينت_لينت_جيت_لينتير_برينت_فيولاتيونس` | `gitlint.lint.GitLinter.print_violations` | دالة |
| `جيتلينت_لينت_جيت_لينتير_شاولد_يجنور_رول` | `gitlint.lint.GitLinter.should_ignore_rule` | دالة |
| `جيتلينت_لينت_جيت_لينتير_لينت` | `gitlint.lint.GitLinter.lint` | دالة |
| `جيتلينت_هوكس_جيت_هوك_ينستالير` | `gitlint.hooks.GitHookInstaller` | دالة |
| `جيتلينت_هوكس_جيت_هوك_ينستالير_خطأ` | `gitlint.hooks.GitHookInstallerError` | دالة |
| `جيتلينت_هوكس_جيت_هوك_ينستالير_كوميت_مسج_هوك_مسار` | `gitlint.hooks.GitHookInstaller.commit_msg_hook_path` | دالة |
| `جيتلينت_هوكس_جيت_هوك_ينستالير_ونينستال_كوميت_مسج_هوك` | `gitlint.hooks.GitHookInstaller.uninstall_commit_msg_hook` | دالة |
| `جيتلينت_هوكس_جيت_هوك_ينستالير_ينستال_كوميت_مسج_هوك` | `gitlint.hooks.GitHookInstaller.install_commit_msg_hook` | دالة |
| `جيتلينت_وتيلس_بلاتفورم_هل_نوافذ` | `gitlint.utils.platform_is_windows` | دالة |
| `جيتلينت_وتيلس_جيتبريفيريدينكودينج` | `gitlint.utils.getpreferredencoding` | دالة |
| `جيتلينت_وتيلس_وس_ش_ليبراري` | `gitlint.utils.use_sh_library` | دالة |
| `جيتلينت_إعداد_FILE_ينكودينج` | `gitlint.config.FILE_ENCODING` | ثابت |
| `جيتلينت_إعداد_جيتلينت_إعداد_تيمبلات_SRC_PATH` | `gitlint.config.GITLINT_CONFIG_TEMPLATE_SRC_PATH` | ثابت |
| `جيتلينت_إعداد_لينت_إعداد_بويلدير_RULE_كواليفير_سيمبول` | `gitlint.config.LintConfigBuilder.RULE_QUALIFIER_SYMBOL` | ثابت |
| `جيتلينت_جيت_GIT_تيميفورمات` | `gitlint.git.GIT_TIMEFORMAT` | ثابت |
| `جيتلينت_ديبريكاتيون_ديبريكاتيد_LOG_فورمات` | `gitlint.deprecation.DEPRECATED_LOG_FORMAT` | ثابت |
| `جيتلينت_روليس_اوثور_فاليد_يميل_افتراضي_اوثور_VALID_EMAIL_REGEX` | `gitlint.rules.AuthorValidEmail.DEFAULT_AUTHOR_VALID_EMAIL_REGEX` | ثابت |
| `جيتلينت_شيل_USE_SH_LIB` | `gitlint.shell.USE_SH_LIB` | ثابت |
| `جيتلينت_شيل_تيرمينال_ينكودينج` | `gitlint.shell.TERMINAL_ENCODING` | ثابت |
| `جيتلينت_كلي_GIT_كونتيكست_ERROR_CODE` | `gitlint.cli.GIT_CONTEXT_ERROR_CODE` | ثابت |
| `جيتلينت_كلي_LOG_فورمات` | `gitlint.cli.LOG_FORMAT` | ثابت |
| `جيتلينت_كلي_MAX_فيولاتيون_ERROR_CODE` | `gitlint.cli.MAX_VIOLATION_ERROR_CODE` | ثابت |
| `جيتلينت_كلي_USAGE_ERROR_CODE` | `gitlint.cli.USAGE_ERROR_CODE` | ثابت |
| `جيتلينت_كلي_إعداد_ERROR_CODE` | `gitlint.cli.CONFIG_ERROR_CODE` | ثابت |
| `جيتلينت_كلي_افتراضي_إعداد_FILE` | `gitlint.cli.DEFAULT_CONFIG_FILE` | ثابت |
| `جيتلينت_كلي_افتراضي_كوميت_MSG_يديتور` | `gitlint.cli.DEFAULT_COMMIT_MSG_EDITOR` | ثابت |
| `جيتلينت_كلي_جيتلينت_سوكسيس` | `gitlint.cli.GITLINT_SUCCESS` | ثابت |
| `جيتلينت_كلي_ديبريكاتيد_LOG_فورمات` | `gitlint.cli.DEPRECATED_LOG_FORMAT` | ثابت |
| `جيتلينت_هوكس_FILE_ينكودينج` | `gitlint.hooks.FILE_ENCODING` | ثابت |
| `جيتلينت_هوكس_جيتلينت_HOOK_يدينتيفير` | `gitlint.hooks.GITLINT_HOOK_IDENTIFIER` | ثابت |
| `جيتلينت_هوكس_كوميت_MSG_HOOK_DST_PATH` | `gitlint.hooks.COMMIT_MSG_HOOK_DST_PATH` | ثابت |
| `جيتلينت_هوكس_كوميت_MSG_HOOK_SRC_PATH` | `gitlint.hooks.COMMIT_MSG_HOOK_SRC_PATH` | ثابت |
| `جيتلينت_وتيلس_FILE_ينكودينج` | `gitlint.utils.FILE_ENCODING` | ثابت |
| `جيتلينت_وتيلس_LOG_فورمات` | `gitlint.utils.LOG_FORMAT` | ثابت |
| `جيتلينت_وتيلس_USE_SH_LIB` | `gitlint.utils.USE_SH_LIB` | ثابت |
| `جيتلينت_وتيلس_بلاتفورم_IS_نوافذ` | `gitlint.utils.PLATFORM_IS_WINDOWS` | ثابت |
| `جيتلينت_وتيلس_تيرمينال_ينكودينج` | `gitlint.utils.TERMINAL_ENCODING` | ثابت |
