// The windows of this app on the page. How they look (the frame, Back, the cross, the question, the notice, the explanation, the bar at the bottom) comes from huisstijl_pro.js, which is taken over from Batterijplan Pro;
// this file only opens and closes them, keeps what is being typed, and gives the colours.

// ---- the colours, in one place. A dark theme is dark blue; a light theme has the colours of Home Assistant. "ha": the switch Follow the colours of Home Assistant.
const MC_KLEUR_DONKER = { cy: "#06b6d4", aan: "#0e7490", groen: "#66bb6a", or: "#ff9800", rood: "#ef5350", pa: "#b388ff", info: "#8ab4f8", eigen: "#22d3ee", duim: "#f8fafc" };
const MC_HA = { kaart: "var(--ha-card-background,var(--card-background-color,#1c1c1c))", tekst: "var(--primary-text-color,#e1e1e1)", ged: "var(--secondary-text-color,#9b9b9b)", lijn: "var(--divider-color,rgba(148,163,184,.25))", link: "var(--primary-color,#03a9f4)" };
const MC_KLEUREN = {
  blauw: { ...MC_KLEUR_DONKER, bord: MCP.BLAUW["--mcp-bord"], kaart: MCP.BLAUW["--mcp-kaart"], vak: MCP.BLAUW["--mcp-vlak"], tekst: MCP.BLAUW["--mcp-tekst"], ged: MCP.BLAUW["--mcp-gedempt"], lijn: MCP.BLAUW["--mcp-lijn"], fijn: "rgba(148,163,184,.15)", link: MCP.BLAUW["--mcp-accent"] },
  ha: { ...MC_KLEUR_DONKER, ...MC_HA, bord: "var(--primary-background-color,#111)", vak: "color-mix(in srgb,var(--primary-text-color,#e1e1e1) 6%,var(--card-background-color,#1c1c1c))", fijn: "rgba(148,163,184,.15)" },
  licht: { ...MC_HA, bord: "var(--primary-background-color,#fafafa)", kaart: "var(--ha-card-background,var(--card-background-color,#ffffff))", vak: "color-mix(in srgb,var(--primary-text-color,#212121) 6%,var(--card-background-color,#ffffff))", tekst: "var(--primary-text-color,#212121)", ged: "var(--secondary-text-color,#5f6368)",
    lijn: "var(--divider-color,#d0d4da)", fijn: "rgba(148,163,184,.15)", cy: MCP.LICHT["--mcb-cyaan"], aan: "#0e7490", groen: MCP.LICHT["--mcb-groentekst"], or: "#b45309", rood: "#c62828", pa: MCP.LICHT["--mcb-paars"], info: MCP.LICHT["--mcb-info"], eigen: MCP.LICHT["--mcb-cyaan"], link: MCP.LICHT["--mcb-link"], duim: "#475569" },
};
// The same colours under the names the cards use
const MC_KAART_KLEUREN = {
  blauw: { bg: MC_KLEUREN.blauw.kaart, box: MC_KLEUREN.blauw.vak, panel: "#253041", note: MC_KLEUREN.blauw.vak, line: MC_KLEUREN.blauw.lijn, edge: "#0e7490", pillLine: MC_KLEUREN.blauw.lijn, pillOn: "#0e7490", pillText: "#ffffff",
    text: "#e5e7eb", soft: "#cbd5e1", muted: "#9ca3af", dim: "#8b95a5", grid: "rgba(148,163,184,.15)", green: "#66bb6a", orange: "#ff9800", red: "#ef5350", blue: "#8ab4f8" },
  licht: { bg: "#ffffff", box: "#f3f4f6", panel: "#f6f7f9", note: "#fff6e8", line: "#e0e3e7", edge: "#0e7490", pillLine: "#d0d4da", pillOn: "#0e7490", pillText: "#ffffff",
    text: "#1f2328", soft: "#3c4043", muted: "#5f6368", dim: "#80868b", grid: "#e9ecef", green: "#2e7d32", orange: "#e65100", red: "#d32f2f", blue: "#1976d2" },
};
MC_KAART_KLEUREN.ha = { ...MC_KAART_KLEUREN.blauw, bg: MC_KLEUREN.ha.kaart, box: MC_KLEUREN.ha.vak, panel: MC_KLEUREN.ha.vak, note: MC_KLEUREN.ha.vak, line: MC_KLEUREN.ha.lijn, pillLine: MC_KLEUREN.ha.lijn, text: MC_KLEUREN.ha.tekst, soft: MC_KLEUREN.ha.tekst,
  muted: MC_KLEUREN.ha.ged, dim: MC_KLEUREN.ha.ged, grid: MC_KLEUREN.ha.fijn };

