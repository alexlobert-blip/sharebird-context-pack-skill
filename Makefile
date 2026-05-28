PLUGIN_NAME := sharebird-context-pack
VERSION := $(shell python3 -c "import json; print(json.load(open('.claude-plugin/plugin.json'))['version'])")
DIST_DIR := dist
ARTIFACT := $(DIST_DIR)/$(PLUGIN_NAME)-v$(VERSION).zip

.PHONY: help validate plugin install clean smoke smoke-all

help:
	@echo "Targets:"
	@echo "  make validate       Validate plugin.json + SKILL.md + bundled files"
	@echo "  make plugin         Build $(ARTIFACT)"
	@echo "  make install        Symlink the skill into ~/.claude/skills/ for local use"
	@echo "  make smoke          Run smoke_scaffold_pack.py end-to-end"
	@echo "  make smoke-all      Alias for 'make smoke' (single smoke test in this plugin)"
	@echo "  make clean          Remove dist/"

validate:
	@python3 -c "import json; json.load(open('.claude-plugin/plugin.json')); print('plugin.json OK')"
	@python3 -c "import json; json.load(open('.claude-plugin/marketplace.json')); print('marketplace.json OK')"
	@test -f skills/$(PLUGIN_NAME)/SKILL.md && echo "SKILL.md OK" || (echo "MISSING skills/$(PLUGIN_NAME)/SKILL.md"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/references/personas.md && echo "personas.md OK" || (echo "MISSING personas.md"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/references/rubric.md && echo "rubric.md OK" || (echo "MISSING rubric.md"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/templates/pack-index-blank.xlsx && echo "blank template OK" || (echo "MISSING blank template"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/templates/pack-index-worked-example.xlsx && echo "worked example OK" || (echo "MISSING worked-example template"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/scaffold_pack_folder.py && echo "scaffold script OK" || (echo "MISSING scaffold_pack_folder.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/update_pack_index.py && echo "index updater OK" || (echo "MISSING update_pack_index.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/stale_packs.py && echo "stale scanner OK" || (echo "MISSING stale_packs.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/ingest_inputs.py && echo "ingest wrapper OK" || (echo "MISSING ingest_inputs.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/extract_artifact_text.py && echo "extractor OK" || (echo "MISSING extract_artifact_text.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/fetch_google_doc.py && echo "google doc fetcher OK" || (echo "MISSING fetch_google_doc.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/fetch_google_sheet.py && echo "google sheet fetcher OK" || (echo "MISSING fetch_google_sheet.py"; exit 1)

plugin: validate
	@mkdir -p $(DIST_DIR)
	@rm -f $(ARTIFACT)
	@zip -r $(ARTIFACT) .claude-plugin skills LICENSE README.md CHANGELOG.md \
		-x "*.DS_Store" -x "*__pycache__*" -x "*.pyc" -x "dist/*" >/dev/null
	@echo "Built $(ARTIFACT)"

install:
	@mkdir -p $$HOME/.claude/skills
	@ln -snf "$$(pwd)/skills/$(PLUGIN_NAME)" $$HOME/.claude/skills/$(PLUGIN_NAME)
	@echo "Linked $$HOME/.claude/skills/$(PLUGIN_NAME) -> $$(pwd)/skills/$(PLUGIN_NAME)"

smoke:
	@python3 scripts/smoke_scaffold_pack.py

smoke-all: smoke

clean:
	rm -rf $(DIST_DIR)
