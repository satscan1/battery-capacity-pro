// "Report something": a bug, a wish or a new device, with data for the maker that can be read first. The window with its texts is the class Melden of huisstijl_pro.js, taken over from Batterijplan Pro; this file only gives the data
// of this app and fills in the forms of GitHub. Nothing goes by itself: the page of GitHub opens with it filled in, or it is copied or saved. The data comes from the integration, which only gives what is on a fixed list: no names,
// sensor names, addresses or serial numbers.
const MM_VOOR = { bug: ["[Bug] ", "Something does not work"], wens: ["[Wish] ", "A wish or an idea"], apparaat: ["[New device] ", ""] }; // the answers of the form itself, always in English
const MM = {
  waarvoor: ["Hiermee is een probleem veel sneller te vinden: versies, het model en de gemeten capaciteit van je batterijen, wat er niet klopt, en of het EMS aanstaat.", "This makes a problem much quicker to find: versions, the model and the measured capacity of your batteries, what is not right, and whether the EMS is on.", "Damit ist ein Problem viel schneller zu finden: Versionen, Modell und gemessene Kapazität deiner Batterien, was nicht stimmt, und ob das EMS an ist."],
  zonder: ["Ingekort, niet alles past in de link: zonder batterij {n}", "Shortened, not everything fits in the link: without battery {n}", "Gekürzt, nicht alles passt in den Link: ohne Batterie {n}"],
  kort: ["Niet alles past in de link: de gegevens van batterij {n} gaan niet mee. Je melding zelf is compleet.", "Not everything fits in the link: the data of battery {n} do not go along. Your report itself is complete.", "Nicht alles passt in den Link: Die Daten von Batterie {n} gehen nicht mit. Deine Meldung selbst ist vollständig."],
  ookkopie: ["De tekst is lang en is ook gekopieerd. Blijft het formulier op GitHub leeg, plak hem daar dan.", "The text is long and was also copied. If the form on GitHub stays empty, paste it there.", "Der Text ist lang und wurde auch kopiert. Bleibt das Formular auf GitHub leer, füge ihn dort ein."],
  ookniet: ["De tekst is lang. Blijft het formulier op GitHub leeg, sla hem dan op als bestand en plak hem daar.", "The text is long. If the form on GitHub stays empty, save the text as a file and paste it there.", "Der Text ist lang. Bleibt das Formular auf GitHub leer, speichere ihn als Datei und füge ihn dort ein."],
  // the lines of the data
  wanneer: ["Wanneer", "When", "Wann"], versies: ["Versies", "Versions", "Versionen"], batterij: ["Batterij", "Battery", "Batterie"], controle: ["Controle", "Check", "Prüfung"], orde: ["alles in orde", "everything is fine", "alles in Ordnung"], geenbat: ["geen batterij", "no battery", "keine Batterie"],
  gemeten: ["{p} % gemeten, {n} metingen", "{p} % measured, {n} measurements", "{p} % gemessen, {n} Messungen"], gemeten1: ["{p} % gemeten, 1 meting", "{p} % measured, 1 measurement", "{p} % gemessen, 1 Messung"], niet: ["nog niet gemeten", "not measured yet", "noch nicht gemessen"], cycli: ["cycli", "cycles", "Zyklen"], onbekend: ["model onbekend", "model unknown", "Modell unbekannt"],
  bij: ["{c} bij batterij {n}", "{c} at battery {n}", "{c} bei Batterie {n}"], temp: ["celtemperatuur", "cell temperature", "Zelltemperatur"], aan: ["aan", "on", "an"], uit: ["uit", "off", "aus"],
  emsok: ["aan, in orde", "on, fine", "an, in Ordnung"], emsgeen: ["aan, geen andere app gevonden", "on, no other app found", "an, keine andere App gefunden"], emsmis: ["aan, niet alles in orde", "on, not everything is fine", "an, nicht alles in Ordnung"],
  code: {
    geen_lading: ["lading geeft geen waarde", "charge gives no value", "Ladung liefert keinen Wert"], geen_vermogen: ["vermogen geeft geen waarde", "power gives no value", "Leistung liefert keinen Wert"], geen_sensor: ["een sensor geeft geen waarde", "a sensor gives no value", "ein Sensor liefert keinen Wert"],
    oude_waarden: ["geen recente waarden", "no recent values", "keine aktuellen Werte"], loopt_niet: ["de meting loopt niet", "the measuring is not running", "die Messung läuft nicht"], model: ["het model lijkt niet te kloppen", "the model does not seem right", "das Modell scheint nicht zu stimmen"],
    rood: ["onder de rode grens", "below the red limit", "unter der roten Grenze"], laadniveaumeter: ["laadniveaumeter wijkt af", "charge level meter is off", "Ladestandsanzeige weicht ab"], cellen: ["celverschil te hoog", "cell difference too high", "Zellunterschied zu hoch"],
  },
};
let mmConcept = null; // what was typed stays when the window is closed by mistake, until the page is left

