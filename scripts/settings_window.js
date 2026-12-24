// What the settings window of 3.1.0 left behind (24-12-2026): the texts of Share profile, which sensors fit where, and the
// address of the form of the profiles repository. The window itself is indeling_scherm.js.

const MCW_TEXT = {
  nl: {
    shareTitle: "Profiel delen",
    shareWhy: "We bouwen samen een gedeelde database van merken en modellen op, zodat andere gebruikers hun batterij direct met de juiste gegevens kunnen meten. Delen is vrijwillig. Je ziet vooraf wat er gedeeld wordt: alleen merk, model, de soorten sensoren en de getallen die je zelf hebt ingevuld. Er gaat niets persoonlijks mee, en je verstuurt het zelf.",
    shareIntro: "Dit wordt gedeeld, en niets anders:",
    shareBrand: "Merk",
    shareModel: "Model en versie",
    shareIntegration: "Integratie",
    shareSensors: "Eindstukken van de sensornamen",
    shareSpecs: "Getallen",
    shareOpen: "Formulier openen",
    shareNote: "Het formulier opent in een nieuw tabblad, met dit al ingevuld. Je kunt daar alles nog aanpassen en verstuurt zelf. Er gaat niets automatisch.",
    shareSensor: {"soc": "lading", "power": "batterijvermogen", "power_charge": "laadvermogen", "power_discharge": "ontlaadvermogen"},
    shareSpec: {"nominal_kwh": "capaciteit (kWh)", "reserve_kwh": "reserve (kWh)", "warranty_years": "garantie (jaren)", "cycle_life": "cycli", "cycle_eol_pct": "capaciteit na de cycli (%)"},
  },
  en: {
    shareTitle: "Share profile",
    shareWhy: "We are building a shared database of brands and models together, so that other users can measure their battery straight away with the right data. Sharing is voluntary. You see beforehand what is shared: only brand, model, the kinds of sensors and the numbers you filled in yourself. Nothing personal goes with it, and you send it yourself.",
    shareIntro: "This is shared, and nothing else:",
    shareBrand: "Brand",
    shareModel: "Model and version",
    shareIntegration: "Integration",
    shareSensors: "Ends of the sensor names",
    shareSpecs: "Numbers",
    shareOpen: "Open the form",
    shareNote: "The form opens in a new tab with this already filled in. You can still change everything there, and you send it yourself. Nothing is sent automatically.",
    shareSensor: {"soc": "charge", "power": "battery power", "power_charge": "charging power", "power_discharge": "discharging power"},
    shareSpec: {"nominal_kwh": "capacity (kWh)", "reserve_kwh": "reserve (kWh)", "warranty_years": "warranty (years)", "cycle_life": "cycles", "cycle_eol_pct": "capacity after the cycles (%)"},
  },
  de: {
    shareTitle: "Profil teilen",
    shareWhy: "Wir bauen gemeinsam eine gemeinsame Datenbank von Marken und Modellen auf, damit andere Nutzer ihre Batterie sofort mit den richtigen Daten messen können. Teilen ist freiwillig. Du siehst vorher, was geteilt wird: nur Marke, Modell, die Arten der Sensoren und die Zahlen, die du selbst eingetragen hast. Es geht nichts Persönliches mit, und du sendest es selbst ab.",
    shareIntro: "Das wird geteilt, und nichts anderes:",
    shareBrand: "Marke",
    shareModel: "Modell und Version",
    shareIntegration: "Integration",
    shareSensors: "Endstücke der Sensornamen",
    shareSpecs: "Zahlen",
    shareOpen: "Formular öffnen",
    shareNote: "Das Formular öffnet sich in einem neuen Tab, mit allem schon ausgefüllt. Du kannst dort noch alles ändern und sendest selbst ab. Nichts geht automatisch.",
    shareSensor: {"soc": "Ladung", "power": "Batterieleistung", "power_charge": "Ladeleistung", "power_discharge": "Entladeleistung"},
    shareSpec: {"nominal_kwh": "Kapazität (kWh)", "reserve_kwh": "Reserve (kWh)", "warranty_years": "Garantie (Jahre)", "cycle_life": "Zyklen", "cycle_eol_pct": "Kapazität nach den Zyklen (%)"},
  },
};

