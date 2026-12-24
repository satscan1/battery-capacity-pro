// The window Settings with its tiles. How everything looks and works (tiles, rows, buttons, the list to choose a sensor, the check, back to standard) is the class Bouw of huisstijl_pro.js, taken over from
// Batterijplan Pro. This file only says what is in it: what belongs in which tile and layer comes from the integration (indeling.py), and what is changed goes to it at once (indeling_ws.py).
// A text that Batterijplan Pro has too comes from there (MCP.ZIN, MCP.WOORD); here are only the texts of what that app does not have.
const MI = {
  titel: ["Instellingen", "Settings", "Einstellungen"], instel: ["Instellen", "Settings", "Einstellen"], laden: ["Laden…", "Loading…", "Laden…"],
  geen: ["Alleen een beheerder van Home Assistant kan hier iets wijzigen. Bekijken kan iedereen: sluit dit venster en gebruik de knoppen op de kaart.", "Only an administrator of Home Assistant can change something here. Everybody can look: close this window and use the buttons on the card.", "Nur ein Administrator von Home Assistant kann hier etwas ändern. Ansehen kann es jeder: Schließe dieses Fenster und nutze die Schaltflächen auf der Karte."],
  mis: ["De instellingen konden niet worden opgehaald. Is de app net bijgewerkt, herstart Home Assistant dan een keer.", "The settings could not be read. If the app was just updated, restart Home Assistant once.", "Die Einstellungen konnten nicht abgerufen werden. Wurde die App gerade aktualisiert, starte Home Assistant einmal neu."],
  zoek: ["Zoek: garantie, model, telefoon", "Search: warranty, model, phone", "Suche: Garantie, Modell, Telefon"],
  onbekend: ["onbekend", "unknown", "unbekannt"], geensensor: ["geen sensor", "no sensor", "kein Sensor"], gekozen: ["gekozen", "chosen", "gewählt"],
  samen: ["Lading en vermogen tegelijk wisselen", "Change charge and power together", "Ladung und Leistung zusammen wechseln"], geeft: ["geeft waarden", "gives values", "liefert Werte"],
  geenlading: ["De lading geeft geen waarde", "The charge gives no value", "Die Ladung liefert keinen Wert"], geenverm: ["Het vermogen geeft geen waarde", "The power gives no value", "Die Leistung liefert keinen Wert"],
  ookander: ["Kies ook de andere cel. Daarna wordt het opgeslagen.", "Choose the other cell too. After that it is saved.", "Wähle auch die andere Zelle. Danach wird es gespeichert."],
  terugz: ["Terugzetten", "Restore", "Wiederherstellen"], gemaakt: ["Back-up gemaakt", "Back-up made", "Sicherung erstellt"], vervang: ["Vervangen", "Replace", "Ersetzen"], samenv: ["Samenvoegen", "Merge", "Zusammenführen"],
  terugt: ["Samenvoegen voegt ontbrekende metingen toe. Vervangen zet alles terug zoals het toen was. De app maakt eerst zelf een back-up.", "Merge adds missing measurements. Replace puts everything back as it was then. The app makes a back-up itself first.", "Zusammenführen ergänzt fehlende Messungen. Ersetzen stellt alles so wieder her, wie es damals war. Die App erstellt zuerst selbst eine Sicherung."],
  isterug: ["Back-up teruggezet", "Back-up restored", "Sicherung wiederhergestellt"], geenbestand: ["Dit is geen back-up van Battery Capacity Pro, of hij is gemaakt door een nieuwere versie.", "This is not a back-up of Battery Capacity Pro, or it was made by a newer version.", "Das ist keine Sicherung von Battery Capacity Pro, oder sie wurde von einer neueren Version erstellt."], onlees: ["Het bestand kon niet worden gelezen.", "The file could not be read.", "Die Datei konnte nicht gelesen werden."],
  wis: ["Metingen wissen", "Clear measurements", "Messungen löschen"], wisk: ["Alle metingen van {n} wissen?", "Clear all measurements of {n}?", "Alle Messungen von {n} löschen?"], wisja: ["Ja, wis de metingen", "Yes, clear them", "Ja, Messungen löschen"], gewist: ["Metingen gewist, back-up bewaard", "Measurements cleared, back-up kept", "Messungen gelöscht, Sicherung aufbewahrt"],
  wist: ["De app begint opnieuw met meten. Hij maakt eerst zelf een back-up. Die kun je terugzetten bij Systeem, Back-up.", "The app starts measuring again. It makes a back-up itself first. You can restore it under System, Back-up.", "Die App beginnt neu mit dem Messen. Sie erstellt zuerst selbst eine Sicherung. Die kannst du unter System, Sicherung wiederherstellen."],
  erbij: ["Batterij toevoegen", "Add battery", "Batterie hinzufügen"], weg: ["Weghalen", "Remove", "Entfernen"], gevonden: ["Batterij gevonden", "Battery found", "Batterie gefunden"], nietgem: ["Deze wordt nog niet gemeten.", "This one is not measured yet.", "Diese wird noch nicht gemessen."], kopie: ["Controleer of het geen kopie is van sensoren van een batterij die je al meet.", "Check that it is not a copy of the sensors of a battery you already measure.", "Prüfe, ob es keine Kopie der Sensoren einer Batterie ist, die du schon misst."], negeer: ["Negeren", "Ignore", "Ignorieren"], voegtoe: ["Toevoegen", "Add", "Hinzufügen"], isneg: ["Genegeerd. Terugzetten kan onder Meer.", "Ignored. You can put it back under More.", "Ignoriert. Zurückholen geht unter Mehr."], genegeerd: ["Genegeerd", "Ignored", "Ignoriert"], haalterug: ["Terugzetten", "Put back", "Zurückholen"],
  modelk: ["Model wordt {n}", "Model becomes {n}", "Modell wird {n}"], modelt: ["Neem je deze over, dan worden de percentages opnieuw berekend. De gemeten kWh blijven gelijk.", "If you take these over, the percentages are calculated again. The measured kWh stay the same.", "Übernimmst du diese, werden die Prozentwerte neu berechnet. Die gemessenen kWh bleiben gleich."], neem: ["Ja, neem over", "Yes, take over", "Ja, übernehmen"], alleenm: ["Alleen het model", "Only the model", "Nur das Modell"],
  sensork: ["Andere sensor gebruiken?", "Use another sensor?", "Anderen Sensor verwenden?"], sensort: ["De metingen van deze batterij blijven staan, en het meten gaat verder met de nieuwe sensor. Hoort de sensor bij een andere batterij, begin dan opnieuw. De app maakt dan eerst zelf een back-up.", "The measurements of this battery stay, and measuring goes on with the new sensor. If the sensor belongs to another battery, start again. The app then makes a back-up itself first.", "Die Messungen dieser Batterie bleiben erhalten, und das Messen läuft mit dem neuen Sensor weiter. Gehört der Sensor zu einer anderen Batterie, beginne neu. Die App erstellt dann zuerst selbst eine Sicherung."], opnieuw: ["Opnieuw beginnen", "Start again", "Neu beginnen"], sensorok: ["Sensor gewisseld", "Sensor changed", "Sensor gewechselt"],
  ack: ["Lijkt aan de netkant te meten", "Seems to measure on the grid side", "Misst anscheinend auf der Netzseite"], act: ["Deze vermogensensor lijkt aan de netkant (AC) te meten, niet aan de batterijkant (DC). Dat geeft een verkeerde capaciteit.", "This power sensor seems to measure on the grid side (AC), not on the battery side (DC). That gives a wrong capacity.", "Dieser Leistungssensor misst anscheinend auf der Netzseite (AC), nicht auf der Batterieseite (DC). Das ergibt eine falsche Kapazität."], toch: ["Toch gebruiken", "Use it anyway", "Trotzdem verwenden"], zelfde: ["Kies voor lading en vermogen twee verschillende sensoren.", "Choose two different sensors for charge and power.", "Wähle für Ladung und Leistung zwei verschiedene Sensoren."], kentniet: ["Home Assistant kent deze sensor niet.", "Home Assistant does not know this sensor.", "Home Assistant kennt diesen Sensor nicht."],
  isong: ["Ongedaan gemaakt", "Undone", "Rückgängig gemacht"], kanniet: ["Dit is intussen weer gewijzigd en kan niet meer ongedaan worden gemaakt.", "This was changed again in the meantime and can no longer be undone.", "Das wurde inzwischen wieder geändert und kann nicht mehr rückgängig gemacht werden."],
  deel: ["Profiel delen", "Share profile", "Profil teilen"], temp1: ["Celtemperatuur", "Cell temperature", "Zelltemperatur"], herlaadt: ["wordt opnieuw geladen", "is being loaded again", "wird neu geladen"],
  kijkt: ["Battery Capacity Pro kijkt je installatie voor je na. Groen is goed, oranje vraagt aandacht en rood moet je oplossen. Er staat bij waar je dat doet. Kijken verandert niets.", "Battery Capacity Pro checks your installation for you. Green is fine, orange needs attention and red has to be solved. It says where you do that. Looking changes nothing.", "Battery Capacity Pro prüft deine Anlage für dich. Grün ist gut, Orange braucht Aufmerksamkeit und Rot musst du lösen. Es steht dabei, wo du das tust. Schauen ändert nichts."],
  lading: ["Lading", "Charge", "Ladung"], vermogen: ["Vermogen", "Power", "Leistung"], meting: ["Meting", "Measuring", "Messung"], model: ["Model", "Model", "Modell"], cel: ["Celspanning", "Cell voltage", "Zellspannung"], telefoons: ["Telefoons", "Phones", "Telefone"], tot: ["tot", "to", "bis"], geenmodel: ["Er is nog geen model gekozen.", "No model has been chosen yet.", "Es ist noch kein Modell gewählt."],
  alleenapp: ["Aangesloten, geen andere SatScan-app gevonden.", "Connected, no other SatScan app found.", "Verbunden, keine andere SatScan-App gefunden."], emsmis: ["Een gedeelde waarde ontbreekt.", "A shared value is missing.", "Ein geteilter Wert fehlt."],
  meet: { measuring: ["Het meten werkt.", "Measuring works.", "Das Messen läuft."], collecting: ["Het meten werkt. Er is nog geen volledige ontlading geweest.", "Measuring works. There has been no full discharge yet.", "Das Messen läuft. Es gab noch keine vollständige Entladung."], no_recent_data: ["Er kwamen geen nieuwe waarden in het laatste uur.", "No new values came in during the last hour.", "In der letzten Stunde kamen keine neuen Werte."], sensor_missing: ["Het meten wacht op een sensor.", "Measuring waits for a sensor.", "Das Messen wartet auf einen Sensor."] },
  issue: { check_model: ["Klopt het model?", "Is the model right?", "Stimmt das Modell?"], check_model_other: ["Klopt het model?", "Is the model right?", "Stimmt das Modell?"], check_power: ["Vermogensensor nakijken", "Check the power sensor", "Leistungssensor prüfen"], implausible_power: ["De vermogensensor geeft onmogelijke waarden", "The power sensor gives impossible values", "Der Leistungssensor liefert unmögliche Werte"], b2500_no_data: ["De B2500 geeft geen spanning of stroom", "The B2500 gives no voltage or current", "Die B2500 liefert keine Spannung oder keinen Strom"], extras_found: ["Extra sensoren gevonden", "Extra sensors found", "Zusätzliche Sensoren gefunden"] },
  // behind the (i) of Cell temperature, in its window and in the tile Experiments
  tempuitleg: ["**Waarom is de temperatuur handig?**\nEen koude batterij geeft minder af. Een lage meting in de winter hoeft dus geen slijtage te zijn.\n\n**Te warm?**\nBatterijplan Pro kan de temperatuur eventueel gebruiken: heb je meer batterijen, dan nemen de andere het werk over van een batterij die te warm wordt. Dat stel je daar in, bij Te warm vanaf. Battery Capacity Pro kijkt alleen en stuurt nooit.\n\n**Waarom is dit een experiment?**\nNiet elke batterij geeft de temperatuur van de cellen goed door. Klopt het bij jou niet, laat het weten met Iets melden.",
    "**Why is the temperature useful?**\nA cold battery gives less. So a low measurement in winter does not have to be wear.\n\n**Too warm?**\nBatterijplan Pro can use the temperature if you want: if you have more batteries, the others take over the work of a battery that gets too warm. You set that there, under Too warm from. Battery Capacity Pro only looks and never controls anything.\n\n**Why is this an experiment?**\nNot every battery reports the temperature of its cells correctly. If it is not right for you, let us know with Report something.",
    "**Warum ist die Temperatur nützlich?**\nEine kalte Batterie gibt weniger ab. Eine niedrige Messung im Winter muss also kein Verschleiß sein.\n\n**Zu warm?**\nBatterijplan Pro kann die Temperatur bei Bedarf nutzen: Hast du mehrere Batterien, übernehmen die anderen die Arbeit einer Batterie, die zu warm wird. Das stellst du dort ein, bei Zu warm ab. Battery Capacity Pro schaut nur und steuert nie.\n\n**Warum ist das ein Experiment?**\nNicht jede Batterie meldet die Temperatur der Zellen richtig. Stimmt es bei dir nicht, sag es uns über Etwas melden."],
  st: { good: ["Goed", "Good", "Gut"], attention: ["Onder specificatie", "Below specification", "Unter der Angabe"], critical: ["Melden bij de fabrikant", "Report to the manufacturer", "Beim Hersteller melden"], no_measurement: ["Verzamelt data", "Collecting data", "Sammelt Daten"], check_model: ["Klopt het model?", "Is the model right?", "Stimmt das Modell?"], unconfirmed: ["Nog niet bevestigd", "Not confirmed yet", "Noch nicht bestätigt"], check_power: ["Vermogensensor nakijken", "Check the power sensor", "Leistungssensor prüfen"] },
};
const MI_LOS = { check_model: "b_model", check_model_other: "b_model", check_power: "b_sensoren", implausible_power: "b_sensoren", b2500_no_data: "b_sensoren", extras_found: "b_cellen" }; // where a report of Home Assistant is solved
const MI_KLEUR = { good: "ok goed", attention: "warn", critical: "bad", check_model: "warn", check_power: "warn" };
const MI_LANG = ["nl", "en", "de"];
const MI_SOORT = { soc_entity: "soc", power_entity: "power" }; // the names of these two in the search for sensors
const MI_STAP = { initial_cycles: 1 }; // a part of a cycle says nothing
const MI_VORM = { b_sensoren: "sensoren", b_datum: "datum", b_beheer: "beheer", n_tel: "telefoons", n_soort: "soorten", n_bat: "batterijen", y_ems: "ems", y_backup: "backup", y_std: "afstelling", y_opnieuw: "opnieuw", x_zwak: "dicht" }; // how a row is drawn; anything else per battery "perbat", else "gewoon"
const MI_WACHT_MS = 15000;
Object.assign(MCP.VRAAGT, { std: 1, autobat: 1, terugz: 1, actie: 1, wis: 2 }); // these buttons ask first: an orange or a red edge

