import fs from "node:fs";
const ler = (f) => JSON.parse(fs.readFileSync(f, "utf8")), W = ler("../palavras.json").map(({ w, s, e, c }) => ({ w, s, e, c })), mp = ler("../mapa.json"), A = mp.a, FIM = 3.2;
const M = (t) => { if (t >= A.at(-1)[0]) return A.at(-1)[1] + t - A.at(-1)[0]; let i = 1; while (A[i][0] < t) i++; const [a, x] = A[i - 1], [b, y] = A[i]; return x + (y - x) * (t - a) / (b - a); };
const f = (t) => Math.round(M(t) * 30) / 30, orn = '<div class="orn"><i class="l"></i><svg viewBox="0 0 24 24"><path d="M12 0C12.9 7.6 16.4 11.1 24 12 16.4 12.9 12.9 16.4 12 24 11.1 16.4 7.6 12.9 0 12 7.6 11.1 11.1 7.6 12 0Z"/></svg><i class="r"></i></div>';
const out = fs.readFileSync("src.html", "utf8").replaceAll("{{FIM}}", FIM.toFixed(4)).replace(/data-start="([\d.]+)"( data-width="1080" data-height="1920")? data-duration="([\d.]+)"/g, (_, s, m, d) => { const a = f(+s), b = +s + +d > 45 ? mp.fim + FIM : f(+s + +d); return `data-start="${a.toFixed(4)}"${m || ""} data-duration="${(b - a).toFixed(4)}"`; })
  .replaceAll("{{WORDS}}", () => JSON.stringify(W)).replaceAll("{{MAPA}}", () => JSON.stringify(A)).replaceAll("{{ORN}}", () => orn).replaceAll("{{DUR}}", (mp.fim + FIM).toFixed(4));
fs.writeFileSync("public/index.html", out); console.log("ok", (mp.fim + FIM).toFixed(3));
