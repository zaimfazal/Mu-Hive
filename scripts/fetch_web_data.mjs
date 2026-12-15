// Vercel builds have no database access: mirror the daily export from GitHub Pages.
const source = "https://zaimfazal.github.io/Mu-Hive/data.json";
const { writeFile } = await import("node:fs/promises");

const response = await fetch(source);
if (!response.ok) throw new Error(`${source} returned HTTP ${response.status}`);

const data = await response.json();
if (!data || !Array.isArray(data.interest_groups)) {
  throw new Error("data.json is missing the interest_groups array");
}

await writeFile(new URL("../web/data.json", import.meta.url), JSON.stringify(data));
console.log(`Fetched ${data.interest_groups.length} interest groups from ${source}`);