class McInstellingen extends MCP.Bouw {
  // o: {tegel, bat (id of the battery), regel (go to this row)}. Without a tile or a row: the window with the tiles. With one: that tile right away, on top of what is open already.
  constructor(kaart, o) {
    super();
    this.kaart = kaart;
    this.lang = mcLang(kaart._hass, kaart._config);
    this._U = { open: null, zoek: "", num: null, typ: null, edit: {}, laag: {}, klap: {}, hier: null, sent: 0, ts0: null, half: {}, fout: {}, datum: {} };
    this._kiesOpen(null);
    this._knoppenVan = {};
    this.nr = 0;
    this.naar = o && o.regel ? `${o.regel}${o.bat ? `@${o.bat}` : ""}` : null;
    this.naarBat = o && !o.regel ? o.bat : null;
    if (window.__mcInst) window.__mcInst.sluit();
    window.__mcInst = this;
    if (o && (o.tegel || o.regel)) { this._U.open = o.tegel || "batterijen"; this.direct = true; }
    else this.ven = new McVenster({ lang: this.lang, luister: (root) => this._luister(root), dicht: () => this._einde() });
    this._render();
    if (this._admin()) this._haal();
  }

  get _h() {
    const ha = document.querySelector("home-assistant");
    return (ha && ha.hass) || this.kaart._hass;
  }

  sluit() { if (this.tven) this.tven.sluit(true); if (this.ven) this.ven.sluit(true); this._einde(); }
  _einde() { clearTimeout(this.later); if (window.__mcInst === this) window.__mcInst = null; this.klaar = true; if (this.tven) this.tven.sluit(true); if (this.ven && this.kaart._render) this.kaart._render(); }

