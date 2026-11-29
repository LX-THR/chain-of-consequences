# Chain of Consequences

Полное устройство проекта, принципы, переводы, безопасность и регрессия — в `ARCHITECTURE.md`
(подключается ниже, читать перед любой правкой).

@ARCHITECTURE.md

Коротко: правь только `src/` и `tools/gen/`; раздел «Страны» генерируется
(`python3 -I tools/gen/make_strany.py && python3 -I tools/gen/clean_dicts.py`);
после каждой правки — `sh tools/check.sh` (JS_OK, I18N_OK, AUDIT_OK).