// What every screen has to know of the settings for the whole app, also for somebody who is no administrator: told by the integration, now and when it changes. An older monitor says nothing: the standard.
const mcApp = { volg: false, temp: null, conn: null, luister: new Set() };
function mcAppVolg(hass, keer) {
  const conn = hass && hass.connection;
  if (!conn || !conn.subscribeMessage || (mcApp.conn === conn && !keer)) return;
  mcApp.conn = conn;
  Promise.resolve(conn.subscribeMessage((m) => {
    mcApp.volg = !!(m && m.volg_ha_kleuren);
    mcApp.temp = !!(m && m.celtemperatuur);
    mcApp.luister.forEach((f) => f());
  }, { type: `${MC_DOMAIN}/app` })).catch(() => { if ((keer || 0) < 5) setTimeout(() => mcAppVolg(hass, (keer || 0) + 1), 10000); }); // the integration is still starting
}

// Which colours: light, dark blue, or dark with the colours of Home Assistant
function mcStand(hass) {
  return mcDark(hass) ? (mcApp.volg ? "ha" : "blauw") : "licht";
}

// The colours as variables of our own: those of the taken-over code and those of our own content. Never a variable of Home Assistant itself.
const mcKleurLijst = (stand) => ({ ...(stand === "blauw" ? MCP.BLAUW : {}), ...(stand === "licht" ? MCP.LICHT : {}), ...Object.fromEntries(Object.entries(MC_KLEUREN[stand]).map(([k, v]) => [`--mcm-${k}`, v])) });
function mcVars(stand) {
  return `${Object.entries(mcKleurLijst(stand)).map(([k, v]) => `${k}:${v}`).join(";")};color-scheme:${stand === "licht" ? "light" : "dark"}`;
}
// The same for something the taken-over code puts on the page itself
function mcKleed(el, stand) { if (el) Object.entries(mcKleurLijst(stand)).forEach(([k, v]) => el.style.setProperty(k, v)); return el; }
const mcLicht = (stand) => (stand === "licht" ? " licht" : "");
const mcKies = (t, lang) => t[lang === "nl" ? 0 : lang === "de" ? 2 : 1]; // [Dutch, English, German]

// The background of the dashboard, only on the dashboard of this app itself. The variables are set on that board alone: the theme of Home Assistant does not change.
const MC_BORD = { "--lovelace-background": "#111827", background: "#111827", "--ha-card-background": "#1f2937", "--card-background-color": "#1f2937", "--ha-card-border-color": "rgba(148,163,184,.25)", "--primary-text-color": "#e5e7eb", "--secondary-text-color": "#9ca3af" };
let mcBordEl = null, mcBordKlok = null;
function mcEigenBord() {
  if (typeof document === "undefined" || !document.querySelector) return null;
  const in1 = (el, q) => (el && el.shadowRoot && el.shadowRoot.querySelector(q)) || null;
  const root = in1(in1(in1(document.querySelector("home-assistant"), "home-assistant-main"), "ha-panel-lovelace"), "hui-root");
  const c = root && root.lovelace && (root.lovelace.rawConfig || root.lovelace.config);
  return c && c.strategy && /marstek-capacity$/.test(c.strategy.type || "") ? in1(root, "hui-view-container,#view") : null;
}
function mcBord(hass) {
  clearTimeout(mcBordKlok);
  const el = mcStand(hass) === "blauw" ? mcEigenBord() : null;
  if (mcBordEl && mcBordEl !== el) Object.keys(MC_BORD).forEach((k) => mcBordEl.style.removeProperty(k));
  if (el) Object.entries(MC_BORD).forEach(([k, v]) => { if (el.style.getPropertyValue(k) !== v) el.style.setProperty(k, v); });
  mcBordEl = el;
  if (el) mcBordKlok = setTimeout(() => { const ha = document.querySelector("home-assistant"); mcBord((ha && ha.hass) || hass); }, 1000); // until another board is on the screen
}