  // ---- what the class Bouw asks: the language, the colours, the states, and what a setting is. The name of a setting is "field|battery", "app:…" for the whole app, or "ems_aansluiten".
  _loc() { return { nl: "nl-NL", en: "en-GB", de: "de-DE" }[this.lang]; }
  _tl() { return this.lang; }
  _Lx() { return MCP.uiL(this.lang); }
  _t() { return Object.fromEntries([["loc", this._loc()], ...Object.entries(MCP.WOORD).map(([k, v]) => [k, mcKies(v, this.lang)])]); }
  _stand() { return mcStand(this._h); }
  _licht() { return mcLicht(this._stand()); }
  _admin() { const u = this.kaart._hass.user; return !!(u && u.is_admin); }
  _st(id) { return id ? this._h.states[id] : null; }
  Z(k) { return mcKies(MCP.ZIN[k], this.lang); }
  L(k, vul) {
    const t = typeof k === "string" ? MI[k] : k;
    return Object.entries(vul || {}).reduce((s, [a, b]) => s.split(`{${a}}`).join(b), mcKies(t, this.lang));
  }
  _deel(k) { const [v, eid] = String(k).split("|"); return [v, eid ? this._bat(eid) : null]; }
  _meta(k) {
    const [v] = this._deel(k);
    if (k === "ems_aansluiten" || v.startsWith("app:") || v === "notify") return { id: `switch.${v}` };
    if (v.endsWith("_entity")) return { pick: true, nodig: !!MI_SOORT[v] };
    if (v === "purchase_date") return { kind: "datum" };
    return { id: `${this.d.getallen[v] ? "number" : "select"}.${v}` };
  }
  _at(id) {
    const v = String(id || "").replace(/^\w+\./, ""), g = this.d.getallen[v];
    return g ? { min: g[0], max: g[1], step: MI_STAP[v] || g[2], unit_of_measurement: this.d.indeling.eenheid[v] } : {};
  }
  _w(k) {
    const [v, b] = this._deel(k), U = this._U;
    if (k === "ems_aansluiten") return (this._st(MC_EMS_SWITCH) || {}).state === "on";
    if (v.startsWith("app:")) return !!this.d.app[v.slice(4)];
    if (U.half[k]) return U.half[k];
    if (v === "purchase_date" && U.datum[k] !== undefined) return U.datum[k];
    const w = v in b.sensoren ? (b.sensoren[v] || {}).id : b.waarden[v];
    return w === undefined || w === "" ? null : w;
  }
  _nm(k) { const [v] = this._deel(k), n = this.d.indeling.kort[v], r = this.d.indeling.regels.find((x) => x.velden.includes(v)); return v === "temp_max_entity" && this.d.app.celtemperatuur && this._eenTemp(this._deel(k)[1]) ? this.L("temp1") : n || (r ? r.naam : v); }
  _weg(k) { return k === "ems_aansluiten" && !/^o(n|ff)$/.test((this._st(MC_EMS_SWITCH) || {}).state || ""); }
  _keuze(v, x) { const n = this.d.keuzenamen; return (v.endsWith("_sensitivity") ? n.sensitivity : n[v] || {})[x] || x || ""; }
  _opties(k) { const [v] = this._deel(k), o = this.d.keuzes[v]; return this._w(k) === null ? ["", ...o] : o; }
  _kortOptie(k, x) { return this._keuze(this._deel(k)[0], x); }
  _uur(k, x) { return this._kortOptie(k, x); }
  _begin(k) { return Number(this._w(k)); }
  _numStart(k) { const v = this._w(k); return v === null ? "" : String(Math.round(Number(v) * 1000) / 1000).replace(".", this.lang === "en" ? "." : ","); }
  _getal(k, v) { const a = this._at(this._meta(k).id), d = MCP.inDec(a.step); return v === null || v === undefined || v === "" ? this.L("onbekend") : `${this._n(v, d, Math.min(d, 1))} ${a.unit_of_measurement || ""}`.trim(); }
  _uitleg(r) { return r.info ? [r.info] : []; }
  _weetRegel() { return ""; }
  _regelNu(r) { return { er: true, velden: r.velden }; }
  _veldGrijs() { return ""; }
  _laagVan(r) { return r.laag; }
  _drukUit() { return ""; }
  _isAuto(k) { const [v, b] = this._deel(k), a = b.automatisch[v]; return !a || a.is; }
  _autoTekst(k) { return this._toon(k); }
  _zelfBat(k) { return this._toon(k); }
  // The value of a setting as text; null: not known
  _toon(k) {
    const [v, b] = this._deel(k), w = this._w(k), m = this._meta(k), L = this._Lx();
    if (v === "model" && b.model_tekst) return b.model_tekst;
    if (m.pick) return w ? this.L("gekozen") : this.L("geensensor");
    if (typeof w === "boolean") return this.Z(w ? "aan" : "uit");
    if (w === null) return null;
    if (m.kind === "datum") { const d = new Date(`${w}T12:00:00`); return Number.isFinite(d.getTime()) ? d.toLocaleDateString(this._loc(), { day: "numeric", month: "long", year: "numeric" }) : L("onbekend", "unknown", "unbekannt"); }
    return this.d.getallen[v] ? this._getal(k, w) : this._keuze(v, w);
  }
  _perBatterij(maak) { return this._bats().map((b) => maak([{ k: b.entry_id, b, naam: b.naam }], b.naam)).join(""); }
  _samenVeld(us, k) {
    const kk = k.replace("mtX", us[0].k), b = us[0].b;
    if (kk.startsWith("model|") && this._ander(b)) return `<b>${mcEsc(b.model_tekst || "–")}</b>`; // another brand: its model comes from the profile
    return this._bedien(kk, { wie: this._meer() ? b.naam : "", lijst: kk.startsWith("model|") }) + this._kiezer(kk) + this._aangesloten(kk);
  }
  // Below a field: what was refused, the other half that is still missing, and the pairs of charge and power that belong together
  _aangesloten(k) {
    const [v, b] = this._deel(k), f = this._U.fout[k], half = this._U.half[k], paren = this._U.kies === k && MI_SOORT[v] && !this._U.kiesalle ? this.paren || [] : [];
    return (f ? `<div class="nfout" role="alert">${mcEsc(f)}</div>` : half ? `<div class="u warn">${mcEsc(this.L("ookander"))}</div>` : "")
      + (paren.length ? `<div class="kies"><div class="u">${mcEsc(this.L("samen"))}</div>${paren.slice(0, 4).map((p, i) => `<button class="opt" data-d="paar" data-a="${b.entry_id}" data-b="${i}"><b>${mcEsc(p.name)}</b><small>${mcEsc(p.soc.id)}, ${mcEsc(p.power.id)}</small><span>${mcEsc([p.soc.id, p.power.id].map((x) => (this._sensor(x) || {}).v || "").filter(Boolean).join(" · "))}</span></button>`).join("")}</div>` : "");
  }
  _kandidaten(k) {
    const [v, b] = this._deel(k), kind = MI_SOORT[v] || v, H = this._h, ents = H.entities || {}, soc = (b.sensoren.soc_entity || {}).id, dev = (ents[soc] || {}).device_id, alle = [];
    for (const [id, s] of Object.entries(H.states)) {
      if (!id.startsWith("sensor.") || (ents[id] || {}).platform === MC_DOMAIN || !(MCW_UNITS[kind] || []).includes((s.attributes || {}).unit_of_measurement)) continue;
      const naam = String(s.attributes.friendly_name || id), eigen = !!dev && (ents[id] || {}).device_id === dev, past = mcwFits(kind, id, naam, s.attributes.device_class);
      alle.push({ id, naam, rang: eigen && past ? 0 : eigen ? 1 : past ? 2 : 3 });
    }
    alle.sort((x, y) => x.rang - y.rang || x.naam.localeCompare(y.naam));
    const lijst = alle.filter((x) => x.rang === 0 || x.rang === 2);
    return { alle, lijst: lijst.length ? lijst : alle, voorstel: this._w(k) ? null : (alle.find((x) => x.rang === 0) || {}).id };
  }
  _meldGev() { const a = this.d.app; return { toestellen: a.telefoons, test: this.test, aan: a.soorten, lopend: [], soorten: Object.keys(a.soorten), namen: Object.fromEntries(Object.keys(a.soorten).map((s) => [s, [this._nm(`soort:${s}`), ""]])) }; }
  _emsNamen() { return mcEmsStatus(this._h.states, this._emsBats()).apps.map((a) => MC_EMS_APPS[a] || a); }
  _emsBats() { return this._bats().map((b) => ({ id: b.id, name: b.naam })); }
  _emsStandTekst(aan) { return aan ? mcEmsExplain(mcEmsStatus(this._h.states, this._emsBats()), MC_EMS_TEXT[this.lang])[1] || "" : this.Z("emslos"); }
  _stdNamen(x) { return x.rijen.map((r) => (r.b ? this._rijNaam(r.v) + (this._meer() ? ` (${r.b.naam})` : "") : r.naam).replace(", ", ": ")); } // they stand in one line, with commas in between
  _zoekPlek() { return []; }
  _trefPlek() { return ""; }

