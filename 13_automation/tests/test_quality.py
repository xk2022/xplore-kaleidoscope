import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import common
import generate_registries as registry
import validate_frontmatter as front
import validate_ids as ids
import validate_links as links
import validate_references as refs
import validate_schema as schema


class QualityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        shutil.copytree(common.ROOT / "12_data/schemas", self.root / "12_data/schemas")
        self.doc = dict(id="XK-DOC-0100", kind="document", title="測試", status="reference", version="1.0")
        self.put()

    def put(self, name="guide.md", body="", **fields):
        (self.root / name).write_text("---\n" + yaml.safe_dump(dict(self.doc, **fields)) + "---\n" + body)

    def test_valid(self):
        for module in (front, ids, links, refs, schema):
            self.assertEqual(list(module.check(self.root)), [])

    def test_missing_frontmatter(self):
        (self.root / "guide.md").write_text("# 標題")
        with self.assertRaisesRegex(ValueError, "guide.md"):
            list(front.check(self.root))

    def test_version_and_type(self):
        self.put(version="oops", type="service")
        self.assertEqual(len(list(front.check(self.root))), 2)

    def test_duplicate_cross_format_id(self):
        (self.root / "records.yml").write_text(yaml.safe_dump([self.doc]))
        self.assertTrue(list(ids.check(self.root)))

    def test_missing_reference(self):
        self.put(related=["XK-DOC-9999"])
        self.assertTrue(list(refs.check(self.root)))

    def test_superseded_decision(self):
        base = dict(id="XK-DEC-0100", kind="decision", source="guide.md")
        self.put("old.md", **base)
        self.put("new.md", kind="decision", id="XK-DEC-0101", source="guide.md", supersedes=base["id"])
        self.assertTrue(list(refs.check(self.root)))
        self.put("old.md", status="superseded", **base)
        self.assertFalse(list(refs.check(self.root)))

    def test_invalid_registry_schema(self):
        (self.root / "item.yaml").write_text(yaml.safe_dump(dict(self.doc, kind="service")))
        self.assertTrue(list(schema.check(self.root)))

    def test_bad_schema_definition(self):
        p = self.root / "12_data/schemas/document.schema.json"
        data = json.loads(p.read_text())
        data["type"] = "invalid"
        p.write_text(json.dumps(data))
        self.assertTrue(list(schema.check(self.root)))

    def test_links_and_anchors(self):
        self.put(body="# 中文\n\n# 中文\n\n[重複](#中文-1) [缺檔](404.md) [壞錨點](#失效)\n\n`[例](404)`\n\n```md\n[例](404)\n```\n")
        self.assertEqual(len(list(links.check(self.root))), 2)

    def test_generated_drift_and_human_file(self):
        self.assertTrue(registry.generate(self.root))
        self.assertEqual(registry.generate(self.root, True), [])
        self.assertEqual(registry.generate(self.root), [])
        self.put(title="改名")
        self.assertTrue(registry.generate(self.root))
        p = self.root / "12_data/generated/projects.json"
        p.write_text("{}")
        self.assertTrue(registry.generate(self.root, True))
        self.assertEqual(p.read_text(), "{}")

    def test_legacy_version_is_path_and_id_specific(self):
        p = self.root / "13_automation/legacy-versions.json"
        p.parent.mkdir()
        p.write_text(json.dumps({"guide.md": self.doc["id"]}))
        del self.doc["version"]
        self.put()
        self.assertFalse(list(front.check(self.root)))
        self.put(id="XK-DOC-0001")
        self.assertTrue(list(front.check(self.root)))
