import { languages } from "./translator.mjs";

const input = document.querySelector("#input");
const output = document.querySelector("#output");
const language = document.querySelector("#language");
const file = document.querySelector("#file");
const error = document.querySelector("#error");

function translate() {
  output.value = languages[language.value](input.value);
}

input.addEventListener("input", translate);
language.addEventListener("change", translate);
file.addEventListener("change", async () => {
  const selectedFile = file.files[0];
  if (!selectedFile) return;
  error.textContent = "";
  try {
    const bytes = await selectedFile.arrayBuffer();
    input.value = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
    translate();
  } catch {
    error.textContent = "Kunde inte läsa filen. Kontrollera att den är kodad i UTF-8.";
  }
});