  // ---- talking to the integration
  _ws(type, data) {
    const hass = this._h;
    if (hass.connected === false) return Promise.reject("geen");
    return Promise.race([hass.callWS({ type: /^(auth|repairs)\//.test(type) ? type : `${MC_DOMAIN}/${type}`, ...data }), new Promise((_, nee) => setTimeout(() => nee("stil"), MI_WACHT_MS))]);
  }

  async _haal() {
    const nr = ++this.nr;
    try {
      const [d, v, m] = await Promise.all([this._ws("indeling", { lang: this.lang }), this._ws("discover").catch(() => ({ batteries: [] })), this._ws("repairs/list_issues").catch(() => ({ issues: [] }))]);
      if (nr !== this.nr || this.klaar) return; // a newer answer is on its way
      this.d = d;
      this.vond = (v && v.batteries) || [];
      this._maakIndeling();
      mcApp.luister.forEach((f) => f(this.vond));
      this.meld = ((m && m.issues) || []).filter((x) => x.domain === MC_DOMAIN && !x.ignored && MI_LOS[x.translation_key]);
      this.mis = null;
    } catch (e) {
      if (nr !== this.nr || this.klaar) return;
      if (this.d) return; // what is on the screen stays
      this.mis = this.L("mis");
    }
    if (this.d && this.naar) { const n = this.naar; this.naar = null; this._naar(n); return; }
    this._render();
  }

  // The layout of the integration in the words of the class Bouw
  _maakIndeling() {
    const i = this.d.indeling;
    const regels = i.regels.map((r) => {
      const velden = r.velden.filter((k) => !k.startsWith("knop:")), per = r.per && !MI_VORM[r.id];
      return { ...r, laag: r.laag === "zelf" ? "pro" : r.laag, vorm: MI_VORM[r.id] || (per ? "perbat" : "gewoon"), velden: per ? velden.map((k) => `${k}|mtX`) : velden };
    });
    this._c = { tegels: i.tegels, regels, laagnaam: { ...i.laagnaam, pro: i.laagnaam.zelf }, controle: { naam: this.Z("controle"), info: this.L("kijkt") }, velden: { afstelling_standaard: { hint: (i.regels.find((r) => r.id === "y_std") || {}).hint } } };
    this._T = Object.fromEntries(i.tegels.map((t) => [t.id, t]));
    this._R = Object.fromEntries(regels.map((r) => [r.id, r]));
    if (this._R.x_temp) this._R.x_temp.info = this.L("tempuitleg");
  }

  // Send a change; what was refused is said at the field. naam: what it is, w: the new value, oud: the value of before, aanuit: a switch
  async _wijzig(wijz, naam, w, oud, aanuit) {
    const L = this._Lx();
    try {
      const r = await this._ws("wijzig", { ...wijz, lang: this.lang });
      for (const [eid, fs] of Object.entries(r.fouten || {})) for (const [k, f] of Object.entries(fs)) { this._U.fout[`${k}|${eid}`] = f.reden; if (k === "purchase_date") this._U.datum[`${k}|${eid}`] = wijz.batterijen[eid][k]; }
      if (!Object.keys(r.fouten || {}).length && r.ongedaan !== null && r.ongedaan !== undefined) { MCP.zegWeg(); mcBalk(this.lang, this._stand(), MCP.nuTekst(L, naam, w, !!aanuit), () => this._ongedaan(r.ongedaan, oud ? MCP.nuTekst(L, naam, oud, !!aanuit, true) : "")); }
    } catch (e) {
      this._mis(naam, e);
    }
    await this._haal();
    clearTimeout(this.later);
    this.later = setTimeout(() => this._haal(), 6000); // the battery starts again with its new settings: then its state is known again
  }

  async _ongedaan(nr, terug) {
    try {
      const r = await this._ws("ongedaan", { nr });
      this._zeg(r.terug ? terug || this.L("isong") : this.L("kanniet"));
    } catch (e) {
      this._mis(this.Z("ongedaan"), e);
    }
    if (!this.klaar) this._haal();
  }

  _zeg(t) { mcBalk(this.lang, this._stand(), t); }
  _mis(wat, e) { mcMelding(this.lang, this._stand(), wat, e); }
  _vraag(o) { return mcVraag({ lang: this.lang, stand: this._stand(), ...o }); }

  // ---- small things
  _bats() { return this.d.batterijen; }
  _meer() { return this._bats().length > 1; }
  _bat(eid) { return this._bats().find((b) => b.entry_id === eid); }
  _batId(id) { return this._bats().find((b) => b.id === id); }
  _ander(b) { return !Object.keys(b.voorstel || {}).length; }
  _eenTemp(b) { return !!b && b.waarden.model === "venus_e_v12" && b.marstek; } // a Venus E v1 or v2 gives the same value twice: one sensor is enough there
  _heeft(id) { const s = this._st(id); return !!s && s.state !== "unknown" && s.state !== "unavailable" && s.state !== ""; }
  // What a sensor gives now, with all its decimals: with a cell voltage it is about the thousandths
  _sensor(id) { const x = super._sensor(id), s = x && this._st(id), n = s ? parseFloat(s.state) : NaN; if (x && x.v && s.attributes.unit_of_measurement === "V" && Number.isFinite(n)) x.v = `${this._n(n, 3, 3)} V`; return x; }
  _waardeNu(id) { const x = this._sensor(id); return x ? x.v || this.Z("geenwaarde") : this._t().sensorNiet; }
  _sensorNaam(id) { const x = this._sensor(id); return id ? (x ? x.naam : id) : this.L("geensensor"); }
  // The name of a setting in a question, in the bar and in a list: with more batteries the battery goes first
  _rijNaam(v, b) {
    const r = this.d.indeling.regels.find((x) => x.velden.includes(v)), n = this.d.indeling.kort[v], naam = r && n && r.velden.filter((k) => !k.startsWith("knop:")).length > 1 && !MI_SOORT[v] ? `${r.naam}, ${this._klein(n)}` : n || (r ? r.naam : v);
    return b && this._meer() ? `${b.naam}, ${this._klein(naam)}` : naam;
  }
  // The sensor of the measuring that gives nothing: [setting, text], or null
  _mist(b) {
    for (const [k, t] of [["soc_entity", "geenlading"], ["power_entity", "geenverm"]]) if (!this._heeft((b.sensoren[k] || {}).id)) return [k, t];
    return null;
  }
  _oordeel(b) {
    if (!b.loopt) return [this.L("herlaadt"), ""];
    const mist = this._mist(b), s = MI.st[b.resultaat] ? b.resultaat : "no_measurement";
    return mist ? [this.L(mist[1]), "warn"] : [this.L(MI.st[s]), MI_KLEUR[s] || ""];
  }
  _wanneer(iso) {
    const d = iso ? new Date(iso) : null;
    return d && Number.isFinite(d.getTime()) ? d.toLocaleString(this._loc(), { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : "";
  }

  // ---- the rows this app has of its own, with the same parts
  _v_gewoon(r) { return { kop: this._bedien(r.velden[0], { naam: r.naam }), rest: r.id === "x_temp" && this.d.app.celtemperatuur ? this._tempBlok() : "" }; }
  _v_dicht(r) { return { kop: `<span data-veld="${r.id}">${this._schakel(r.id, false, r.naam, "", true)}</span>` }; }
  _v_soorten(r) { const x = super._v_soorten(r); return { hint: r.hint, rest: x.rest.split("<small></small>").join("") }; }
  _v_batterijen(r) {
    const k = r.velden[0], een = !this._meer();
    return een ? { kop: this._bedien(`${k}|${this._bats()[0].entry_id}`, { naam: r.naam }) } : { rest: this._ondr(this._perBatterij((us, naam) => `<div class="rij" data-bat="${us[0].b.id}"><div class="nm">${mcEsc(naam)}</div>${this._bedien(`${k}|${us[0].k}`, { naam: r.naam, wie: naam })}</div>`)) };
  }
  _v_beheer() {
    return { rest: `<div class="btns">${this._knop("erbij", "", mcEsc(this.L("erbij")), "btn t")}${this._knop("weg", "", mcEsc(this.L("weg")), "btn l")}</div>${this._ondr(this.d.app.genegeerd.map((g) => `<div class="rij"><div class="nm">${mcEsc(g.name)}<small>${mcEsc(this.L("genegeerd"))}</small></div>${this._knop("negeerniet", g.soc_entity, mcEsc(this.L("haalterug")), "btn l")}</div>`).join(""))}` };
  }
  _v_backup() {
    return { rest: this._perBatterij(([u], naam) => `<div data-bat="${u.b.id}">${this._meer() ? `<div class="kopje">${mcEsc(naam)}</div>` : ""}${this._cijf([[this.Z("bklaatst"), this._wanneer(u.b.backup) || this._t().bkGeen]])}<div class="btns">${this._knop("backup", u.k, mcEsc(this.Z("bkmaak")), "btn")}${this._knop("terugz", u.k, mcEsc(this.Z("bkzet")), "btn t")}</div></div>`) };
  }
  _v_opnieuw() {
    const knop = (u) => this._knop("wis", u.k, mcEsc(this.L("wis")), "btn t", this._meer() ? ` aria-label="${mcEsc(`${this.L("wis")}: ${u.naam}`)}"` : "");
    return this._meer() ? { rest: this._ondr(this._perBatterij(([u], naam) => `<div class="rij" data-bat="${u.b.id}"><div class="nm">${mcEsc(naam)}</div>${knop(u)}</div>`)) } : { rest: `<div class="btns">${this._perBatterij(([u]) => knop(u))}</div>` };
  }
  _v_sensoren(r) { const b = r.b; return { onder: this._mist(b) ? "" : `<small class="ok goed">${MCP.IN_IC.ok}${mcEsc(this.L("geeft"))}</small>`, rest: this._ondr(r.velden.map((k) => this._veldRij(`${k}|${b.entry_id}`)).join("")) }; }
  _v_datum(r) { const k = `${r.velden[0]}|${r.b.entry_id}`; return { kop: this._bedien(k, { naam: r.naam, wie: this._meer() ? r.b.naam : "" }), rest: this._aangesloten(k) }; }
  _tempBlok() {
    return `<div class="xl">${this._perBatterij(([u], naam) => `<div data-bat="${u.b.id}">${this._meer() ? `<div class="kopje">${mcEsc(naam)}</div>` : ""}${(this._eenTemp(u.b) ? ["temp_max_entity"] : ["temp_max_entity", "temp_min_entity"]).map((k) => this._veldRij(`${k}|${u.k}`)).join("")}</div>`)}</div>`;
  }

  // A battery in the tile Batteries: what it is and how it is doing, its sensors and its date
  _batKaart(b) {
    const [oordeel, kleur] = this._oordeel(b), rij = (id) => { const h = this._regel({ ...this._R[id], b }); return id === "b_sensoren" && this._mist(b) ? `<div class="vul">${h}</div>` : h; };
    return `<div class="bat${this._U.hier === `bat@${b.id}` ? " f hier" : ""}" data-bat="${mcEsc(b.id)}"><div class="bkop"><div class="bnaam"><b>${mcEsc(b.naam)}</b><div class="st ${kleur}">${mcEsc(oordeel)}</div><small>${mcEsc([b.model_tekst, b.waarden.nominal_kwh ? this._getal(`nominal_kwh|${b.entry_id}`, b.waarden.nominal_kwh) : ""].filter(Boolean).join(" · "))}</small></div></div>${["b_sensoren", "b_datum"].map(rij).join("")}</div>`;
  }

  // The line in a tile. A green tick only when it is really in order.
  _tegelSom(id) {
    const a = this.d.app, bs = this._bats(), ok = (t) => `<span class="ok">${MCP.IN_IC.ok}${mcEsc(t)}</span>`, los = (n, t) => (t ? `<span>${n ? `${mcEsc(n)} ` : ""}<b>${mcEsc(t)}</b></span>` : "");
    if (id === "batterijen") {
      const mis = bs.map((b) => this._mist(b)).find(Boolean);
      return (mis ? `<span class="warn">${MCP.IN_IC.let}${mcEsc(this.L(mis[1]))}</span>` : ok(bs.length === 1 ? this.Z("bat1") : `${bs.length} ${this.Z("batn")}`)) + (bs.length === 1 ? los("", bs[0].model_tekst) : "");
    }
    if (id === "meldingen") {
      const n = a.telefoons.filter((t) => t.gekozen).length, s = Object.values(a.soorten);
      return n ? ok(n === 1 ? this.Z("toestel1") : `${n} ${this.Z("toestellen")}`) + los(`${s.filter(Boolean).length}/${s.length}`, this.Z("melaan")) : `<span>${mcEsc(this.Z("geentel"))}</span>`;
    }
    if (id === "systeem") {
      const s = mcEmsStatus(this._h.states, this._emsBats()), laatst = bs.map((b) => b.backup).filter(Boolean).sort().pop();
      return `<span${s.color === "groen" ? ` class="ok">${MCP.IN_IC.ok}` : ">"}EMS <b>${mcEsc(this.Z(this._w("ems_aansluiten") ? "verbonden" : "uit"))}</b></span>${los(this.Z("backup"), this._wanneer(laatst) || this.Z("noggeen"))}`;
    }
    const x = this._c.regels.filter((r) => r.exp && !r.dicht), n = x.filter((r) => this._w(r.velden[0])).length;
    return los("", n ? `${n}${this.Z("van")}${x.length}${this.Z("isaan")}` : this.Z("geenaan"));
  }

  // Rows that have every word that is typed: in the name, the other words for it, the explanation in short, or the fields in the row. A hit in the name comes first.
  _zoek(q) {
    const kaal = (t) => String(t).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""), ws = kaal(q).trim().split(/\s+/);
    const over = (r) => kaal([r.naam, r.zoek, r.hint, ...r.velden.map((k) => this.d.indeling.kort[k.split("|")[0]])].filter(Boolean).join(" ")), plek = (r) => { const i = kaal(r.naam).indexOf(ws[0]); return i < 0 ? 999 : i; };
    return this._c.regels.filter((r) => { const t = over(r); return ws.every((w) => t.includes(w)); }).sort((a, b) => plek(a) - plek(b));
  }

  // ---- check my installation: it only looks
  // Every part: {onderdeel, naam (the battery), kleur, code, tekst, regel (where it is solved)}
  _delen() {
    const uit = [], zet = (onderdeel, b, kleur, tekst, regel) => uit.push({ onderdeel, naam: b && this._meer() ? b.naam : "", kleur, code: b ? b.id : "app", tekst, regel: regel && b ? `${regel}@${b.id}` : regel });
    for (const b of this._bats()) {
      const id = (k) => (b.sensoren[k] || {}).id, mist = this._mist(b), st = MI.meet[b.stand.state] ? b.stand.state : "collecting", stil = ["no_recent_data", "sensor_missing"].includes(st), cellen = id("cell_max_entity") && id("cell_min_entity");
      for (const [k, n, t] of [["soc_entity", "lading", "geenlading"], ["power_entity", "vermogen", "geenverm"]]) zet(n, b, this._heeft(id(k)) ? "groen" : "rood", this._heeft(id(k)) ? `${this._sensorNaam(id(k))}: ${this._waardeNu(id(k))}` : `${this.L(t)}.`, this._heeft(id(k)) ? "" : "b_sensoren");
      if (!b.loopt) zet("meting", b, "grijs", `${this.L("meting")} ${this.L("herlaadt")}.`);
      else if (!mist) zet("meting", b, stil ? "oranje" : "groen", this.L(MI.meet[st]), stil ? "b_sensoren" : "");
      zet("model", b, b.model_tekst ? "groen" : "grijs", b.model_tekst || this.L("geenmodel"), b.model_tekst ? "" : "b_model");
      const goed = cellen && this._heeft(id("cell_max_entity")) && this._heeft(id("cell_min_entity"));
      zet("cel", b, goed ? "groen" : cellen ? "oranje" : "grijs", cellen ? `${this._waardeNu(id("cell_min_entity"))} ${this.L("tot")} ${this._waardeNu(id("cell_max_entity"))}` : this.L("geensensor"), goed ? "" : "b_cellen");
      (this.meld || []).filter((m) => m.issue_id.includes(b.entry_id)).forEach((m) => zet(m.translation_key, b, m.translation_key === "extras_found" ? "grijs" : "oranje", this.L(MI.issue[m.translation_key]), MI_LOS[m.translation_key]));
    }
    const tel = this.d.app.telefoons.filter((t) => t.gekozen).map((t) => t.naam), s = mcEmsStatus(this._h.states, this._emsBats()), mis = s.mode === "on" && s.units.some((u) => !MC_EMS_UNIT_FINE.includes(u.status));
    zet("telefoons", null, tel.length ? "groen" : "grijs", tel.length ? tel.join(", ") : this.Z("geentel"), tel.length ? "" : "n_tel");
    zet("ems", null, s.mode !== "on" ? "grijs" : mis ? "oranje" : "groen", s.mode !== "on" ? this.Z("emslos") : mis ? this.L("emsmis") : s.apps.length ? this._emsNamen().join(", ") : this.L("alleenapp"), mis || s.mode !== "on" ? "y_ems" : "");
    return uit;
  }
  _check() { return this.d ? this._delen() : []; }
  _controleTekst(L) {
    const naam = Object.fromEntries(["lading", "vermogen", "meting", "model", "cel", "telefoons"].map((k) => [k, this.L(k)])), rs = this._check();
    Object.entries(MI.issue).forEach(([k, t]) => { naam[k] = this.L({ b_model: "model", b_cellen: "cel", b_sensoren: "vermogen" }[MI_LOS[k]]); });
    naam.ems = (this._R.y_ems || {}).naam;
    rs.forEach((x) => { if (x.regel && x.regel.includes("@")) this._R[x.regel] = { ...this._R[x.regel.split("@")[0]], id: x.regel }; });
    return { kleur: MCP.checkKleur(L), naam, tekst: Object.fromEntries(rs.map((x) => [`${x.onderdeel}:${x.code}`, [x.tekst, x.regel]])) };
  }
  _vControle() {
    const L = this._Lx(), W = this._t(), h = MCP.HERKOMST[MI_LANG.indexOf(this.lang)], kw = MCP.KWALITEIT[MI_LANG.indexOf(this.lang)];
    const bron = this._bats().flatMap((b) => Object.entries(b.sensoren).filter(([, s]) => s && s.id).map(([k, s]) => ({ naam: this._rijNaam(k, b), id: s.id, goed: this._heeft(s.id), er: !!this._st(s.id), regel: { soc_entity: "b_sensoren", power_entity: "b_sensoren", cell_max_entity: "b_cellen", cell_min_entity: "b_cellen" }[k] || "x_temp", bat: b.id })));
    const td = (k, t, c) => `<td data-k="${mcEsc(k)}"${c ? ` class="${c}"` : ""}>${t}</td>`;
    return `<div class="tt vt"><b>${mcEsc(this._c.controle.naam)}</b></div><div class="u">${mcEsc(this._c.controle.info)}</div>${this._controleRijen(this._check(), this._controleTekst(L))}<h4>${mcEsc(this.Z("bronnen"))}</h4><div class="tabw" data-sensor="bronnen"><table class="tab"><tbody><tr>${["brBron", "brWaarde", "brHerkK", "brKwK", "brSens"].map((k) => `<th>${mcEsc(W[k])}</th>`).join("")}</tr>${bron.map((x) => `<tr><td><b>${mcEsc(x.naam)}</b></td>${td(W.brWaarde, mcEsc(this._waardeNu(x.id)))}${td(W.brHerkK, mcEsc(h.eigen))}${td(W.brKwK, `<span class="${x.goed ? "ok goed" : "bad"}">${mcEsc(kw[x.goed ? "actueel" : "ontbreekt"])}</span>`)}${td(W.brSens, `${mcEsc(x.id)} ${this._knop("naar", `${x.regel}${x.regel === "x_temp" ? "" : `@${x.bat}`}`, "›", "link", ` aria-label="${mcEsc(this.Z("naar") + x.naam)}"`)}`, "ent")}</tr>`).join("")}</tbody></table></div>`;
  }

  // ---- back to standard: only what stands different, shown first
  _afwijking(tegel) {
    const uit = [], aan = this.Z("aan"), nee = this.Z("uit");
    for (const b of this._bats()) {
      if (tegel === "batterijen") for (const v of this.d.indeling.afstelling) { const a = b.automatisch[v], k = `${v}|${b.entry_id}`; if (a && !a.is) uit.push({ b, v, naam: this._rijNaam(v, b), oud: this._toon(k), nieuw: this.d.getallen[v] ? this._getal(k, a.waarde) : this._keuze(v, a.waarde), w: null }); }
      if (tegel === "meldingen" && !b.waarden.notify) uit.push({ b, v: "notify", naam: this._rijNaam("notify", b), oud: nee, nieuw: aan, w: true });
    }
    if (tegel === "meldingen") for (const [s, x] of Object.entries(this.d.app.soorten)) if (!x) uit.push({ soort: s, naam: this._nm(`soort:${s}`), oud: nee, nieuw: aan });
    return uit;
  }
  _vraagWat() { const w = this._afwijking("batterijen"); return { rijen: () => w, rood: false }; }
  async _std(tegel, kop, tekst) {
    const w = this._afwijking(tegel);
    if ((await this._vraag({ kop, tekst: [tekst], rijen: w.map((x) => [x.naam, x.nieuw, x.oud]), ja: this.Z("jazet") })) !== "ja") return;
    const wijz = { batterijen: {}, app: {} };
    w.forEach((x) => { if (x.soort) (wijz.app.soorten = wijz.app.soorten || {})[x.soort] = true; else (wijz.batterijen[x.b.entry_id] = wijz.batterijen[x.b.entry_id] || {})[x.v] = x.w; });
    const een = w.length === 1 && w[0];
    if (een) this._wijzig(wijz, een.naam, een.nieuw, een.oud, !!(een.soort || een.w)); else this._wijzig(wijz, this._T[tegel].naam, this._Lx()("standaard", "standard", "Standard"));
  }

  // ---- the pages
  _vTegel(id) {
    const t = this._T[id], U = this._U, rs = (laag) => this._c.regels.filter((r) => r.tegel === id && r.laag === laag), afw = this._afwijking(id);
    let h = `<div class="tt vt"><b>${mcEsc(t.naam)}</b></div>${t.intro ? `<div class="u">${mcEsc(t.intro)}</div>` : ""}`;
    if (id === "batterijen") {
      h += (this.vond || []).map((v) => `<div class="let" data-vond="${mcEsc(v.soc_entity)}"><b>${mcEsc(this.L("gevonden"))}: ${mcEsc(v.name)}</b><div>${mcEsc(`${this.L("nietgem")} ${this.L("kopie")}`)}</div><div class="u">${mcEsc(v.soc_entity)}<br>${mcEsc(v.power_entity)}</div><div class="btns">${this._knop("erbij", "", mcEsc(this.L("voegtoe")), "btn")}${this._knop("negeer", v.soc_entity, mcEsc(this.L("negeer")), "btn l")}</div></div>`).join("");
      h += this._bats().map((b) => this._batKaart(b)).join("");
    } else h += rs("zicht").map((r) => this._regel(r)).join("");
    for (const laag of ["meer", "pro"]) {
      const er = rs(laag), key = `${id}:${laag}`, open = !!U.laag[key];
      if (!er.length) continue;
      h += this._laagKnop(key, this._c.laagnaam[laag], this._kortLijst(er), open);
      if (open) h += `<div data-laag="${laag}">${laag === "pro" ? `<div class="u lucht">${mcEsc(this.Z("zelf"))}</div>` : ""}${er.map((r) => this._regel(r)).join("")}${laag === "pro" ? `<div class="btns">${this._bats().filter((b) => b.delen && b.delen.available).map((b) => this._knop("open", `deel:${b.entry_id}`, mcEsc(`${this.L("deel")}${this._meer() ? `: ${b.naam}` : ""}`), "btn l")).join("")}</div>` : ""}</div>`;
    }
    if (id !== "batterijen" && id !== "meldingen") return h;
    return h + (afw.length ? this._stdHtml([[{ naam: t.naam, rijen: afw }, id, {}]]) : `<div class="std" tabindex="-1">${mcEsc(this.Z("std"))}</div>`);
  }

  // Share profile: exactly what goes along, and nothing is sent from here
  _vDeel(eid) {
    const b = this._bat(eid), T = MCW_TEXT[this.lang], sh = b && b.delen, kop = `<div class="tt vt"><b>${mcEsc(this.L("deel"))}${b && this._meer() ? `: ${mcEsc(b.naam)}` : ""}</b></div>`;
    if (!sh || !sh.available) return kop;
    const st = (this.deel = this.deel && this.deel.eid === eid ? this.deel : { eid, brand: sh.brand || "", model: sh.model || "", tails: { ...(sh.sensors || {}) } });
    const vak = (k, v, naam) => `<div class="f"><div class="rij"><div class="nm">${mcEsc(naam)}</div><input class="inp" data-q="deel:${k}" value="${mcEsc(v)}" aria-label="${mcEsc(naam)}"></div></div>`;
    return `${kop}<div class="u">${mcEsc(T.shareWhy)}</div><div class="kopje">${mcEsc(T.shareIntro)}</div>${vak("brand", st.brand, T.shareBrand)}${vak("model", st.model, T.shareModel)}${this._cijf([[T.shareIntegration, sh.integration || "–"]])}
      <h4>${mcEsc(T.shareSensors)}</h4>${Object.keys(st.tails).map((k) => vak(`tail:${k}`, st.tails[k], T.shareSensor[k] || k)).join("")}<h4>${mcEsc(T.shareSpecs)}</h4>${this._cijf(Object.entries(sh.specs || {}).map(([k, v]) => [T.shareSpec[k] || k, this._n(v, 3, 0)]))}<div class="u lucht">${mcEsc(T.shareNote)}</div><div class="btns">${this._knop("deelopen", eid, mcEsc(T.shareOpen), "btn")}</div>`;
  }

  _leeg() { return `<div class="tt vt"><b>${mcEsc(this.L("titel"))}</b></div><div class="u">${mcEsc(this._admin() ? this.mis || this.L("laden") : this.L("geen"))}</div>`; }

  _render() {
    if (this.klaar) return;
    const U = this._U, stand = this._stand(), Lx = this._Lx(), kan = this.d && this._admin();
    if (this.ven) this.ven.teken({ titel: this.L("titel"), key: "inst", stand, breed: 1100, css: MCP.IN_CSS, html: `<div class="ind${this._licht()}">${kan ? `${this._checkKnop()}${this._zoekveld(Lx, U, this.L("zoek"))}${this._uit()}` : this._leeg()}</div>` });
    if (!U.open) return;
    const [t, eid] = U.open.split(":"), naam = !kan ? this.L("titel") : t === "deel" ? this.L("deel") : t === "controle" ? this._c.controle.naam : this._T[t].naam;
    if (!this.tven) this.tven = new McVenster({ soort: "tegel", lang: this.lang, luister: (root) => this._luister(root), terug: (esc) => this._stapTerug(esc), voor: () => this._magDicht(), dicht: () => this._tegelDicht() });
    const root = this.tven.root, was = root.activeElement, sleutel = was && was.dataset && ["d", "a", "q", "c"].map((k) => was.dataset[k] || "").join("|"), plek = was && /^(search|text)$/.test(was.type) && [was.selectionStart, was.selectionEnd];
    const inh = !kan ? this._leeg() : t === "deel" ? this._vDeel(eid) : t === "controle" ? this._vControle() : this._vTegel(t);
    let html = this._tegelvenster(naam, t === "controle" ? 820 : t === "batterijen" ? 760 : 640, inh, t === "deel" ? this.Z("naarbat") : this.direct ? this.Z("terug") : "");
    const balk = document.querySelector("[data-mc-balk]");
    if (balk && balk.shadowRoot.querySelector(".balkje")) html = html.replace('class="pop ', 'class="pop metbalk ');
    this.tven.teken({ key: `${U.open}|${!!kan}`, stand, html });
    if (sleutel && sleutel !== "|||" && root.activeElement !== was) { // its row came into a box "fill in", or out of it: the field is a new one, and typing goes on at the same place
      const el = [...root.querySelectorAll("button,input,select")].find((x) => ["d", "a", "q", "c"].map((k) => x.dataset[k] || "").join("|") === sleutel);
      mcFocus(el);
      if (el && plek && el.setSelectionRange) el.setSelectionRange(...plek);
    }
    if (this.naarBat && kan) { const b = this.naarBat; this.naarBat = null; if (this._meer()) this._wijs(`[data-bat="${b}"]`, `bat@${b}`); }
    this._typMeld();
    this.sig = this._sig();
  }

  // What can change outside this window: the switch of the EMS, the colours, and whether the sensors of the measuring give a value
  _sig() { return this.d ? JSON.stringify([this._stand(), (this._st(MC_EMS_SWITCH) || {}).state, this._bats().map((b) => this._mist(b))]) : ""; }
  bijHass() { if (this.d && this.sig !== this._sig()) { this.sig = this._sig(); this._render(); } }

  // ---- going somewhere, back and closing
  _openen(id) { if (this.tven && !this._magDicht()) return; this._leegU(); this._U.open = id; this._render(); }
  _leegU() { this._kiesOpen(null); Object.assign(this._U, { num: null, typ: null, edit: {}, fout: {}, half: {}, datum: {} }); }
  _tegelDicht() {
    this.tven = null;
    this._leegU();
    this._U.open = null;
    if (this.klaar) return;
    if (this.ven) this._render(); else this._einde();
  }
  // Escape closes only what is on top: the field, the sensor list, then the window
  _stapTerug(esc) {
    const U = this._U;
    if (esc && U.num) { this._numWeg(); this._render(); return true; }
    if (esc && U.kies) { const k = U.kies; this._kiesOpen(null); this._render(); mcFocus(this.tven.root.querySelector(`[data-d="kies"][data-a="${k}"]`)); return true; }
    if (U.open && U.open.startsWith("deel:")) { this._openen("batterijen"); return true; }
    return false;
  }
  // What is still being typed goes in first; what is wrong is shown once, after that it may close
  _magDicht() {
    const U = this._U, had = !!(U.typ && U.typ.fout), dat = Object.keys(U.datum).filter((k) => !U.fout[k]);
    if (!this.d) return true;
    if (U.num && !this._typKlaar() && !had) { this._render(); return false; }
    dat.forEach((k) => this._datumKlaar(k));
    return true;
  }
  // Go to a row: open its tile and layer, and light it up for a moment. id: a row, or row@battery
  _naar(id) {
    const [r, bat] = [this._R[id.split("@")[0]], id.split("@")[1]], b = bat && this._batId(bat);
    if (!r || (this.tven && this.d && !this._magDicht())) return;
    this._leegU();
    this._U.open = r.tegel;
    this._U.laag[`${r.tegel}:${r.laag}`] = true;
    if (b && r.vorm === "perbat") this._U.edit[`${r.id}:${b.entry_id}`] = true;
    this._wijs(`${b && r.vorm !== "perbat" ? `[data-bat="${bat}"] ` : ""}[data-regel="${r.id}"]`, r.id);
  }
  _wijs(q, hier) {
    clearTimeout(this.hierKlok);
    this._U.hier = hier;
    this._render();
    const el = this.tven.root.querySelector(q);
    if (el) el.scrollIntoView({ block: "center" });
    this.hierKlok = setTimeout(() => { this._U.hier = null; this._render(); }, 2500);
  }

  // ---- typing a number: a tap on the value makes it a field; what is wrong stays there, with the reason
  _numWeg() { this._U.num = this._U.typ = null; if (MCP.TYP.veld && MCP.TYP.veld.van === this) MCP.TYP.veld = null; }
  // After every drawing: a tap on something else first processes what was typed (MCP.TYP)
  _typMeld() {
    const el = this._typEl(), k = this._U.num, T = MCP.TYP;
    if (!el) { if (T.veld && T.veld.van === this) T.veld = null; return; }
    T.veld = { van: this, el, klaar: () => { const goed = this._typKlaar(); this._render(); return goed; }, eigen: (pad) => pad.some((n) => { const d = n.dataset || {}; return /^num/.test(d.d || "") || d.d === "info" || (d.d === "stap" && d.a === k); }) };
  }
  _typEl() { return this.tven && this.tven.root.querySelector('[data-c="getal"]'); }
  _typKlaar() {
    const U = this._U, k = U.num, q = U.typ;
    if (!q || q.v === q.start) { this._numWeg(); return true; }
    const r = this._lees(k, q.v);
    if (r.v === undefined) { q.fout = r; return false; }
    if (r.vraag && !q.fout) { q.fout = r; return false; }
    this._numWeg();
    this._zet(k, r.v);
    return true;
  }
  _datumKlaar(k) {
    const v = this._U.datum[k], [, b] = this._deel(k);
    delete this._U.datum[k];
    if (v && v !== b.waarden.purchase_date) this._zet(k, v);
  }

  // ---- events
  _luister(root) {
    root.addEventListener("click", (e) => {
      const el = e.target.closest && e.target.closest("[data-d]");
      if (!el || !this.d || el.disabled || !this._admin()) return;
      const doe = this[`_d_${el.dataset.d}`];
      if (doe) doe.call(this, el.dataset.a || "", el.dataset.b, el);
    });
    root.addEventListener("input", (e) => {
      const t = e.target, q = t.dataset.q, U = this._U;
      if (t.tagName === "SELECT") t.mcBezig = true;
      if (q === "zoek") { U.zoek = t.value; this._render(); }
      if (q === "kies") { U.kiesq = t.value; U.kiesn = MCP.KIES_MAX; this._render(); }
      if (q && q.startsWith("deel:")) { const k = q.slice(5); if (k.startsWith("tail:")) this.deel.tails[k.slice(5)] = t.value; else this.deel[k] = t.value; }
      if (t.dataset.c === "getal") { const had = U.typ && U.typ.fout; U.typ = { c: "getal", a: t.dataset.a, start: U.typ ? U.typ.start : t.defaultValue, v: t.value, fout: had && this._lees(t.dataset.a, t.value).v === undefined ? had : null }; if (had && !U.typ.fout) this._render(); }
      if (t.type === "date") U.datum[t.dataset.a] = t.value;
    });
    root.addEventListener("change", (e) => {
      const t = e.target;
      if (t.dataset.c !== "zet") return;
      if (t.tagName === "SELECT") { t.mcBezig = false; if (t.dataset.a.startsWith("model|")) this._model(t.dataset.a, t.value); else this._zet(t.dataset.a, t.value); return; }
      if (t.type === "date" && t.value < "2000") return; // still being typed: the year, or a part that is empty for a moment
      this._U.datum[t.dataset.a] = t.value;
      delete this._U.fout[t.dataset.a];
      this._datumKlaar(t.dataset.a);
      this._render();
    });
    // Choosing in a list: until it is chosen or left, no answer of Home Assistant changes it
    for (const soort of ["pointerdown", "keydown"]) root.addEventListener(soort, (e) => { if (e.target.tagName === "SELECT") e.target.mcBezig = true; });
    root.addEventListener("focusout", (e) => {
      const t = e.target, U = this._U;
      if (t.tagName === "SELECT") t.mcBezig = false;
      if (!t.dataset || (this.tven && this.tven.tekent) || this.klaar) return;
      if (t.dataset.c === "getal") setTimeout(() => { const a = root.activeElement; if (this.klaar || MCP.TYP.wijst || U.num !== t.dataset.a || (a && a.dataset.c === "getal") || (U.typ && U.typ.fout)) return; this._typKlaar(); this._render(); }, 150);
      if (t.type === "date" && U.datum[t.dataset.a] !== undefined && !U.fout[t.dataset.a]) { this._datumKlaar(t.dataset.a); this._render(); } // left half filled in: the old date is back; a year that cannot be right is refused with the reason
    });
    root.addEventListener("toggle", (e) => { const k = e.target.dataset && e.target.dataset.klap; if (k) this._U.klap[k] = e.target.open; }, true);
    root.addEventListener("keydown", (e) => {
      const t = e.target, q = t.dataset || {};
      if (e.key === "Escape" && q.q === "zoek" && this._U.zoek) { e.preventDefault(); e.stopPropagation(); this._d_zoekleeg(); }
      if (e.key !== "Enter") return;
      if (q.q === "zoek") { const z = this._zoek(this._U.zoek || " ")[0]; if (this._U.zoek.trim() && z) this._naar(z.id); }
      if (q.c === "getal") { e.preventDefault(); t.blur(); }
      if (t.type === "date") t.blur();
    });
  }

  // A value goes in at once; the bar at the bottom puts the old one back
  _zet(k, w) {
    const [v, b] = this._deel(k), oud = this._toon(k);
    delete this._U.fout[k];
    if (v.startsWith("app:")) this.d.app[v.slice(4)] = w; else b.waarden[v] = w; // shown at once; the answer of the integration has the last word
    this._render();
    const naam = this._rijNaam(v, b), aanuit = typeof w === "boolean";
    this._wijzig(v.startsWith("app:") ? { app: { [v.slice(4)]: w } } : { batterijen: { [b.entry_id]: { [v]: w } } }, naam, this._toon(k), oud, aanuit);
  }

  _d_open(id) { this._openen(id); }
  _d_naar(id) { this._naar(id); }
  _d_zoekleeg() { this._U.zoek = ""; this._render(); mcFocus(this.ven.root.querySelector('[data-q="zoek"]')); }
  _d_laag(id) { this._U.laag[id] = !this._U.laag[id]; this._render(); }
  _d_info(id) { const r = this._R[id]; mcUitleg(this.lang, this._stand(), r.naam, r.info); }
  _d_zet(k, w) { const nu = this._w(k), v = typeof nu === "boolean" ? w === "true" : w; if (v !== nu) this._zet(k, v); }
  _d_pas(id) { const U = this._U; if (U.num && !this._typKlaar()) { this._render(); return; } U.edit[id] = !U.edit[id]; this._kiesOpen(null); U.half = {}; this._render(); }
  _d_stap(k, r) {
    const a = this._at(this._meta(k).id), U = this._U, q = U.num === k && U.typ ? this._lees(k, U.typ.v) : null, nu = q && q.v !== undefined ? q.v : Number(this._w(k));
    this._numWeg();
    this._zet(k, Math.min(a.max, Math.max(a.min, Math.round(Math.round((nu + Number(r) * a.step) / a.step) * a.step * 1000) / 1000)));
  }
  _d_typ(k) { const U = this._U; if (U.num && U.num !== k && !this._typKlaar()) { this._render(); return; } U.num = k; U.typ = null; this._render(); const el = this._typEl(); if (el) { el.focus(); el.select(); } }
  _d_numja(k, w) { this._numWeg(); this._zet(k, Number(w)); }
  _d_numzelf() { const el = this._typEl(); if (el) { el.focus(); el.select(); } }
  _d_numlaat() { this._numWeg(); this._render(); }

  async _d_autobat(eid, rid) {
    const r = this._R[rid], b = this._bat(eid), vs = r.velden.map((k) => k.split("|")[0]).filter((v) => b.automatisch[v] && !b.automatisch[v].is), naam = `${this._meer() ? `${b.naam}, ${this._klein(r.naam)}` : r.naam}`;
    const rijen = vs.filter((v) => this.d.getallen[v] || this.d.keuzes[v]).filter((v) => b.automatisch[v].waarde !== null).map((v) => { const k = `${v}|${eid}`; return [this._nm(k), this.d.getallen[v] ? this._getal(k, b.automatisch[v].waarde) : this._keuze(v, b.automatisch[v].waarde), this._toon(k)]; });
    if ((await this._vraag({ kop: naam + this.Z("weerauto"), rijen, ja: this.Z("jaauto") })) !== "ja") return;
    this._wijzig({ batterijen: { [eid]: Object.fromEntries(vs.map((v) => [v, null])) } }, naam, this._Lx()("automatisch", "automatic", "automatisch"));
  }
  _d_std(tegel) { return this._std(tegel, this._T[tegel].naam + this.Z("terugstd"), this.Z("blijft")); }
  _d_actie() { return this._std("batterijen", `${this._R.y_std.naam}?`, this._R.y_std.hint); }

  // Another model: first show what changes with it
  async _model(k, w) {
    const [, b] = this._deel(k);
    if (!w || w === b.waarden.model) return;
    const naam = this._keuze("model", w), nieuw = b.voorstel[w] || {}, anders = Object.keys(nieuw).filter((v) => Math.abs(Number(b.waarden[v]) - nieuw[v]) > 1e-6);
    let neem = {};
    if (anders.length) {
      const a = await this._vraag({ kop: this.L("modelk", { n: naam }), rijen: anders.map((v) => [this._nm(v), this._getal(`${v}|${b.entry_id}`, nieuw[v]), this._toon(`${v}|${b.entry_id}`)]), tekst: [this.L("modelt")], ja: this.L("neem"), extra: this.L("alleenm") });
      if (!a) { this._render(); return; }
      if (a === "ja") neem = Object.fromEntries(anders.map((v) => [v, nieuw[v]]));
    }
    this._wijzig({ batterijen: { [b.entry_id]: { model: w, ...neem } } }, this._rijNaam("model", b), naam);
  }

  // ---- sensors
  _d_kies(k) {
    const open = this._U.kies === k, [v, b] = this._deel(k);
    this._kiesOpen(open ? null : k);
    this.paren = [];
    this._render();
    if (!open && MI_SOORT[v]) this._ws("settings", { entry_id: b.entry_id, lang: this.lang }).then((d) => { this.paren = d.found || []; if (this._U.kies === k && this.paren.length) this._render(); }, () => {});
  }
  _d_zoekalle() { this._U.kiesalle = true; this._render(); mcFocus(this.tven.root.querySelector('[data-q="kies"]')); }
  _d_kiesmeer() { const n = this._U.kiesn; this._U.kiesn += MCP.KIES_MAX; this._render(); mcFocus(this.tven.root.querySelectorAll('[data-d="gekozen"]')[n]); }
  _d_opnieuw(k) { this._kiesOpen(k); this._render(); this._zeg(this.Z("opnieuw")); }

  async _d_gekozen(k, sensor) {
    const [v, b] = this._deel(k), eid = b.entry_id;
    if (!sensor) { this._sensorLeeg(v, b); return; }
    this._kiesOpen(null);
    if (MI_SOORT[v]) { const nu = (x) => (b.sensoren[x] || {}).id; this._render(); this._paar(b, v === "soc_entity" ? sensor : nu("soc_entity"), v === "power_entity" ? sensor : nu("power_entity")); return; }
    let zet = { [v]: sensor };
    const cel = { cell_max_entity: "cell_min_entity", cell_min_entity: "cell_max_entity" }[v];
    if (cel && !b.waarden[cel]) { // the two cells go in together
      const ander = this._U.half[`${cel}|${eid}`];
      if (!ander) { this._U.half[k] = sensor; this._render(); return; }
      zet = { [v]: sensor, [cel]: ander };
    }
    if (v === "temp_max_entity" && this._eenTemp(b)) zet.temp_min_entity = sensor;
    this._U.half = {};
    this._render();
    this._wijzig({ batterijen: { [eid]: zet } }, this._rijNaam(v, b), this._sensorNaam(sensor));
  }
  async _sensorLeeg(v, b) {
    const samen = v.startsWith("cell_") ? ["cell_max_entity", "cell_min_entity"] : this._eenTemp(b) ? ["temp_max_entity", "temp_min_entity"] : [v];
    if ((await this._vraag({ kop: this._rijNaam(v, b) + this.Z("leeg"), tekst: [this.Z("zoektzelf")], ja: this.Z("jaleeg") })) !== "ja") return;
    this._kiesOpen(null);
    this._render();
    this._wijzig({ batterijen: { [b.entry_id]: Object.fromEntries(samen.map((x) => [x, ""])) } }, this._rijNaam(v, b), this.L("geensensor"));
  }
  _d_paar(eid, i) { const p = this.paren[Number(i)]; this._kiesOpen(null); this._render(); this._paar(this._bat(eid), p.soc.id, p.power.id); }

  // Charge and power: the measurements stay, unless the user starts again
  async _paar(b, soc, power) {
    const oud = { soc: (b.sensoren.soc_entity || {}).id, power: (b.sensoren.power_entity || {}).id }, rijen = [["soc_entity", oud.soc, soc], ["power_entity", oud.power, power]].filter((r) => r[1] !== r[2]);
    if (!rijen.length) return;
    const wat = this.L("sensorok"), a = await this._vraag({ kop: this.L("sensork"), rijen: rijen.map((r) => [this._nm(r[0]), this._sensorNaam(r[2]), this._sensorNaam(r[1])]), tekst: [this.L("sensort")], ja: this.L("neem"), extra: this.L("opnieuw") });
    if (!a) return;
    const stuur = (x) => this._ws("sensors/save", { entry_id: b.entry_id, ...x });
    try {
      let r = await stuur({ soc, power, restart: a === "extra" });
      if (r.error === "looks_like_ac") {
        if ((await this._vraag({ kop: this.L("ack"), tekst: [this.L("act")], ja: this.L("toch") })) !== "ja") return;
        r = await stuur({ soc, power, restart: a === "extra", accept_ac: true });
      }
      if (r.error) { this._mis(this.L("sensork").replace("?", ""), { code: r.error, message: this.L(r.error === "same_entity" ? "zelfde" : "kentniet") }); return; }
      if (a === "extra") this._zeg(this.L("gewist"));
      else mcBalk(this.lang, this._stand(), wat, () => stuur({ ...oud, accept_ac: true }).then((t) => { if (t.error) throw { code: t.error, message: this.L("kentniet") }; this._zeg(this.L("isong")); this._na(); }).catch((e) => this._mis(this.Z("ongedaan"), e)));
    } catch (e) {
      this._mis(wat, e);
    }
    this._na();
  }
  // Read again, now and when the battery has started again
  _na() { if (this.klaar) return; this._haal(); clearTimeout(this.later); this.later = setTimeout(() => this._haal(), 4000); }

  // ---- the whole app
  _d_soort(s, w) {
    const aan = w === "true", naam = this._nm(`soort:${s}`), t = (x) => this.Z(x ? "aan" : "uit");
    this.d.app.soorten[s] = aan;
    this._render();
    this._wijzig({ app: { soorten: { [s]: aan } } }, naam, t(aan), t(!aan), true);
  }
  _d_tel(dienst) {
    const t = this.d.app.telefoons.find((x) => x.dienst === dienst), w = (x) => this.Z(x ? "aan" : "uit");
    t.gekozen = !t.gekozen;
    this._render();
    this._wijzig({ app: { telefoons: this.d.app.telefoons.filter((x) => x.gekozen).map((x) => x.dienst) } }, t.naam, w(t.gekozen), w(!t.gekozen), true);
  }
  async _d_test() {
    const U = this._U, tel = this.d.app.telefoons.filter((t) => t.gekozen).map((t) => t.naam);
    if (!tel.length || (await this._vraag({ kop: this.Z("testvraag"), tekst: [`${this.Z("naarwie")}${tel.join(", ")}.`], ja: this.Z("jastuur") })) !== "ja") return;
    U.sent = Date.now();
    U.ts0 = this.test ? this.test.ts : null;
    this._render();
    try {
      const r = (await this._ws("testmelding", { lang: this.lang })).telefoons;
      this.test = { ts: Date.now() / 1000, verstuurd: r.filter((t) => t.ok).length, naar: r.map((t) => ({ ...t, reden: t.reden || "niet_verstuurd" })) };
    } catch (e) {
      U.sent = 0;
      this._mis(this.Z("testvraag").replace("?", ""), e);
    }
    this._render();
  }
  _d_ems(k, w) { mcEmsZet(this._h, this.lang, this._stand(), w === "true"); }

  _d_negeer(soc) { return this._negeer(soc, false, "isneg"); }
  _d_negeerniet(soc) { return this._negeer(soc, true, "isong"); }
  async _negeer(soc, undo, zeg) {
    try { await this._ws("ignore", { soc_entity: soc, ...(undo ? { undo } : {}) }); this._zeg(this.L(zeg)); } catch (e) { this._mis(this.L("negeer"), e); }
    this._haal();
  }

  // Report a part of the check: the window with the text already started, on top of this one
  _d_meldcheck(id) {
    const [o, c] = id.split(":"), x = this._delen().find((d) => d.onderdeel === o && d.code === c), C = this._controleTekst(this._Lx());
    mcOpenMeld(this.kaart, { soort: "bug", tekst: `${this._c.controle.naam}: ${C.naam[o]}. ${x ? x.tekst : ""}\n` });
  }

  // Another page of Home Assistant takes the place of this window in the history
  _pagHA(url) { if (window.__mcVenster) window.__mcVenster.sluit(true); this.sluit(); mcRememberBack(url); history[mcStaat() ? "replaceState" : "pushState"](null, "", url); window.dispatchEvent(new CustomEvent("location-changed")); }
  _d_erbij() { this._pagHA(MC_ADD_PATH); }
  _d_weg() { this._pagHA(MC_SETTINGS_PATH); }
  _d_deelopen(eid) { window.open(mcShareUrl(this._bat(eid).delen, this.deel), "_blank", "noopener"); }

  // ---- back-up, restore, clear
  async _d_backup(eid) {
    try {
      const r = await this._ws("auth/sign_path", { path: `/api/${MC_DOMAIN}/backup/${eid}`, expires: 120 }), antw = await fetch(r.path);
      if (!antw.ok) throw new Error(String(antw.status));
      const naam = (/filename="([^"]+)"/.exec(antw.headers.get("Content-Disposition") || "") || [])[1] || "battery-capacity-pro-backup.html", url = URL.createObjectURL(await antw.blob()), a = document.createElement("a");
      a.href = url; a.download = naam;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
      this._zeg(`${this.L("gemaakt")}: ${naam}`);
    } catch (e) {
      this._mis(this.Z("bkmaak"), e);
    }
    this._haal();
  }

  _d_terugz(eid) {
    const f = document.createElement("input");
    f.type = "file"; f.accept = ".html,.htm,.json";
    f.addEventListener("change", () => { if (f.files && f.files[0]) this._terugzetten(eid, f.files[0]); });
    f.click();
  }

  async _terugzetten(eid, bestand) {
    const b = this._bat(eid), a = await this._vraag({ kop: this.Z("bkterug"), tekst: [`${this._meer() ? `${b.naam} · ` : ""}${bestand.name}`, this.L("terugt")], ja: this.L("vervang"), extra: this.L("samenv") });
    if (!a) return;
    try {
      const form = new FormData();
      form.append("file", bestand);
      const r = await this._h.fetchWithAuth("/api/file_upload", { method: "POST", body: form });
      if (!r.ok) throw new Error(String(r.status));
      const uit = await this._h.callWS({ type: `${MC_DOMAIN}/restore`, entry_id: eid, file_id: (await r.json()).file_id, mode: a === "ja" ? "replace" : "merge" });
      if (uit.error) throw { code: uit.error, message: this.L(uit.error === "restore_unreadable" ? "onlees" : "geenbestand") };
      this._zeg(this.L("isterug"));
    } catch (e) {
      this._mis(this.Z("bkzet"), e);
    }
    this._haal();
  }

  async _d_wis(eid) {
    const b = this._bat(eid);
    if ((await this._vraag({ kop: this.L("wisk", { n: b.naam }), tekst: [this.L("wist")], ja: this.L("wisja"), rood: true })) !== "ja") return;
    try {
      if (this._h.connected === false) throw "geen";
      await this._h.callService(MC_DOMAIN, "reset_measurements", { config_entry_id: eid });
      this._zeg(this.L("gewist"));
    } catch (e) {
      this._mis(this.L("wis"), e);
    }
    this._haal();
  }
}

// The switch Connect to EMS: on at once, off only after a yes. The same from the button row and from the settings.
async function mcEmsZet(hass, lang, stand, aan) {
  const T = MCP.EMS_TXT[lang];
  if (!aan && (await mcVraag({ lang, stand, ...MCP.emsUitVraag(T.vraagUit, MCP.uiL(lang)) })) !== "ja") return;
  if (hass.connected === false) { mcMelding(lang, stand, T.titel, "geen"); return; }
  try { await hass.callService("switch", aan ? "turn_on" : "turn_off", { entity_id: MC_EMS_SWITCH }); } catch (e) { mcMelding(lang, stand, T.titel, e); }
}

function mcOpenInst(kaart, o) { return new McInstellingen(kaart, o); }
