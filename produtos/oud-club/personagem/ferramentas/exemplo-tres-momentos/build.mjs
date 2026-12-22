import fs from "node:fs";
const W = JSON.parse(fs.readFileSync("../palavras.json", "utf8")).map(({ w, s, e, c }) => ({ w, s, e, c })), FIM = 3.2;
const orn = '<div class="orn"><i class="l"></i><svg viewBox="0 0 24 24"><path d="M12 0C12.9 7.6 16.4 11.1 24 12 16.4 12.9 12.9 16.4 12 24 11.1 16.4 7.6 12.9 0 12 7.6 11.1 11.1 7.6 12 0Z"/></svg><i class="r"></i></div>';
const out = fs.readFileSync("src.html", "utf8").replaceAll("{{WORDS}}", () => JSON.stringify(W)).replaceAll("{{ORN}}", () => orn).replaceAll("{{DUR}}", (41.9 + FIM).toFixed(4)).replaceAll("{{FIM}}", FIM.toFixed(4));
fs.writeFileSync("public/index.html", out); console.log("ok", 41.9 + FIM);
