// Starts the server the way an AI app would and calls every tool once.
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const here = dirname(fileURLToPath(import.meta.url));
const client = new Client({ name: "test", version: "0" });
await client.connect(new StdioClientTransport({ command: process.execPath, args: [join(here, "server.mjs")] }));
const call = async (name, args = {}) => { const r = await client.callTool({ name, arguments: args }); return { err: r.isError, text: r.content[0].text }; };

const tools = (await client.listTools()).tools;
assert.equal(tools.length, 6);
assert.ok(tools.every((t) => t.annotations?.readOnlyHint === true), "every tool is read-only");
const courses = JSON.parse((await call("list_courses")).text);
assert.ok(courses.length >= 2 && courses.some((c) => c.course === "grok-bot"));
const lessons = JSON.parse((await call("list_lessons", { course: "grok-bot" })).text);
assert.ok(lessons.lessons.length >= 1);
const one = await call("get_lesson", { course: "grok-bot", lesson: lessons.lessons[0].lesson });
assert.ok(one.text.includes("https://automationsquad.ai/learn/grok-bot/") && one.text.includes("Facts checked"));
assert.ok((await call("get_lesson", { course: "grok-bot", lesson: "nope" })).err);
assert.ok((await call("get_lesson", { course: "../etc", lesson: "passwd" })).err, "odd ids are refused");
assert.ok(JSON.parse((await call("search_lessons", { words: "routine" })).text).length >= 1);
const skills = JSON.parse((await call("list_skills")).text);
assert.ok(skills.some((s) => s.skill === "handoff") && skills.every((s) => s.what_it_does.length > 20));
assert.ok((await call("get_skill", { skill: "handoff" })).text.includes("HANDOFF.md"));
assert.ok((await call("get_skill", { skill: "missing" })).err);
await client.close();
console.log(`ok: ${tools.length} tools, ${courses.length} courses, ${skills.length} skills`);
