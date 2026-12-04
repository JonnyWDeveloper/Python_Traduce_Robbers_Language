import { test } from "node:test";
import { strict as assert } from "node:assert";
import { execFileSync } from "node:child_process";
import { languages } from "./translator.mjs";

test("browser translations match the Python implementation", () => {
  const inputs = [
    "", "Hej världen!", "kor", "Stjärna", "bobOBo", "xyz åÄö",
    "a  b\nc\tdef", "🙂hej café", "123", "b\u001cc\u0085d", "\ufeffabc",
  ];
  const expected = JSON.parse(execFileSync("python3", [
    "-c",
    "import json, sprak, sys; texts=json.loads(sys.argv[1]); print(json.dumps({key: [fn(text) for text in texts] for key, (_, fn) in sprak.LANGUAGES.items()}, ensure_ascii=False))",
    JSON.stringify(inputs),
  ], { encoding: "utf8" }));
  for (const [key, translate] of Object.entries(languages)) {
    assert.deepEqual(inputs.map(translate), expected[key], key);
  }
});