// ---- windows
// Draw again without replacing what is already there: only what differs is changed. A list that is open, a half typed number or date, the place in a text, what is scrolled and the button under
// a finger stay, also when new values come in at that moment (24-12-2026).
const MC_MERK = ["d", "a", "b", "c", "q", "regel", "bat", "veld", "klap", "laag", "tegel", "check", "sensor", "soort", "kiezer", "lijst", "mc", "mcKop", "mcIn"]; // what makes a part the same part as before
const mcMerk = (e) => (e.nodeType === 1 ? `${e.tagName}|${e.id}|${MC_MERK.map((k) => (e.dataset && !(k === "b" && e.getAttribute("role") === "switch") && e.dataset[k]) || "").join("|")}|${e.type || ""}` : `#${e.nodeType}`);
const mcEigenMerk = (e) => e.nodeType === 1 && (!!e.id || MC_MERK.some((k) => e.dataset && e.dataset[k])); // it can be told from the parts next to it
function mcWerkBij(oud, nieuw) {
  const actief = oud.getRootNode().activeElement;
  const el = (o, n) => {
    const bezig = o === actief && /^(INPUT|SELECT|TEXTAREA)$/.test(o.tagName);
    for (const a of [...o.attributes]) if (!n.hasAttribute(a.name)) o.removeAttribute(a.name);
    for (const a of n.attributes) if (o.getAttribute(a.name) !== a.value && !(bezig && a.name === "value")) o.setAttribute(a.name, a.value);
    if (o.tagName === "TEXTAREA") { if (!bezig && o.value !== n.value) o.value = n.value; return; }
    if (o.tagName === "SELECT") {
      if ([...o.options].map((x) => `${x.value}|${x.text}`).join() !== [...n.options].map((x) => `${x.value}|${x.text}`).join()) o.innerHTML = n.innerHTML;
      if (!(bezig && o.mcBezig) && o.value !== n.value) o.value = n.value; // mcBezig: somebody is choosing in it
      return;
    }
    if (o.tagName === "INPUT") { if (!(bezig && /^date/.test(o.type) && !o.value) && o.value !== n.value) o.value = n.value; return; }
    kinderen(o, n);
  };
  const kinderen = (o, n) => {
    let x = o.firstChild;
    for (const y of [...n.childNodes]) {
      let z = x;
      while (z && mcMerk(z) !== mcMerk(y)) z = z.nextSibling;
      // not there yet, or what stands in between is still needed further on: put the new one here
      if (z && z !== x) {
        const straks = new Set([...n.childNodes].slice([...n.childNodes].indexOf(y) + 1).map(mcMerk));
        for (let t = x; t !== z; t = t.nextSibling) if (mcEigenMerk(t) && straks.has(mcMerk(t))) { z = null; break; } // an open list of sensors stays when a warning comes in above it
      }
      if (!z) { o.insertBefore(y, x); continue; }
      while (x !== z) { const weg = x; x = x.nextSibling; weg.remove(); }
      if (x.nodeType === 1) el(x, y); else if (x.nodeValue !== y.nodeValue) x.nodeValue = y.nodeValue;
      x = x.nextSibling;
    }
    while (x) { const weg = x; x = x.nextSibling; weg.remove(); }
  };
  kinderen(oud, nieuw);
}