// Which sensors the search offers, by unit
const MCW_UNITS = {
  soc: ["%"], power: ["W", "kW"],
  cell_max_entity: ["V", "mV"], cell_min_entity: ["V", "mV"],
  temp_max_entity: ["°C", "°F"], temp_min_entity: ["°C", "°F"],
};

// What fits a field (3.0.1): by the name and the device class, for every brand (the units are filtered before).
const MCW_FIT = {
  soc: /soc|state[_ ]?of[_ ]?charge|battery[_ ]?(level|percent)|laadniveau|laadtoestand|ladestand|ladezustand/i,
  power: /(batter|akku|accu)\w*[_ .-]*(power|vermogen|leistung)|(power|vermogen|leistung)[_ .-]*\w*(batter|akku|accu)|(dis)?charg\w*[_ .-]*(power|vermogen|leistung)|(power|vermogen|leistung)[_ .-]*(dis)?charg/i,
  cell_max_entity: /cell|zelle|cel[_ ]/i, cell_min_entity: /cell|zelle|cel[_ ]/i,
  temp_max_entity: /temp/i, temp_min_entity: /temp/i,
};
const MCW_FIT_CLASS = { soc: "battery", power: "power", cell_max_entity: "voltage", cell_min_entity: "voltage", temp_max_entity: "temperature", temp_min_entity: "temperature" };
function mcwFits(kind, id, name, deviceClass) {
  const text = `${id.split(".")[1] || id} ${name}`;
  if (!MCW_FIT[kind]) return false;
  // a device class alone is only enough for the charge level and the temperatures; a name is needed for the rest
  const byClass = deviceClass && deviceClass === MCW_FIT_CLASS[kind] && (kind === "soc" || kind.startsWith("temp_"));
  return !!byClass || MCW_FIT[kind].test(text);
}

// The page of the profiles repository where a battery is described; the form takes these fields from the address (3.0.0)
const MC_PROFILES_FORM = "https://github.com/satscan1/satscan-battery-profiles/issues/new?template=new-device.yml";

// The address of the form with the shared data in it: only brand, model, integration, the ends of the sensor names and the numbers. Nothing else can get in:
// every part is cut to letters, digits and a few signs, and the length is limited.
function mcShareUrl(share, edit) {
  const text = (v, n) => String(v == null ? "" : v).replace(/[\r\n]+/g, " ").replace(/[<>]/g, "").trim().slice(0, n || 60);
  const tail = (v) => String(v == null ? "" : v).toLowerCase().replace(/[^a-z0-9_]/g, "").slice(0, 60);
  const st = edit || {};
  const brand = text(st.brand != null ? st.brand : share.brand);
  const model = text(st.model != null ? st.model : share.model);
  const tails = { ...(share.sensors || {}), ...(st.tails || {}) };
  const label = { soc: "charge level", power: "battery power", power_charge: "charging power", power_discharge: "discharging power" };
  const sensors = Object.keys(tails).filter((k) => tail(tails[k])).map((k) => `${label[k] || k}: ${tail(tails[k])}`).join("\n");
  const names = { nominal_kwh: "capacity (kWh)", reserve_kwh: "reserve (kWh)", warranty_years: "warranty (years)", cycle_life: "cycles", cycle_eol_pct: "capacity after the cycles (%)" };
  const specs = Object.keys(share.specs || {}).filter((k) => names[k] && Number.isFinite(Number(share.specs[k]))).map((k) => `${names[k]}: ${Number(share.specs[k])}`).join("\n");
  const q = new URLSearchParams({ title: `[New device] ${brand} ${model}`.trim(), brand, model, integration: tail(share.integration), sensors, specs });
  return `${MC_PROFILES_FORM}&${q.toString()}`;
}
