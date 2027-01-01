#!/usr/bin/env node
// Automation Squad lessons and skills, as a read-only MCP server.
// It reads the files that ship in this package. It makes no network calls, writes nothing,
// and keeps nothing you type: every tool only looks things up in the local copy.
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const catalog = JSON.parse(readFileSync(join(root, "catalog.json"), "utf8"));
const courses = new Map(catalog.courses.map((c) => [c.slug, c]));
const skillNames = readdirSync(join(root, "skills")).filter((s) => existsSync(join(root, "skills", s, "SKILL.md"))).sort();
const slug = z.string().regex(/^[a-z0-9-]{1,80}$/, "lowercase letters, numbers and dashes only");
const text = (t) => ({ content: [{ type: "text", text: typeof t === "string" ? t : JSON.stringify(t, null, 1) }] });
const fail = (t) => ({ ...text(t), isError: true });
const readOnly = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };

const server = new McpServer({ name: "automation-squad-lessons", version: "0.1.0" });

server.registerTool("list_courses", {
  title: "List courses",
  description: "List every free Automation Squad course with its lesson count, the date its facts were checked and its page.",
  inputSchema: {}, annotations: readOnly,
}, async () => text(catalog.courses.map((c) => ({ course: c.slug, name: c.name, lessons: c.lessons.length, facts_checked: c.checked, page: c.url }))));

server.registerTool("list_lessons", {
  title: "List a course's lessons",
  description: "List the lessons in one course, with what each teaches, its prompts and its page. Get course ids from list_courses.",
  inputSchema: { course: slug.describe("Course id from list_courses, such as grok-bot") }, annotations: readOnly,
}, async ({ course }) => {
  const c = courses.get(course);
  if (!c) return fail(`No course "${course}". Call list_courses for the ids.`);
  return text({ course: c.slug, name: c.name, page: c.url, what_was_checked: c.verified, facts_checked: c.checked,
    lessons: c.lessons.map((l) => ({ lesson: l.slug, number: l.n, title: l.title, teaches: l.goal, prompts: l.prompts, page: l.url })) });
});

server.registerTool("get_lesson", {
  title: "Get one lesson",
  description: "Return one full lesson as a step-by-step guide with its prompts and sources. Tell the user which date the facts were checked, and link the lesson page.",
  inputSchema: { course: slug.describe("Course id from list_courses"), lesson: slug.describe("Lesson id from list_lessons, such as getting-started") },
  annotations: readOnly,
}, async ({ course, lesson }) => {
  const c = courses.get(course);
  const l = c?.lessons.find((x) => x.slug === lesson);
  if (!l) return fail(`No lesson "${lesson}" in "${course}". Call list_lessons for the ids.`);
  return text(`${readFileSync(join(root, "courses", c.slug, l.folder, "guide.txt"), "utf8")}\n\nLesson page: ${l.url}\n${c.verified} Facts checked ${c.checked}.`);
});

server.registerTool("search_lessons", {
  title: "Search lessons",
  description: "Find lessons by words in their title, what they teach or their prompt names. The search runs on this machine only.",
  inputSchema: { words: z.string().min(2).max(100).describe("One to five plain words, such as: inbox routine") }, annotations: readOnly,
}, async ({ words }) => {
  const terms = words.toLowerCase().split(/\s+/).filter(Boolean).slice(0, 5);
  const hits = [];
  for (const c of catalog.courses) for (const l of c.lessons) {
    const hay = `${c.name} ${l.title} ${l.goal} ${l.prompts.join(" ")}`.toLowerCase();
    const score = terms.filter((t) => hay.includes(t)).length;
    if (score) hits.push({ score, course: c.slug, lesson: l.slug, title: l.title, teaches: l.goal, page: l.url });
  }
  hits.sort((a, b) => b.score - a.score || a.title.localeCompare(b.title));
  return text(hits.slice(0, 15).map(({ score, ...h }) => h));
});

server.registerTool("list_skills", {
  title: "List skills",
  description: "List the agent skills in this package with what each is for.",
  inputSchema: {}, annotations: readOnly,
}, async () => text(skillNames.map((s) => {
  const md = readFileSync(join(root, "skills", s, "SKILL.md"), "utf8");
  return { skill: s, what_it_does: (md.match(/^description:\s*(.+)$/m)?.[1] ?? "").replace(/^"|"$/g, "") };
})));

server.registerTool("get_skill", {
  title: "Get one skill",
  description: "Return the full SKILL.md for one skill, so it can be followed now or saved as a skill. Get names from list_skills.",
  inputSchema: { skill: slug.describe("Skill name from list_skills, such as handoff") }, annotations: readOnly,
}, async ({ skill }) => {
  if (!skillNames.includes(skill)) return fail(`No skill "${skill}". Call list_skills for the names.`);
  return text(readFileSync(join(root, "skills", skill, "SKILL.md"), "utf8"));
});

await server.connect(new StdioServerTransport());