const mcActief = () => { let a = document.activeElement; while (a && a.shadowRoot && a.shadowRoot.activeElement) a = a.shadowRoot.activeElement; return a; };

// ---- what lies on top of what. The back button of the browser or the phone and Esc close only what is on top; back never leaves the dashboard while something is open: together the windows have one place in the history.
// a layer: {stap(): close it or go one step back in it, eigenEsc: it has its own Esc}
const mcLagen = [];
let mcTerug = false; // our own step back in the history is on its way
const mcStaat = () => history.state && history.state.mcVenster;
const mcOpPlek = () => { if (!mcStaat()) history.pushState({ mcVenster: true }, "", location.href); };
const mcPop = () => {
  if (mcTerug) mcTerug = false; else if (mcLagen.length) mcLagen[mcLagen.length - 1].stap();
  if (mcLagen.length) mcOpPlek(); else window.removeEventListener("popstate", mcPop);
};
const mcEsc1 = (e) => {
  const top = mcLagen[mcLagen.length - 1];
  if (e.key !== "Escape" || e.defaultPrevented || !top || top.eigenEsc) return;
  e.preventDefault();
  e.stopPropagation();
  top.stap(true);
};
function mcLaagOp(laag) {
  if (!mcLagen.length) { window.addEventListener("popstate", mcPop); document.addEventListener("keydown", mcEsc1); }
  mcLagen.push(laag);
  if (!mcTerug) mcOpPlek();
  return laag;
}
function mcLaagAf(laag) {
  const i = mcLagen.indexOf(laag);
  if (i < 0) return;
  mcLagen.splice(i, 1);
  if (mcLagen.length) return;
  document.removeEventListener("keydown", mcEsc1);
  setTimeout(() => { // another window may take the place of this one
    if (mcLagen.length || mcTerug) return;
    if (!mcStaat()) { window.removeEventListener("popstate", mcPop); return; }
    mcTerug = true;
    setTimeout(() => { mcTerug = false; }, 1000);
    history.back();
  }, 0);
}
const mcFocus = (el) => { if (el && el.isConnected && el.focus) el.focus({ preventScroll: true }); };

// One window on the page itself (never inside a card: there the clock of a phone lies over it). Back, the cross, a tap next to it, Esc and the back button all work.
// o: {soort: "raam" (the window of a button), "ems" (the window of the dot) or "tegel" (the window of a tile, on top of the window Settings), lang, luister(root): adds listeners,
//     terug(): one step back inside the window (true when there was one), dicht(): it was closed, voor(): false = it stays open}
class McVenster {
  constructor(o) {
    this.o = o;
    this.soort = o.soort || "raam";
    this.van = mcActief();
    if (this.soort !== "tegel") {
      if (window.__mcVenster) window.__mcVenster.sluit(true);
      window.__mcVenster = this;
    }
    this.host = document.createElement("div");
    this.host.setAttribute(this.soort === "tegel" ? "data-mc-tegel" : "data-mc-venster", "");
    this.root = this.host.attachShadow({ mode: "open" });
    // Next to the window closes it, but only when it was pressed and let go there: a text that is selected with the mouse may begin or end there. Back and the cross have a mark of their own (data-mc-kop) that is
    // used nowhere else: a click on a field once closed the window (24-12-2026).
    this.root.addEventListener("click", (e) => {
      const k = e.target.closest && e.target.closest("[data-mc-kop]");
      if (k) { if (k.dataset.mcKop === "terug") this.stap(); else this.klaar(); }
    });
    if (o.luister) o.luister(this.root);
    this.laag = mcLaagOp({ stap: (esc) => this.stap(esc) });
    document.body.appendChild(this.host);
  }

  // One step back; true when the window is still open
  stap(esc) {
    if (this.o.terug && this.o.terug(esc)) return true;
    return !this.klaar();
  }

  // Close it, unless what is being typed is not right
  klaar() {
    if (this.o.voor && this.o.voor() === false) return false;
    this.sluit();
    return true;
  }

