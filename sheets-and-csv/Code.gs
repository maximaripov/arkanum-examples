// Pull recent insider purchases from the Arkanum Data API into a Google Sheet (Free plan).
// Setup: Extensions > Apps Script, paste this file, then Project Settings > Script properties >
// add ARKANUM_KEY with your key. Reload the sheet and use the "Arkanum" menu.
const API = "https://arkanumdata.com/api/v1";
const MIN_VALUE = 100000;
const DAYS = 7;

function onOpen() {
  SpreadsheetApp.getUi().createMenu("Arkanum").addItem("Pull recent buys", "pullTrades").addToUi();
}

function pullTrades() {
  const key = PropertiesService.getScriptProperties().getProperty("ARKANUM_KEY");
  const from = Utilities.formatDate(new Date(Date.now() - DAYS * 86400000), "UTC", "yyyy-MM-dd");
  const url = `${API}/insider-trades?side=buy&filed_from=${from}&min_value=${MIN_VALUE}&limit=100`;
  const res = UrlFetchApp.fetch(url, { headers: { Authorization: `Bearer ${key}` }, muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error(`API ${res.getResponseCode()}: ${res.getContentText()}`);
  const rows = JSON.parse(res.getContentText()).data.map((t) => [
    t.filed, t.traded, t.ticker, t.company, t.insider.name, (t.insider.roles || []).join(", "),
    t.transaction.shares, t.transaction.price, t.transaction.value,
    t.activity_score ? t.activity_score.score : "", t.filing_url,
  ]);
  const header = ["Filed", "Traded", "Ticker", "Company", "Insider", "Roles", "Shares", "Price", "Value", "Score", "Filing"];
  const sheet = SpreadsheetApp.getActiveSheet();
  sheet.clearContents();
  sheet.getRange(1, 1, 1, header.length).setValues([header]).setFontWeight("bold");
  if (rows.length) sheet.getRange(2, 1, rows.length, header.length).setValues(rows);
}