// The data as text: what is shown is what goes along, letter for letter. max: only the first so many batteries, for a link that would get too long; the text then says which ones are missing
const mmWeg = (d, max) => ((d && d.batterijen) || []).map((b, n) => n + 1).slice(max).join(", ");
function mcMeldTekst(d, ems, lang, max = Infinity) {
  const i = MI_LANG.indexOf(lang), L = (k, v) => Object.entries(v || {}).reduce((s, [a, b]) => s.split(`{${a}}`).join(b), (typeof k === "string" ? MM[k] : k)[i]);
  const g = (n, c) => Number(n).toLocaleString(lang === "en" ? "en-GB" : lang, { maximumFractionDigits: c });
  const bats = d.batterijen || [];
  const regel = (b, n) => `- ${L("batterij")} ${n + 1}: ${[b.model || L("onbekend"), b.kwh == null ? "" : `${g(b.kwh, 2)} kWh`, b.pct == null || !b.metingen ? L("niet") : L(b.metingen === 1 ? "gemeten1" : "gemeten", { p: g(b.pct, 1), n: b.metingen }), b.cycli == null ? "" : `${g(b.cycli, 0)} ${L("cycli")}`].filter(Boolean).join(" · ")}`;
  const mis = bats.flatMap((b, n) => (b.controle || []).filter((c) => MM.code[c]).map((c) => L("bij", { c: L(MM.code[c]), n: n + 1 })));
  return [`- ${L("versies")}: Battery Capacity Pro ${d.app || "?"} · Home Assistant ${d.ha || "?"}`, ...bats.slice(0, max).map(regel), ...(mmWeg(d, max) ? [`- ${L("zonder", { n: mmWeg(d, max) })}`] : []), `- ${L("controle")}: ${!bats.length ? L("geenbat") : mis.length ? mis.join("; ") : L("orde")}`, `- EMS: ${L(ems)} · ${L("temp")}: ${L(d.temp ? "aan" : "uit")}`].join("\n");
}

class McMelden extends MCP.Melden {
  // o: {demo: made-up data (nothing of the home is read), soort, tekst: already filled in}. On top of the window it was opened from.
  constructor(kaart, o) {
    super();
    this.kaart = kaart;
    this.demo = !!(o && o.demo);
    this.lang = mcLang(kaart._hass, kaart._config);
    if (document.querySelector("[data-mc-meldpop]")) return;
    const van = mcActief(), voor = o && o.tekst ? { soort: o.soort || "bug", tekst: o.tekst } : mmConcept || {};
    this._meld({ versie: MC_VERSION, meld_url: MC_ISSUE_URL }, MCP.uiL(this.lang), this.lang, voor, (c) => { mmConcept = this.klaar ? null : c; mcLaagAf(laag); mcFocus(van); });
    const pop = mcKleed(document.querySelector("[data-mc-meldpop]"), mcStand(kaart._hass)), laag = mcLaagOp({ stap: () => pop.querySelector("[data-terug]").click(), eigenEsc: true });
    mcFocus(pop.querySelector("[data-terug]"));
  }

  L(k) { return mcKies(MM[k], this.lang); }
  _waarvoor() { return this.L("waarvoor"); }