  // volgt: another window takes the place of this one
  sluit(volgt) {
    if (this.weg) return;
    this.weg = true;
    mcLaagAf(this.laag);
    this.host.remove();
    if (window.__mcVenster === this) window.__mcVenster = null;
    if (!volgt) mcFocus(this.van);
    if (this.o.dicht) this.o.dicht();
  }

  // titel: for a screen reader; key: another key is another page of the window, which starts at the top; html: what is in it (for a tile: the window as _tegelvenster makes it)
  teken(o) {
    const nieuw = !this.root.firstChild || this.key !== o.key, lang = this.o.lang;
    this.key = o.key;
    this.host.setAttribute("style", `${this.soort === "tegel" ? `position:fixed;inset:0;z-index:${MCP.Z_POP};` : ""}${mcVars(o.stand)}`);
    const knop = (k, tekst, naam) => `<button class="mcp-tik" data-mc-kop="${k}"${naam ? ` title="${mcEsc(naam)}" aria-label="${mcEsc(naam)}"` : ""} style="font:inherit;background:none;margin:0;${MCP.RAAM.pil}">${tekst}</button>`;
    const html = this.soort === "tegel" ? `<style>${MCP.IN_CSS}${o.css || ""}</style>${o.html}`
      : this.soort === "ems" ? `<style>${o.css || ""}</style><div data-mc-naast style="${MCP.RAAM.scherm}">${o.html}</div>`
        : `<style>${MCP.TIK}${o.css || ""}</style><div data-mc-naast style="${MCP.RAAM.scherm}"><div data-mc-paneel role="dialog" aria-modal="true" aria-label="${mcEsc(o.titel)}" style="${MCP.RAAM.paneel};box-sizing:content-box;text-align:left${o.breed ? `;max-width:${o.breed}px` : ""}">
<div data-mc-balkje class="mcp-balk" style="${MCP.RAAM.balk}">${knop("terug", `‹ ${mcEsc(o.terug || mcKies(MCP.WOORD.terug, lang))}`)}${knop("dicht", "✕", mcKies(MCP.WOORD.sluiten, lang))}</div><div data-mc-in>${o.html}</div></div></div>`;
    this.tekent = true; // what is taken away while drawing loses the focus: that is nobody's doing
    if (nieuw) this.root.innerHTML = html;
    else { const t = document.createElement("template"); t.innerHTML = html; mcWerkBij(this.root, t.content); }
    this.tekent = false;
    if (nieuw) { // on the element itself, as in Batterijplan Pro: an iPhone gives no click for a tap on something that does not listen itself
      const vlak = this.root.querySelector(this.soort === "tegel" ? ".pop" : "[data-mc-naast]");
      MCP.let_op_naast(vlak);
      vlak.addEventListener("click", (e) => { if (MCP.naast(vlak, e)) this.klaar(); });
    }
    if (nieuw) mcFocus(this.root.querySelector("[data-mc-kop]"));
  }
}

// The buttons of huisstijl_pro.js, for a window that has not the rest of that style
const MC_KNOP_CSS = MCP.IN_CSS.match(/\.btns?(\.[lt])?(\[disabled\])?\{[^}]*\}/g).join("") + "button{font:inherit;color:inherit}";

// What a window to look at holds: a card with an edge, as in the windows of the suite, with the title in it. i: the (i) next to the title, when there is one
function mcKijk(titel, html, stand, i) {
  return `${MCP.HAKAART}<style>${MCP.IN_CSS}${MCP.KAART_CSS}.ind>h3:not(:first-child){font-size:14px;margin:14px 0 6px}</style><ha-card><div class="ind${mcLicht(stand)}"><h3>${mcEsc(titel)}${i || ""}</h3>${html}</div></ha-card>`;
}

