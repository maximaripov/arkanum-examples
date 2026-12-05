import { test } from "node:test";
import assert from "node:assert/strict";
import { verify } from "./verify.mjs";

// A fixed vector, also checked by test_app.py, so both languages agree with each other.
const SECRET = "whsec_test", T = 1700000000, BODY = '{"event":"insider_trades.new"}';
const SIG = `t=${T},v1=fcd8a77ccafd3ef9bab3741d081bf39e0a2b3ee68b4afc5c0442d29d0515083a`;

test("accepts a good signature", () => assert.equal(verify(SECRET, SIG, BODY, T + 10), true));
test("rejects a changed body", () => assert.equal(verify(SECRET, SIG, BODY + " ", T + 10), false));
test("rejects the wrong secret", () => assert.equal(verify("other", SIG, BODY, T + 10), false));
test("rejects an old timestamp", () => assert.equal(verify(SECRET, SIG, BODY, T + 301), false));
test("rejects a missing or malformed header", () => {
  assert.equal(verify(SECRET, undefined, BODY, T), false);
  assert.equal(verify(SECRET, "garbage", BODY, T), false);
});