  // The data for the maker, as the integration gives it, with the state of the EMS
  async _maker() {
    if (this.demo) return { app: MC_VERSION, ha: "2026.12", temp: true, ems: "emsok", batterijen: [{ model: "Demo 1", kwh: 5.12, pct: 97, metingen: 12, cycli: 210, controle: [] }] };
    const h = this.kaart._hass, d = await h.callWS({ type: `${MC_DOMAIN}/meldgegevens`, lang: this.lang }), s = mcEmsStatus(h.states, mcBatteries(h));
    return { ...d, ems: s.mode !== "on" ? "uit" : s.color === "groen" ? "emsok" : s.units.length && s.units.every((u) => MC_EMS_UNIT_FINE.includes(u.status)) ? "emsgeen" : "emsmis" };
  }
  // The same data to read: these lines go along, letter for letter
  _meldKort(b, L, moment) {
    const d = new Date(moment), t = (n) => String(n).padStart(2, "0");
    return `- ${this.L("wanneer")}: ${t(d.getDate())}-${t(d.getMonth() + 1)}-${d.getFullYear()} ${t(d.getHours())}:${t(d.getMinutes())}\n${mcMeldTekst(b, b.ems, this.lang, this.max)}`;
  }

  // The page of GitHub with it filled in. A new device goes to the list of battery profiles, which has its own form. The whole text is in it twice: in the fields of the form, and in body. When GitHub
  // cannot read a form it opens an empty page and throws the fields away, but not body; when it can, it ignores body (24-12-2026).
  _adres(o, tekst, body) {
    const een = [...(o.soort === "apparaat" ? o.model : o.tekst).trim().replace(/\s+/g, " ")].slice(0, 80).join(""), q = { title: `${MM_VOOR[o.soort][0]}${een}` };
    if (o.soort === "apparaat") Object.assign(q, { model: o.model.trim().replace(/\s+/g, " "), specs: tekst }); else Object.assign(q, { version: (o.blok && o.blok.app) || MC_VERSION, kind: MM_VOOR[o.soort][1], what: tekst });
    return `${o.soort === "apparaat" ? MC_NEWDEV_URL : MC_ISSUE_URL}&${new URLSearchParams(Object.fromEntries(Object.entries({ ...q, body }).filter(([, v]) => v)))}`;
  }

  // Too long for a link: first the details go on the clipboard, then the lines of the last batteries stay out, then the text goes only into the form, and at the end everything is on the clipboard. Never cut without a word.
  async _stuur(o) {
    const n = o.blok ? o.blok.batterijen.length : 0, json = o.blok ? JSON.stringify(o.blok) : "";
    const wat = (max) => { this.max = max; const t = o.blok ? `${o.tekst}\n\n${o.kort(o.blok)}` : o.tekst; this.max = undefined; return t; }, body = (tx, max) => { this.max = max; const t = o.bericht(tx); this.max = undefined; return t; };
    const open = (url) => window.open(url, "_blank", "noopener"), past = (url) => url.length <= MCP.MELD_LINK; // the tab has to open within the tap
    const heel = this._adres(o, wat(), body(json || null));
    if (past(heel)) { open(heel); this.klaar = true; o.klaar(); return; }
    if (json) {
      const leeg = this._adres(o, wat(), body(""));
      if (past(leeg)) { const ok = MCP.kopieer(json); open(leeg); o.na({ ok: await ok, heel: false, plak: json, url: leeg }); return; }
    }
    const alles = body(json || null);
    for (const alleenForm of [false, true]) for (let max = n; max >= 0; max--) {
      const url = this._adres(o, wat(max), alleenForm ? "" : body(null, max));
      if (!past(url)) continue;
      const ok = MCP.kopieer(alles);
      open(url);
      o.na({ ok: await ok, plak: alles, url, eigen: [max < n && this.L("kort").replace("{n}", mmWeg(o.blok, max)), this.L((await ok) ? "ookkopie" : "ookniet")].filter(Boolean).join(" ") });
      return;
    }
    const ok = MCP.kopieer(alles), url = this._adres(o, "", "");
    open(url);
    o.na({ ok: await ok, heel: true, plak: alles, url });
  }
}

function mcOpenMeld(kaart, o) { return new McMelden(kaart, o); }