// The question before a button changes more than one thing. Cancel is the standard: it has the focus, and Esc, the cross and a tap next to it are Cancel too.
// o: {lang, stand, kop, tekst: [lines], rijen: [[name, new, old]], ja, extra: another answer, rood}. Gives a promise: "ja", "extra" or "".
function mcVraag(o) {
  return new Promise((klaar) => {
    const van = mcActief(), nu = mcKies(MCP.WOORD.nuT, o.lang), rijen = (o.rijen || []).map((r) => `${r[0]}${mcKies(MCP.ZIN.wordt, o.lang)}${r[1]}${r[2] === undefined || r[2] === "" ? "" : ` (${nu} ${r[2]})`}`);
    const v = MCP.vraagVenster({ L: MCP.uiL(o.lang), licht: o.stand === "licht", kop: o.kop, tekst: o.tekst, rijen: rijen.length ? () => rijen : null, ja: o.ja, extra: o.extra, rood: o.rood, klaar: (a) => { mcLaagAf(laag); mcFocus(van); klaar(a || ""); } });
    const laag = mcLaagOp({ stap: () => v.dicht(false), eigenEsc: true });
    mcKleed(document.querySelector("[data-mc-vraag]"), o.stand);
  });
}

// The explanation behind (i)
function mcUitleg(lang, stand, titel, tekst) {
  const van = mcActief(), sc = mcKleed(MCP.infoVenster({ terug: mcKies(MCP.WOORD.terug, lang) }, titel, tekst), stand), weg = sc.remove.bind(sc), knop = sc.querySelector(".terug");
  const laag = mcLaagOp({ stap: () => knop.click(), eigenEsc: true });
  sc.remove = () => { weg(); mcLaagAf(laag); mcFocus(van); };
  mcFocus(knop);
}

// Something was refused, or there was no answer: said on the page itself, also when the window is closed already. fout: the error of Home Assistant, "geen" (no connection, nothing was sent) or "stil" (no answer yet)
function mcMelding(lang, stand, wat, fout) {
  MCP.zeg(lang, [wat], fout === "geen" ? { geen: true } : fout === "stil" ? { stil: true } : fout, !!document.querySelector("[data-mc-balk]"));
  mcKleed(document.querySelector("[data-mc-melding]"), stand);
}

// The bar at the bottom: what was changed, with Undo when it can be undone. On the page itself, so it is still there when the window is closed.
let mcBalkKlok = null;
function mcBalkWeg() {
  document.querySelectorAll("[data-mc-balk]").forEach((x) => x.remove());
  document.querySelectorAll("[data-mc-tegel]").forEach((x) => { const p = x.shadowRoot.querySelector(".pop"); if (p) p.classList.remove("metbalk"); });
}
function mcBalk(lang, stand, tekst, doe) {
  mcBalkWeg();
  clearTimeout(mcBalkKlok);
  const host = document.createElement("div"), root = host.attachShadow({ mode: "open" }), od = mcKies(MCP.ZIN.ongedaan, lang);
  host.setAttribute("data-mc-balk", "");
  host.setAttribute("role", "status");
  host.setAttribute("style", `position:relative;z-index:${MCP.Z_POP + 5};${mcVars(stand)}`);
  root.innerHTML = `<style>${MCP.IN_CSS}</style>${doe ? `<div class="balkje ind${mcLicht(stand)}"><span>${mcEsc(tekst)}</span><button class="btn t" data-terug aria-label="${mcEsc(mcKies(MCP.ZIN.ongedaanvan, lang) + tekst)}">${mcEsc(od)}</button></div>` : `<div class="toast ind${mcLicht(stand)}">${mcEsc(tekst)}</div>`}`;
  if (doe) {
    root.addEventListener("click", (e) => { if (!e.target.closest("[data-terug]")) return; mcBalkWeg(); doe(); });
    document.querySelectorAll("[data-mc-tegel]").forEach((x) => { const p = x.shadowRoot.querySelector(".pop"); if (p) p.classList.add("metbalk"); });
  }
  document.body.appendChild(host);
  mcBalkKlok = setTimeout(mcBalkWeg, doe ? 10000 : 4000);
}
