// Caricatura da apresentadora da Oud Club, em SVG por partes.
// Uso: personagem({ pose, boca, olhos, sobrancelha, inclina, olhar, balanco }) -> string <svg> com fundo transparente.
//   pose: acenar | apontar | perfume | vale | explicar | pensar
//   boca: sorriso | fechada | a | e | o | m | f      olhos: aberto | meio | piscada | feliz
// Funciona no navegador (window.personagem) e no Node (require).
(function (root) {
  const C = { pele: '#efbd9c', sombra: '#d9977a', luz: '#f9d3b8', cabelo: '#4a3226', cabeloEsc: '#2f1f18', cabeloLuz: '#76523a',
    mel: '#a8743f', loiro: '#d3a05c', loiroLuz: '#edc787', labio: '#c4646a', unha: '#a8717f', ouro: '#d0a044' };
  const caminho = (d, o) => `<path d="${d}" ${o}/>`;
  const linha = (d, cor, w, x = '') => caminho(d, `fill="none" stroke="${cor}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}`);

  // ---- mãos: origem no punho, dedos para cima (-y) ----
  function dedo(x1, y1, x2, y2, w = 21) {
    const a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;
    return linha(`M${x1} ${y1}L${x2} ${y2}`, C.sombra, w + 5) + linha(`M${x1} ${y1}L${x2} ${y2}`, C.pele, w) +
      `<ellipse cx="${x2}" cy="${y2}" rx="${w * .42}" ry="${w * .3}" fill="${C.unha}" transform="rotate(${a} ${x2} ${y2})"/>`;
  }
  const palma = `<path d="M-30 6C-42-30-44-62-38-84Q0-104 40-84C44-56 40-26 28 6Z" fill="${C.pele}"/>`;
  const anel = `<path d="M8-103q10-5 20 0" stroke="${C.ouro}" stroke-width="6" fill="none"/>`;
  const maos = {
    aberta: () => dedo(-28, -84, -46, -148) + dedo(-9, -90, -14, -168) + dedo(13, -90, 18, -164) + dedo(31, -82, 47, -140, 19) +
      dedo(-30, -30, -78, -78, 23) + palma + anel,
    aponta: () => dedo(-26, -80, -32, -172, 23) + palma + dedo(-4, -88, -4, -56, 23) + dedo(17, -86, 16, -55, 22) + dedo(35, -78, 33, -50, 19) + dedo(-34, -34, -2, -44, 23),
    segura: (obj) => palma + (obj || '') + dedo(40, -84, -10, -88, 22) + dedo(43, -62, -12, -65, 22) + dedo(41, -40, -9, -43, 21) + dedo(35, -20, -4, -22, 19) + dedo(-34, -36, -42, -98, 24),
  };
  const mao = (tipo, x, y, ang, esp = 1, obj) => `<g transform="translate(${x} ${y}) rotate(${ang}) scale(${esp} 1)">${maos[tipo](obj && esp < 0 ? `<g transform="scale(-1 1)">${obj}</g>` : obj)}</g>`;

  const frasco = `<g transform="translate(2 -76)">
    <rect x="-52" y="-62" width="104" height="150" rx="20" fill="url(#pVidro)" stroke="#a87a2c" stroke-width="4"/>
    <rect x="-40" y="-18" width="80" height="95" rx="13" fill="#c98a34" opacity=".55"/>
    <rect x="-18" y="-84" width="36" height="24" fill="#a87a2c"/><rect x="-32" y="-140" width="64" height="60" rx="10" fill="url(#pOuro)"/>
    <path d="M-38-46v66" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".65"/></g>`;
  const vale = `<g transform="translate(24 -168) rotate(-3)"><rect x="-160" y="-98" width="320" height="190" rx="10" fill="#fff" stroke="#dccfb8" stroke-width="3"/>
    <rect x="-146" y="-84" width="292" height="162" rx="6" fill="none" stroke="url(#pOuro)" stroke-width="3"/>
    <text x="0" y="-18" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-style="italic" font-size="44" fill="#a87a2c">vale-presente</text>
    <text x="0" y="24" text-anchor="middle" font-family="Geist,Arial,sans-serif" font-size="21" letter-spacing="7" fill="#4b4033">OUD CLUB</text></g>`;

  // ombro, cotovelo, punho; a manga entra entre o braço e o antebraço
  function braco(o, e, p, meioBraco) {
    const d1 = `M${o}L${e}`, d2 = `M${e}L${p}`, k = [e[0] + (o[0] - e[0]) * .2, e[1] + (o[1] - e[1]) * .2];
    return linha(d1, C.sombra, 78) + linha(d1, C.pele, 71) + meioBraco + linha(d2, C.sombra, 70) + linha(d2, C.pele, 63) + linha(`M${k}L${e}`, C.pele, 66);
  }
  const tatuagem = (x, y, a) => `<g transform="translate(${x} ${y}) rotate(${a})" fill="none" stroke="#5b4a48" stroke-width="4" stroke-linecap="round" opacity=".8">
    <path d="M-20-22C-6-20 2-8 4 6C10-8 18-16 26-16C22 0 14 12 2 18C-8 14-18-4-20-22Z" fill="#5b4a48" fill-opacity=".35"/><path d="M2 18C0 32-6 40-12 48M2 18C4 32 4 40 2 52M2 18C10 30 12 38 14 46"/></g>`;
  function relogio(p, e) {
    const [x, y] = p, [ex, ey] = e, a = Math.atan2(y - ey, x - ex) * 180 / Math.PI + 90, L = Math.hypot(x - ex, y - ey);
    const cx = x + (ex - x) * 38 / L, cy = y + (ey - y) * 38 / L;
    return `<g transform="translate(${cx} ${cy}) rotate(${a})"><rect x="-38" y="-15" width="76" height="30" rx="9" fill="#1d1d20"/><circle r="27" fill="#1d1d20"/><circle r="20" fill="#34343a"/><path d="M0 0V-12M0 0L9 5" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>`;
  }

  // E = lado esquerdo da tela, D = lado direito (relógio e tatuagem). Mão: [tipo, ângulo, espelho, objeto]
  const poses = {
    acenar:   { E: [[262, 900], [196, 1120], [330, 1275]], mE: ['segura', 52, 1], D: [[738, 900], [872, 1070], [884, 850]], mD: ['aberta', 8, -1] },
    apontar:  { E: [[262, 900], [150, 1060], [130, 850]], mE: ['aponta', -4, -1], D: [[738, 900], [808, 1120], [680, 1270]], mD: ['segura', -55, -1] },
    perfume:  { E: [[262, 900], [156, 1100], [286, 1170]], mE: ['segura', 6, 1, frasco], D: [[738, 900], [860, 1080], [720, 1150]], mD: ['aponta', -62, 1] },
    vale:     { E: [[262, 900], [196, 1120], [330, 1275]], mE: ['segura', 52, 1], D: [[738, 900], [858, 1120], [716, 1250]], mD: ['segura', -4, -1, vale] },
    explicar: { E: [[262, 900], [150, 1090], [126, 955]], mE: ['aberta', -28, -1], D: [[738, 900], [850, 1090], [874, 955]], mD: ['aberta', 28, 1] },
    pensar:   { E: [[262, 900], [230, 1160], [470, 1180]], mE: ['segura', 78, 1], D: [[738, 900], [800, 1130], [648, 890]], mD: ['aponta', -28, 1] },
  };

  // ---- cachos: fitas onduladas que vão do castanho ao loiro ----
  function cacho(x, y, dx, h, amp, w, cor, luz, fase = 1) {
    let d = `M${x} ${y}`; const n = 6;
    for (let i = 1; i <= n; i++) {
      const y0 = y + h * (i - 1) / n, y1 = y + h * i / n, x1 = x + dx * i / n, s = (i % 2 ? 1 : -1) * fase * amp;
      d += `C${x1 + s} ${y0 + h / n * .25} ${x1 + s} ${y0 + h / n * .75} ${x1} ${y1}`;
    }
    return linha(d, cor, w) + linha(d, luz, w * .22, 'opacity=".6" transform="translate(-4 -2)"');
  }
  function rabo(b) {
    return `<g transform="rotate(${b * 2.2} 668 470)">
      <path d="M640 380C730 380 800 470 812 590C850 680 868 780 838 880C822 950 770 985 730 960C690 940 668 860 672 760C640 660 610 500 640 380Z" fill="url(#pRabo)"/>` +
      cacho(690, 430, 122, 500, 30, 34, 'url(#pRabo)', C.loiroLuz) + cacho(672, 460, 34, 500, 28, 38, 'url(#pRabo)', C.loiro, -1) +
      cacho(700, 480, 76, 540, 30, 36, 'url(#pRabo)', C.loiroLuz, 1) + cacho(660, 480, 0, 410, 24, 30, 'url(#pRabo)', C.loiro, 1) +
      cacho(720, 560, 130, 330, 28, 24, 'url(#pRabo)', C.loiroLuz, -1) + cacho(735, 470, 120, 400, 32, 34, 'url(#pRabo)', C.loiro, 1) + cacho(745, 640, 20, 360, 26, 26, 'url(#pRabo)', C.loiroLuz, -1) + `</g>`;
  }

  // ---- rosto ----
  function olho(cx, lado, tipo, olhar) {
    const cy = 452, id = 'olho' + (lado < 0 ? 'E' : 'D');
    if (tipo === 'feliz' || tipo === 'piscada') {
      const k = tipo === 'feliz' ? -30 : 16, y = tipo === 'feliz' ? cy + 12 : cy + 8;
      return linha(`M${cx - 45} ${y}Q${cx} ${y + k * 1.5} ${cx + 45} ${y}`, C.cabeloEsc, 9) + linha(`M${cx + lado * 45} ${y}l${lado * 13} -9`, C.cabeloEsc, 7) +
        (tipo === 'feliz' ? linha(`M${cx - 30} ${cy + 34}Q${cx} ${cy + 42} ${cx + 30} ${cy + 34}`, C.sombra, 4, 'opacity=".6"') : '');
    }
    const t = tipo === 'meio' ? 20 : 35, b = 24;
    const f = `M${cx - 48} ${cy + 6}C${cx - 30} ${cy - t} ${cx + 28} ${cy - t} ${cx + 48} ${cy + 4}C${cx + 28} ${cy + b + 6} ${cx - 28} ${cy + b + 6} ${cx - 48} ${cy + 6}Z`;
    const ix = cx + olhar * 11;
    return `<clipPath id="${id}"><path d="${f}"/></clipPath><path d="${f}" fill="#fff"/><g clip-path="url(#${id})"><circle cx="${ix}" cy="${cy}" r="27" fill="#6b4329"/><circle cx="${ix}" cy="${cy + 5}" r="19" fill="#8d5c37"/><circle cx="${ix}" cy="${cy}" r="13" fill="#21140e"/><path d="M${cx - 50} ${cy - 34}h100v14q-50-10-100 14z" fill="#7a4a3a" opacity=".22"/></g>
      <circle cx="${ix + 9}" cy="${cy - 9}" r="6.5" fill="#fff"/>` +
      linha(`M${cx - 48} ${cy + 6}C${cx - 30} ${cy - t} ${cx + 28} ${cy - t} ${cx + 48} ${cy + 4}`, C.cabeloEsc, 8) +
      linha(`M${cx + lado * 48} ${cy + 4}l${lado * 14} -11M${cx + lado * 40} ${cy - 7}l${lado * 13} -13`, C.cabeloEsc, 5) +
      linha(`M${cx - 40} ${cy - t + 4}Q${cx} ${cy - t - 15} ${cx + 42} ${cy - t + 3}`, C.sombra, 5, 'opacity=".85"');
  }
  function boca(t) {
    const x = 480, y = 622;
    const aberta = (d, dentes, lingua) => `<clipPath id="pBoca"><path d="${d}"/></clipPath><path d="${d}" fill="#6d2430"/><g clip-path="url(#pBoca)">${lingua}${dentes}</g>` + linha(d, C.labio, 12);
    const lg = (cy, rx = 48) => `<ellipse cx="${x}" cy="${cy}" rx="${rx}" ry="27" fill="#dd7d80"/>`;
    const covinhas = linha(`M${x - 116} ${y - 30}q-14 20 -4 42M${x + 116} ${y - 30}q14 20 4 42`, C.sombra, 5, 'opacity=".75"');
    switch (t) {
      case 'fechada': return linha(`M${x - 76} ${y - 4}Q${x} ${y + 44} ${x + 78} ${y - 12}`, C.labio, 13) + linha(`M${x - 28} ${y + 42}Q${x} ${y + 50} ${x + 28} ${y + 42}`, C.sombra, 5, 'opacity=".5"') + covinhas;
      case 'a': return aberta(`M${x - 74} ${y - 14}Q${x} ${y - 30} ${x + 74} ${y - 14}Q${x + 62} ${y + 72} ${x} ${y + 74}Q${x - 62} ${y + 72} ${x - 74} ${y - 14}Z`, `<path d="M${x - 80} ${y - 34}h160v34q-80 14-160 0z" fill="#fff"/>`, lg(y + 66));
      case 'e': return aberta(`M${x - 88} ${y - 12}Q${x} ${y - 22} ${x + 88} ${y - 12}Q${x + 62} ${y + 44} ${x} ${y + 46}Q${x - 62} ${y + 44} ${x - 88} ${y - 12}Z`, `<path d="M${x - 92} ${y - 30}h184v36q-92 16-184 0z" fill="#fff"/>`, lg(y + 46)) + covinhas;
      case 'o': return aberta(`M${x} ${y - 24}C${x + 50} ${y - 24} ${x + 50} ${y + 60} ${x} ${y + 60}C${x - 50} ${y + 60} ${x - 50} ${y - 24} ${x} ${y - 24}Z`, '', lg(y + 62, 34));
      case 'm': return linha(`M${x - 62} ${y + 8}Q${x} ${y + 17} ${x + 62} ${y + 6}`, C.labio, 17) + linha(`M${x - 58} ${y + 8}Q${x} ${y + 15} ${x + 58} ${y + 7}`, '#9c454f', 4);
      case 'f': return aberta(`M${x - 60} ${y - 6}Q${x} ${y - 16} ${x + 60} ${y - 6}Q${x + 40} ${y + 28} ${x} ${y + 28}Q${x - 40} ${y + 28} ${x - 60} ${y - 6}Z`, `<path d="M${x - 70} ${y - 24}h140v42h-140z" fill="#fff"/>`, '');
      default: return aberta(`M${x - 104} ${y - 28}Q${x} ${y + 2} ${x + 104} ${y - 28}Q${x + 80} ${y + 66} ${x} ${y + 68}Q${x - 80} ${y + 66} ${x - 104} ${y - 28}Z`,
        `<path d="M${x - 110} ${y - 40}h220v50q-110 46-220 0z" fill="#fff"/><path d="M${x} ${y - 14}v44M${x - 34} ${y - 16}v42M${x + 34} ${y - 16}v42M${x - 64} ${y - 20}v36M${x + 64} ${y - 20}v36" stroke="#e4dcd8" stroke-width="3"/>`, lg(y + 66)) + covinhas;
    }
  }
  const argola = (x, y) => `<g fill="none" stroke="url(#pOuro)" stroke-width="7"><circle cx="${x}" cy="${y}" r="19"/><circle cx="${x + 5}" cy="${y - 4}" r="12" stroke-width="5"/></g>`;

  function cabeca(o) {
    const s = o.sobrancelha || 0;
    return `<path d="M232 470C196 250 300 122 482 118C668 118 764 256 730 474C722 540 690 560 480 560C270 560 240 540 232 470Z" fill="url(#pCab)"/>
      <path d="M264 462C224 436 206 476 220 520C230 556 256 570 276 552Z" fill="${C.pele}"/><path d="M700 462C740 436 758 476 744 520C734 556 708 570 688 552Z" fill="${C.pele}"/>` +
      linha('M252 482q-20-2-14 36M712 482q20-2 14 36', C.sombra, 5) + argola(238, 574) + argola(724, 574) +
      `<path d="M262 430C262 268 350 204 482 204C614 204 702 268 702 430C704 560 664 668 586 734C530 780 434 780 378 734C300 668 260 560 262 430Z" fill="url(#pRosto)"/>
      <path d="M262 436C250 290 330 186 482 182C634 186 714 290 702 436C694 330 640 236 482 228C324 236 270 330 262 436Z" fill="${C.cabelo}"/>` +
      ['M330 262C370 180 430 150 500 146', 'M296 316C320 210 400 152 470 138', 'M634 262C610 200 560 160 510 148', 'M676 330C660 230 610 170 550 146', 'M410 224C430 190 460 168 500 160'].map(d => linha(d, C.cabeloLuz, 5, 'opacity=".55"')).join('') +
      linha('M276 440q-14 26 -6 54M688 440q14 26 6 54', C.cabelo, 5) +
      `<ellipse cx="330" cy="560" rx="48" ry="32" fill="#ea8f7c" opacity=".38"/><ellipse cx="632" cy="560" rx="48" ry="32" fill="#ea8f7c" opacity=".38"/>` +
      olho(378, -1, o.olhos, o.olhar) + olho(584, 1, o.olhos, o.olhar) +
      `<g fill="#5a3b2a" transform="translate(0 ${-s})"><path d="M438 392C410 368 360 360 312 388C308 392 310 398 316 396C360 382 404 388 434 410C444 412 446 400 438 392Z"/><path d="M524 392C552 368 602 360 650 388C654 392 652 398 646 396C602 382 558 388 528 410C518 412 516 400 524 392Z"/></g>` +
      linha('M494 462C500 500 520 530 516 548C512 566 494 568 482 568C468 568 450 564 448 548', C.sombra, 7) + `<ellipse cx="474" cy="534" rx="11" ry="15" fill="#fff" opacity=".35"/>` +
      boca(o.boca) + linha('M456 728Q480 737 504 728', C.sombra, 5, 'opacity=".55"');
  }

  const defs = `<defs>
    <linearGradient id="pOuro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1d690"/><stop offset=".55" stop-color="#c89b45"/><stop offset="1" stop-color="#9a7124"/></linearGradient>
    <linearGradient id="pVidro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdf3dc"/><stop offset="1" stop-color="#e2b768"/></linearGradient>
    <linearGradient id="pCab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d4030"/><stop offset="1" stop-color="${C.cabeloEsc}"/></linearGradient>
    <linearGradient id="pRabo" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="980"><stop offset="0" stop-color="${C.cabeloEsc}"/><stop offset=".35" stop-color="#7a5232"/><stop offset=".7" stop-color="${C.mel}"/><stop offset="1" stop-color="${C.loiro}"/></linearGradient>
    <radialGradient id="pRosto" cx=".42" cy=".4" r=".7"><stop offset="0" stop-color="${C.luz}"/><stop offset=".65" stop-color="${C.pele}"/><stop offset="1" stop-color="#e2a585"/></radialGradient>
    <linearGradient id="pCam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ebe8e6"/></linearGradient></defs>`;

  function personagem(op = {}) {
    const o = Object.assign({ pose: 'acenar', boca: 'sorriso', olhos: 'aberto', sobrancelha: 0, inclina: 0, olhar: 0, balanco: 0 }, op);
    const P = poses[o.pose] || poses.acenar, meio = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
    const tp = meio(P.D[0], P.D[1], .76), ta = Math.atan2(P.D[1][1] - P.D[0][1], P.D[1][0] - P.D[0][0]) * 180 / Math.PI - 90;
    const incl = `transform="rotate(${o.inclina} 480 770)"`;
    const manga = (l) => `<g ${l > 0 ? 'transform="translate(1000 0) scale(-1 1)"' : ''}><path d="M330 822C250 832 196 880 170 984C196 1012 246 1022 306 1010C334 960 346 890 330 822Z" fill="#fff" stroke="#d9d4d0" stroke-width="4" stroke-linejoin="round"/>` +
      linha('M300 856C262 892 234 940 224 1000M322 872C296 916 278 960 272 1006', '#d9d4d0', 4) + `</g>`;
    const bracoE = braco(...P.E, manga(-1)) + mao(P.mE[0], ...P.E[2], P.mE[1], P.mE[2], P.mE[3]);
    const bracoD = braco(...P.D, manga(1)) + (o.pose === 'explicar' ? '' : tatuagem(tp[0], tp[1], ta)) + mao(P.mD[0], ...P.D[2], P.mD[1], P.mD[2], P.mD[3]) + relogio(P.D[2], P.D[1]);
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1500">${defs}
      <g ${incl}>${rabo(o.balanco)}</g>
      <path d="M326 1370L300 1520H700L674 1370Z" fill="#6f93b8"/>${linha('M500 1400V1520', '#557799', 5)}
      <path d="M404 690V850Q500 930 580 850V690Z" fill="${C.pele}"/><path d="M404 742Q490 830 580 742V782Q490 868 404 782Z" fill="${C.sombra}" opacity=".55"/>
      <path d="M396 806C340 812 300 830 276 862C300 1010 312 1200 300 1392Q500 1436 700 1392C688 1200 700 1010 724 862C700 830 650 812 588 806C578 900 408 900 396 806Z" fill="url(#pCam)" stroke="#d9d4d0" stroke-width="4"/>
      <path d="M396 806C408 900 578 900 588 806L578 800Q560 872 490 874Q420 872 406 800Z" fill="${C.pele}"/>${linha('M396 806C408 912 578 912 588 806', '#fff', 17)}${linha('M388 810C402 926 584 926 597 810', '#d9d4d0', 4)}
      ${linha('M418 792Q450 862 492 868Q534 862 568 792', C.ouro, 3.5)}<circle cx="492" cy="870" r="6" fill="${C.ouro}"/>
      ${linha('M352 1120Q372 1200 360 1300M650 1080Q632 1180 644 1290', '#dcd7d3', 5)}
      <g ${incl}>${cabeca(o)}</g>
      ${bracoE}${bracoD}</svg>`;
  }
  personagem.poses = Object.keys(poses);
  if (typeof module !== 'undefined') module.exports = personagem; root.personagem = personagem;
})(typeof window !== 'undefined' ? window : globalThis);
