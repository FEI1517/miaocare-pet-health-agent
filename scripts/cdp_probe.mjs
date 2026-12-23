import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const chrome = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const profile = path.resolve("research/chrome-cdp-probe");
fs.mkdirSync(profile, { recursive: true });
const child = spawn(chrome, [
  "--headless=new", "--no-sandbox", "--disable-gpu", "--disable-crash-reporter", "--disable-breakpad",
  "--disable-extensions", "--no-first-run", "--hide-scrollbars", "--force-device-scale-factor=1",
  "--window-size=1610,1006", "--remote-debugging-port=9223", "--user-data-dir=" + profile, "about:blank"
], { stdio: "ignore", windowsHide: true });
child.on("exit", code => console.log("chrome exit", code));
for (let i = 0; i < 40; i++) {
  await new Promise(r => setTimeout(r, 300));
  try {
    const j = await (await fetch("http://127.0.0.1:9223/json/version")).json();
    console.log("CDP READY", j.Browser, j.webSocketDebuggerUrl);
    process.exit(0);
  } catch {}
}
console.log("CDP NOT READY");
try { child.kill(); } catch {}
process.exit(1);
